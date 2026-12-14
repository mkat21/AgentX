"""Exporters for JSON, CSV, and Markdown reports grouped by art style."""

from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path

from .models import VideoRecord
from .taxonomy import ART_STYLES


def _fmt_num(n: int | None) -> str:
    if n is None:
        return "N/A"
    if n >= 1_000_000:
        return f"{n / 1_000_000:.2f}M"
    if n >= 1_000:
        return f"{n / 1_000:.1f}K"
    return str(n)


def _fmt_usd(val: float | None) -> str:
    if val is None:
        return "N/A"
    return f"${val:,.0f}"


def export_json(records: list[VideoRecord], path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "total_videos": len(records),
        "by_art_style_counts": _count_by_style(records),
        "videos": [r.to_dict() for r in records],
    }
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return path


def export_csv(records: list[VideoRecord], path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = [r.to_flat_row() for r in records]
    fieldnames = list(rows[0].keys()) if rows else [
        "video_id", "url", "title", "channel", "upload_date", "format",
        "duration_seconds", "views", "likes", "like_ratio_pct", "art_style",
        "art_style_label", "art_style_confidence", "ai_confidence",
        "detected_ai_tools", "storyline_archetype", "storyline_hook",
        "storyline_summary", "storyline_themes", "estimated_earning_low_usd",
        "estimated_earning_mid_usd", "estimated_earning_high_usd", "rpm_mid_usd",
        "discovery_query",
    ]
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    return path


def _count_by_style(records: list[VideoRecord]) -> dict[str, int]:
    counts: dict[str, int] = defaultdict(int)
    for r in records:
        counts[r.art_style] += 1
    return dict(sorted(counts.items(), key=lambda kv: kv[1], reverse=True))


def export_markdown_report(records: list[VideoRecord], path: Path) -> Path:
    """Generate a structured Markdown report grouped by art style with earnings & storylines."""
    path.parent.mkdir(parents=True, exist_ok=True)
    grouped: dict[str, list[VideoRecord]] = defaultdict(list)
    for r in records:
        grouped[r.art_style].append(r)

    total_views = sum(r.views for r in records)
    total_mid_usd = sum(r.earnings.estimated_mid_usd for r in records if r.earnings)

    lines: list[str] = [
        "# YouTube AI-Generated Videos Report (500K+ Views)",
        "",
        f"- **Total Qualifying Videos:** {len(records)}",
        f"- **Combined Views:** {_fmt_num(total_views)}",
        f"- **Combined Mid-Point Est. AdSense Earnings:** {_fmt_usd(total_mid_usd)}",
        f"- **Art Styles Covered:** {len(grouped)} / {len(ART_STYLES)}",
        "",
        "## Summary by Art Style",
        "",
        "| Art Style | Videos | Total Views | Avg Likes | Est. Earnings (Mid Total) | Reverse-Engineering Skill |",
        "| --- | ---: | ---: | ---: | ---: | --- |",
    ]

    for slug, spec in ART_STYLES.items():
        vids = grouped.get(slug, [])
        if not vids:
            continue
        s_views = sum(v.views for v in vids)
        like_vals = [v.likes for v in vids if v.likes is not None]
        avg_likes = int(sum(like_vals) / len(like_vals)) if like_vals else None
        s_mid = sum(v.earnings.estimated_mid_usd for v in vids if v.earnings)
        lines.append(
            f"| **{spec.label}** (`{slug}`) | {len(vids)} | {_fmt_num(s_views)} | "
            f"{_fmt_num(avg_likes)} | {_fmt_usd(s_mid)} | `.agents/skills/re-style-{slug}/SKILL.md` |"
        )

    lines.append("")

    for slug, spec in ART_STYLES.items():
        vids = grouped.get(slug, [])
        if not vids:
            continue
        vids_sorted = sorted(vids, key=lambda v: v.views, reverse=True)
        lines.extend([
            f"## {spec.label} (`{slug}`)",
            "",
            f"*{spec.short_description}*",
            "",
            "| Title | Channel | Format | Views | Likes | Est. Earnings (Low–High) | Storyline Archetype |",
            "| --- | --- | --- | ---: | ---: | ---: | --- |",
        ])
        for v in vids_sorted:
            fmt = "Short" if v.is_short else f"Long ({v.duration_seconds // 60}m{v.duration_seconds % 60:02d}s)"
            earn = (
                f"{_fmt_usd(v.earnings.estimated_low_usd)}–{_fmt_usd(v.earnings.estimated_high_usd)}"
                if v.earnings
                else "N/A"
            )
            archetype = v.storyline.narrative_archetype if v.storyline else "N/A"
            safe_title = v.title.replace("|", "\\|")
            lines.append(
                f"| [{safe_title}]({v.url}) | {v.channel.replace('|', '\\|')} | {fmt} | "
                f"{_fmt_num(v.views)} | {_fmt_num(v.likes)} | {earn} | {archetype} |"
            )

        lines.append("")
        lines.append("### Top Storyline Breakdowns")
        lines.append("")
        for v in vids_sorted[:5]:
            if not v.storyline:
                continue
            tools = ", ".join(v.detected_ai_tools) if v.detected_ai_tools else "Unstated (infer via visual forensics)"
            lines.append(f"- **{v.title}** ({_fmt_num(v.views)} views, {_fmt_num(v.likes)} likes)")
            lines.append(f"  - **Archetype:** {v.storyline.narrative_archetype} | **Pacing:** {v.storyline.pacing_format}")
            lines.append(f"  - **Storyline:** {v.storyline.summary}")
            lines.append(f"  - **Detected Tools:** {tools}")
        lines.append("")

    path.write_text("\n".join(lines), encoding="utf-8")
    return path
