"""CLI entrypoint for AgentX YouTube AI Video Scraper & Skill Generator."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from rich.console import Console
from rich.table import Table

from .dashboard import export_dashboard_html
from .exporters import export_csv, export_json, export_markdown_report
from .models import EarningsEstimate, StorylineAnalysis, VideoRecord
from .scraper import ScrapeConfig, YouTubeAIVideoScraper
from .skill_generator import generate_all_skills
from .taxonomy import ART_STYLES

console = Console()


def _load_records_from_json(path: Path) -> list[VideoRecord]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    items = raw.get("videos", raw) if isinstance(raw, dict) else raw
    records: list[VideoRecord] = []
    for item in items:
        storyline_data = item.get("storyline")
        earnings_data = item.get("earnings")
        records.append(
            VideoRecord(
                video_id=item["video_id"],
                url=item["url"],
                title=item["title"],
                channel=item["channel"],
                channel_id=item.get("channel_id"),
                upload_date=item.get("upload_date"),
                duration_seconds=int(item.get("duration_seconds", 0)),
                is_short=bool(item.get("is_short", False)),
                views=int(item.get("views", 0)),
                likes=item.get("likes"),
                like_ratio_pct=item.get("like_ratio_pct"),
                art_style=item["art_style"],
                art_style_label=item.get("art_style_label", item["art_style"]),
                art_style_confidence=float(item.get("art_style_confidence", 0.0)),
                secondary_art_styles=list(item.get("secondary_art_styles") or []),
                ai_confidence=float(item.get("ai_confidence", 0.0)),
                ai_signals=list(item.get("ai_signals") or []),
                detected_ai_tools=list(item.get("detected_ai_tools") or []),
                storyline=StorylineAnalysis(**storyline_data) if storyline_data else None,
                earnings=EarningsEstimate(**earnings_data) if earnings_data else None,
                tags=list(item.get("tags") or []),
                description_snippet=item.get("description_snippet", ""),
                discovery_query=item.get("discovery_query", ""),
                scraped_at=item.get("scraped_at", ""),
                channel_subscribers=item.get("channel_subscribers"),
                outlier_score=item.get("outlier_score"),
                comments=item.get("comments"),
                comment_ratio_pct=item.get("comment_ratio_pct"),
                views_per_day=item.get("views_per_day"),
                language=item.get("language", "en"),
                language_tier=item.get("language_tier", "tier1_en"),
            )
        )
    return records


def _cmd_scrape(args: argparse.Namespace) -> int:
    styles = [s.strip() for s in args.styles.split(",") if s.strip()] if args.styles else None
    if styles:
        invalid = [s for s in styles if s not in ART_STYLES]
        if invalid:
            console.print(f"[red]Unknown art style(s): {', '.join(invalid)}[/red]")
            console.print(f"Valid styles: {', '.join(ART_STYLES.keys())}")
            return 2

    extra_queries = [q.strip() for q in args.query if q.strip()] if args.query else None

    config = ScrapeConfig(
        min_views=args.min_views,
        per_query_limit=args.per_query,
        max_videos=args.max_videos,
        styles=styles,
        extra_queries=extra_queries,
        include_general_queries=not args.no_general_queries,
        exclude_tutorials=not args.include_tutorials,
        request_delay_sec=args.delay,
        workers=args.workers,
        cache_path=None if args.no_cache else Path(".cache/youtube_cache.sqlite"),
    )

    scraper = YouTubeAIVideoScraper(config)
    console.print(
        f"[bold cyan]Scraping YouTube AI videos[/bold cyan] "
        f"(min_views={config.min_views:,}, per_query={config.per_query_limit}, workers={config.workers})"
    )

    records = scraper.scrape(on_progress=lambda msg: console.print(f"  [dim]{msg}[/dim]"))

    out_dir = Path(args.output_dir)
    json_path = export_json(records, out_dir / "videos.json")
    csv_path = export_csv(records, out_dir / "videos.csv")
    md_path = export_markdown_report(records, out_dir / "report.md")
    dash_path = export_dashboard_html(records, out_dir / "dashboard.html")

    table = Table(title=f"Scraped {len(records)} Qualifying AI Videos (>= {config.min_views:,} views)")
    table.add_column("Style", style="cyan")
    table.add_column("Title", max_width=40)
    table.add_column("Views", justify="right", style="green")
    table.add_column("Outlier", justify="right")
    table.add_column("Est. Mid USD", justify="right", style="yellow")
    table.add_column("$/Min", justify="right")

    for r in records[:25]:
        mid = f"${r.earnings.estimated_mid_usd:,.0f}" if r.earnings else "N/A"
        roi = f"${r.earnings.usd_per_minute:,.0f}" if (r.earnings and r.earnings.usd_per_minute is not None) else "—"
        out = f"{r.outlier_score:.1f}x" if r.outlier_score is not None else "—"
        table.add_row(r.art_style, r.title[:39], f"{r.views:,}", out, mid, roi)

    console.print(table)
    console.print(f"[green]Saved:[/green] {json_path}, {csv_path}, {md_path}, {dash_path}")

    if args.update_skills:
        skills_dir = Path(args.skills_dir)
        paths = generate_all_skills(skills_dir, records=records)
        console.print(f"[green]Updated {len(paths)} skill files in {skills_dir}[/green]")

    return 0


def _cmd_analyze_url(args: argparse.Namespace) -> int:
    scraper = YouTubeAIVideoScraper(ScrapeConfig(exclude_tutorials=False))
    record = scraper.analyze_url(args.url)
    if not record:
        console.print("[red]Could not fetch metadata for URL.[/red]")
        return 1

    if args.json:
        print(json.dumps(record.to_dict(), indent=2, ensure_ascii=False))
        return 0

    console.print(f"[bold]{record.title}[/bold] ({record.url})")
    console.print(f"Channel: {record.channel} | Views: {record.views:,} | Likes: {record.likes}")
    console.print(
        f"Art Style: [cyan]{record.art_style_label}[/cyan] (`{record.art_style}`, "
        f"conf={record.art_style_confidence:.2f}) | AI conf={record.ai_confidence:.2f}"
    )
    if record.detected_ai_tools:
        console.print(f"Detected Tools: {', '.join(record.detected_ai_tools)}")
    if record.storyline:
        console.print(f"Storyline Archetype: {record.storyline.narrative_archetype}")
        console.print(f"Summary: {record.storyline.summary}")
    if record.earnings:
        console.print(
            f"Estimated Earnings: ${record.earnings.estimated_low_usd:,.0f} – "
            f"${record.earnings.estimated_high_usd:,.0f} "
            f"(mid: ${record.earnings.estimated_mid_usd:,.0f})"
        )
    console.print(f"Recommended RE Skill: .agents/skills/re-style-{record.art_style}/SKILL.md")
    return 0


def _cmd_generate_skills(args: argparse.Namespace) -> int:
    records: list[VideoRecord] = []
    if args.from_json:
        records = _load_records_from_json(Path(args.from_json))
    paths = generate_all_skills(Path(args.skills_dir), records=records)
    console.print(f"[green]Generated {len(paths)} skill files in {args.skills_dir}[/green]")
    return 0


def _cmd_list_styles(_args: argparse.Namespace) -> int:
    table = Table(title="Supported AI Video Art Styles")
    table.add_column("Slug", style="cyan")
    table.add_column("Label", style="bold")
    table.add_column("RPM Mult", justify="right")
    table.add_column("Description")
    for slug, spec in ART_STYLES.items():
        table.add_row(slug, spec.label, f"{spec.rpm_multiplier:.2f}x", spec.short_description)
    console.print(table)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="agentx-scrape",
        description="Scrape 500k+ YouTube AI-generated videos, categorize art styles & storylines, estimate earnings, and generate REA-inspired reverse-engineering skills.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_scrape = sub.add_parser("scrape", help="Scrape YouTube for 500k+ AI-generated videos")
    p_scrape.add_argument("--min-views", type=int, default=500_000, help="Minimum view count (default: 500000)")
    p_scrape.add_argument("--per-query", type=int, default=20, help="Search results to scan per query (default: 20)")
    p_scrape.add_argument("--max-videos", type=int, default=None, help="Cap total enriched videos")
    p_scrape.add_argument("--styles", type=str, default=None, help="Comma-separated art style slugs to target")
    p_scrape.add_argument("--query", action="append", default=[], help="Additional custom search query (repeatable)")
    p_scrape.add_argument("--no-general-queries", action="store_true", help="Skip general AI discovery queries")
    p_scrape.add_argument("--include-tutorials", action="store_true", help="Include 'how to make AI video' tutorials")
    p_scrape.add_argument("--delay", type=float, default=0.05, help="Delay between requests per worker in seconds")
    p_scrape.add_argument("--workers", type=int, default=6, help="Concurrent worker threads (default: 6)")
    p_scrape.add_argument("--no-cache", action="store_true", help="Disable SQLite metadata cache")
    p_scrape.add_argument("--output-dir", type=str, default="output", help="Directory for JSON/CSV/Markdown outputs")
    p_scrape.add_argument("--update-skills", action="store_true", help="Regenerate .agents/skills with scraped benchmarks")
    p_scrape.add_argument("--skills-dir", type=str, default=".agents/skills", help="Skills output directory")
    p_scrape.set_defaults(func=_cmd_scrape)

    p_url = sub.add_parser("analyze-url", help="Analyze and categorize a single YouTube video URL")
    p_url.add_argument("url", type=str, help="YouTube video URL")
    p_url.add_argument("--json", action="store_true", help="Print JSON output")
    p_url.set_defaults(func=_cmd_analyze_url)

    p_skills = sub.add_parser("generate-skills", help="Generate REA-inspired reverse-engineering skills per art style")
    p_skills.add_argument("--from-json", type=str, default=None, help="Optional videos.json to embed live benchmarks")
    p_skills.add_argument("--skills-dir", type=str, default=".agents/skills", help="Target skills directory")
    p_skills.set_defaults(func=_cmd_generate_skills)

    p_styles = sub.add_parser("list-styles", help="List all supported AI art styles")
    p_styles.set_defaults(func=_cmd_list_styles)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
