"""Channel-level revenue, content-type, art-style, and replication blueprint analyzer."""

from __future__ import annotations

import csv
import json
import logging
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

import yt_dlp

from .classifier import classify_video, detect_ai_tools
from .earnings import detect_language, estimate_earnings
from .models import VideoRecord
from .taxonomy import ART_STYLES

logger = logging.getLogger(__name__)


class _SilentLogger:
    def debug(self, msg: str) -> None:
        pass

    def warning(self, msg: str) -> None:
        pass

    def error(self, msg: str) -> None:
        logger.debug("yt-dlp channel error: %s", msg)


@dataclass(slots=True)
class ChannelVideoItem:
    """Lightweight recent video from a channel's catalog."""

    video_id: str
    url: str
    title: str
    views: int
    duration_seconds: int
    estimated_mid_usd: float
    art_style: str


@dataclass(slots=True)
class ChannelProfile:
    """Aggregated channel-level revenue, art-style, content-type, and replication profile."""

    channel_id: str
    channel_name: str
    channel_url: str
    subscribers: int | None
    language: str
    language_tier: str
    recent_videos_analyzed: int
    total_recent_views: int
    avg_views_per_video: int
    hits_500k_count: int
    hit_rate_500k_pct: float
    median_duration_minutes: float
    est_recent_revenue_low_usd: float
    est_recent_revenue_mid_usd: float
    est_recent_revenue_high_usd: float
    avg_revenue_per_video_usd: float
    est_monthly_revenue_usd: float
    dominant_art_style: str
    dominant_art_style_label: str
    style_consistency_pct: float
    content_type: str
    replication_formula: str
    booming_status: str  # "booming", "growing", "dormant"
    booming_score: float
    latest_known_upload: str
    detected_tools: list[str] = field(default_factory=list)
    re_skill_path: str = ""
    prompt_skeleton: str = ""
    typical_toolchain: list[str] = field(default_factory=list)
    top_videos: list[ChannelVideoItem] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def to_flat_row(self) -> dict[str, Any]:
        return {
            "channel_name": self.channel_name,
            "channel_url": self.channel_url,
            "booming_status": self.booming_status,
            "booming_score": self.booming_score,
            "subscribers": self.subscribers or "",
            "dominant_art_style": self.dominant_art_style,
            "dominant_art_style_label": self.dominant_art_style_label,
            "style_consistency_pct": self.style_consistency_pct,
            "content_type": self.content_type,
            "median_duration_min": self.median_duration_minutes,
            "recent_videos_analyzed": self.recent_videos_analyzed,
            "total_recent_views": self.total_recent_views,
            "avg_views_per_video": self.avg_views_per_video,
            "hits_500k_count": self.hits_500k_count,
            "hit_rate_500k_pct": self.hit_rate_500k_pct,
            "est_recent_revenue_mid_usd": self.est_recent_revenue_mid_usd,
            "avg_revenue_per_video_usd": self.avg_revenue_per_video_usd,
            "est_monthly_revenue_usd": self.est_monthly_revenue_usd,
            "language": self.language,
            "language_tier": self.language_tier,
            "latest_known_upload": self.latest_known_upload,
            "detected_tools": ", ".join(self.detected_tools),
            "replication_formula": self.replication_formula,
            "re_skill_path": self.re_skill_path,
        }


def _infer_content_type_and_formula(
    titles: list[str],
    durations: list[int],
    dominant_style: str,
) -> tuple[str, str]:
    """Infer repeatable content format and actionable replication formula from a channel's catalog."""
    joined = " ".join(titles).lower()
    valid_durs = [d for d in durations if d > 0]
    med_min = (sorted(valid_durs)[len(valid_durs) // 2] / 60.0) if valid_durs else 5.0

    has_full_movie = bool(re.search(r"\b(full movie|complete story|marathon|1 hour|complete movie)\b", joined))
    has_parts = bool(re.search(r"\b(part\s*\d+|episode\s*\d+|chapter\s*\w+|ep\.?\s*\d+)\b", joined))
    has_trailer = bool(re.search(r"\b(trailer|super panavision|concept|parody|commercial|ad 19\d\d)\b", joined))
    has_cat_animal = bool(re.search(r"\b(cat|kitten|puppy|dog|animal)\b", joined))

    if has_full_movie and med_min >= 20:
        return (
            "Full-Length AI Movies & Compilations (30m+)",
            "Release 15–30 min serialized chapters/parts, then stitch them into 60–100m 'FULL MOVIE' compilations to maximize mid-roll RPM and session watch time.",
        )
    if has_cat_animal and dominant_style == "3d-pixar-disney":
        return (
            "3D Pixar Animal / Cat Stories (8–15m)",
            "Build a recurring 3D Pixar-style animal character (--cref locked) with silent/simple emotional rags-to-riches arcs timed to 8–12m for mid-roll ads.",
        )
    if has_trailer and med_min <= 5.0:
        return (
            "Retro / Pop-Culture AI Concept Trailers (1–4m)",
            "Reimagine recognizable IP or 1950s/80s nostalgia as high-craft 90–180s concept trailers/commercials with period-accurate audio & grain.",
        )
    if has_parts and med_min >= 8:
        return (
            "Serialized AI Narrative Episodes (8–25m)",
            "Produce cliffhanger-driven episodic stories (Part 1, 2, 3) in a consistent art style so viewers binge the entire playlist.",
        )
    if med_min <= 1.2:
        return (
            "Viral AI Shorts / Micro-Loops (<60s)",
            "Publish high-frequency (<60s) visual hook Shorts with instant 2-second visual payoff; monetize via massive volume or funnel to long-form compilations.",
        )
    if dominant_style == "historical-epic-documentary":
        return (
            "AI Historical / Documentary Epics (10m+)",
            "Narrate immersive ancient history or 'POV: Day in the Life' documentaries at 10–30m length to capture high educational/documentary RPM.",
        )
    if dominant_style == "surreal-horror-liminal":
        return (
            "AI Surreal Horror / Found Footage (3–12m)",
            "Combine eerie found-footage/analog-horror aesthetics with slow-burn dread and 8m+ pacing for strong retention and high like-to-view engagement.",
        )
    if med_min >= 8:
        return (
            "Long-Form AI Short Films (8–20m)",
            "Craft 8–15 min high-concept AI films (sci-fi, fantasy, or drama) with strong 3-act hooks to unlock mid-roll ads at $4–$6 RPM.",
        )
    return (
        "Cinematic AI Micro-Short Films (2–8m)",
        "Publish high-polish 3–6 min narrative AI short films centered on one bold 'What If' premise with festival-grade sound design.",
    )


def _recency_days(upload_date: str | None) -> int:
    if not upload_date or len(upload_date) != 8:
        return 180
    try:
        dt = datetime.strptime(upload_date, "%Y%m%d").replace(tzinfo=timezone.utc)
        return max(1, (datetime.now(timezone.utc) - dt).days)
    except ValueError:
        return 180


def analyze_channels_from_videos(
    seed_videos: list[VideoRecord],
    videos_per_channel: int = 15,
    workers: int = 6,
    on_progress: Callable[[str], None] | None = None,
) -> list[ChannelProfile]:
    """Inspect each unique channel's recent catalog to identify booming AI revenue channels."""
    # Group seed records by channel_id
    by_channel: dict[str, list[VideoRecord]] = {}
    for v in seed_videos:
        if not v.channel_id:
            continue
        by_channel.setdefault(v.channel_id, []).append(v)

    ydl_opts = {
        "quiet": True,
        "no_warnings": True,
        "extract_flat": True,
        "skip_download": True,
        "ignoreerrors": True,
        "playlistend": videos_per_channel,
        "logger": _SilentLogger(),
    }

    def _inspect_one(channel_id: str, seeds: list[VideoRecord]) -> ChannelProfile | None:
        primary_seed = max(seeds, key=lambda r: r.views)
        if channel_id.startswith("@"):
            public_channel_url = f"https://www.youtube.com/{channel_id}"
            channel_url = f"https://www.youtube.com/{channel_id}/videos"
        else:
            public_channel_url = f"https://www.youtube.com/channel/{channel_id}"
            channel_url = f"https://www.youtube.com/channel/{channel_id}/videos"

        entries: list[dict] = []
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            try:
                info = ydl.extract_info(channel_url, download=False)
                entries = [e for e in ((info or {}).get("entries") or []) if e and e.get("id")]
            except Exception as exc:
                logger.warning("Channel fetch failed for %s: %s", channel_id, exc)

        # Fallback to seed videos if channel tab fetch returned empty
        if not entries:
            entries = [
                {
                    "id": s.video_id,
                    "title": s.title,
                    "view_count": s.views,
                    "duration": s.duration_seconds,
                }
                for s in seeds
            ]

        titles: list[str] = []
        durations: list[int] = []
        style_counts: Counter[str] = Counter()
        video_items: list[ChannelVideoItem] = []
        total_views = 0
        hits_500k = 0
        rev_low = 0.0
        rev_mid = 0.0
        rev_high = 0.0
        ai_relevant_count = 0

        # Detect channel language from combined recent titles + seed description
        sample_text = " ".join(str(e.get("title") or "") for e in entries[:8])
        lang, lang_tier = detect_language(sample_text, primary_seed.description_snippet, primary_seed.language)

        all_tools: set[str] = set()
        for s in seeds:
            all_tools.update(s.detected_ai_tools)

        for entry in entries:
            vid = str(entry.get("id"))
            title = str(entry.get("title") or "").strip()
            views = int(entry.get("view_count") or 0)
            dur = int(entry.get("duration") or 0)
            is_short = (0 < dur <= 60)

            titles.append(title)
            if dur > 0:
                durations.append(dur)

            cls = classify_video(
                title=title,
                description="",
                tags=[],
                channel=primary_seed.channel,
                exclude_tutorials=True,
            )
            # If title itself doesn't explicitly say "AI" (common on dedicated AI film channels),
            # inherit the channel's seed art style when classifier fell back to default with low confidence
            style_slug = cls.art_style
            if cls.art_style_confidence <= 0.40:
                style_slug = primary_seed.art_style

            style_counts[style_slug] += 1
            if cls.is_ai_video or "ai" in primary_seed.channel.lower() or primary_seed.ai_confidence >= 0.45:
                ai_relevant_count += 1
            all_tools.update(detect_ai_tools(title))

            est = estimate_earnings(
                views=views,
                duration_seconds=dur,
                is_short=is_short,
                art_style=style_slug,
                language_tier=lang_tier,
            )
            total_views += views
            if views >= 500_000:
                hits_500k += 1
            rev_low += est.estimated_low_usd
            rev_mid += est.estimated_mid_usd
            rev_high += est.estimated_high_usd

            video_items.append(
                ChannelVideoItem(
                    video_id=vid,
                    url=f"https://www.youtube.com/watch?v={vid}",
                    title=title,
                    views=views,
                    duration_seconds=dur,
                    estimated_mid_usd=round(est.estimated_mid_usd, 2),
                    art_style=style_slug,
                )
            )

        n = len(video_items)
        if n == 0:
            return None

        # Filter out non-AI general commentary channels (e.g., reaction channels with 1 Sora video)
        non_ai_commentary = (
            primary_seed.ai_confidence < 0.45
            and hits_500k <= 1
            and "ai" not in primary_seed.channel.lower()
            and not any("ai" in t.lower() or "film" in t.lower() or "movie" in t.lower() or "panavision" in t.lower() for t in titles[:5])
        )
        if non_ai_commentary:
            return None

        dominant_style, dominant_cnt = style_counts.most_common(1)[0]
        style_spec = ART_STYLES[dominant_style]
        style_consistency = round((dominant_cnt / n) * 100.0, 1)

        valid_durs = sorted(d for d in durations if d > 0)
        med_dur_min = round((valid_durs[len(valid_durs) // 2] / 60.0), 1) if valid_durs else 0.0

        avg_views = int(total_views / n)
        hit_rate = round((hits_500k / n) * 100.0, 1)
        avg_rev = round(rev_mid / n, 2)

        latest_upload = max((s.upload_date or "" for s in seeds), default="")
        days_since = _recency_days(latest_upload)

        # Estimate monthly revenue run-rate from recent 15-video catalog & recency window
        # Active channels (uploaded within 90d) typically accumulate their last 15 videos over ~2–4 months
        if days_since <= 45:
            est_monthly = round(rev_mid / 2.5, 2)
        elif days_since <= 120:
            est_monthly = round(rev_mid / 4.0, 2)
        elif days_since <= 365:
            est_monthly = round(rev_mid / 8.0, 2)
        else:
            est_monthly = round(rev_mid / 18.0, 2)

        if days_since <= 120 and (est_monthly >= 3000 or (hits_500k >= 2 and rev_mid >= 8000)):
            status = "booming"
        elif days_since <= 240 and rev_mid >= 3000:
            status = "growing"
        else:
            status = "dormant"

        # Booming score favors active recent channels with high monthly revenue & repeatable 500k+ hits
        recency_factor = 1.4 if days_since <= 60 else (1.1 if days_since <= 150 else 0.45)
        repeatability_factor = 1.0 + min(0.8, hits_500k * 0.15)
        booming_score = round((est_monthly / 1000.0) * recency_factor * repeatability_factor, 1)

        content_type, formula = _infer_content_type_and_formula(titles, durations, dominant_style)
        top_vids = sorted(video_items, key=lambda x: x.views, reverse=True)[:5]

        return ChannelProfile(
            channel_id=channel_id,
            channel_name=primary_seed.channel,
            channel_url=public_channel_url,
            subscribers=primary_seed.channel_subscribers,
            language=lang,
            language_tier=lang_tier,
            recent_videos_analyzed=n,
            total_recent_views=total_views,
            avg_views_per_video=avg_views,
            hits_500k_count=hits_500k,
            hit_rate_500k_pct=hit_rate,
            median_duration_minutes=med_dur_min,
            est_recent_revenue_low_usd=round(rev_low, 2),
            est_recent_revenue_mid_usd=round(rev_mid, 2),
            est_recent_revenue_high_usd=round(rev_high, 2),
            avg_revenue_per_video_usd=avg_rev,
            est_monthly_revenue_usd=est_monthly,
            dominant_art_style=dominant_style,
            dominant_art_style_label=style_spec.label,
            style_consistency_pct=style_consistency,
            content_type=content_type,
            replication_formula=formula,
            booming_status=status,
            booming_score=booming_score,
            latest_known_upload=latest_upload,
            detected_tools=sorted(all_tools),
            re_skill_path=f".agents/skills/re-style-{dominant_style}/SKILL.md",
            prompt_skeleton=style_spec.prompt_skeleton,
            typical_toolchain=list(style_spec.typical_toolchain),
            top_videos=top_vids,
        )

    profiles: list[ChannelProfile] = []
    items = list(by_channel.items())
    max_w = max(1, min(workers, len(items) or 1))
    with ThreadPoolExecutor(max_workers=max_w) as pool:
        futs = {pool.submit(_inspect_one, cid, seeds): cid for cid, seeds in items}
        done = 0
        for fut in as_completed(futs):
            done += 1
            try:
                prof = fut.result()
            except Exception as exc:
                logger.warning("Channel worker error: %s", exc)
                continue
            if prof:
                profiles.append(prof)
            if on_progress and (done % 5 == 0 or done == len(items)):
                on_progress(f"Channels [{done}/{len(items)}]: {len(profiles)} AI channels profiled")

    profiles.sort(key=lambda p: (p.booming_score, p.est_monthly_revenue_usd), reverse=True)
    return profiles


def export_channels_json(profiles: list[ChannelProfile], path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "total_channels": len(profiles),
        "booming_channels": sum(1 for p in profiles if p.booming_status == "booming"),
        "channels": [p.to_dict() for p in profiles],
    }
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return path


def export_channels_csv(profiles: list[ChannelProfile], path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = [p.to_flat_row() for p in profiles]
    if not rows:
        path.write_text("", encoding="utf-8")
        return path
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    return path


def export_channels_markdown(profiles: list[ChannelProfile], path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    booming = [p for p in profiles if p.booming_status == "booming"]
    lines = [
        "# Booming AI YouTube Channels — Revenue & Replication Playbook",
        "",
        f"- **Total AI Channels Profiled:** {len(profiles)}",
        f"- **Currently Booming Channels:** {len(booming)}",
        "",
        "| Channel | Status | Est. Monthly Rev | Recent 15-Vid Rev | 500K+ Hits | Art Style | Content Type | Median Runtime | RE Skill |",
        "| --- | --- | ---: | ---: | ---: | --- | --- | ---: | --- |",
    ]
    for p in profiles:
        badge = "🔥 Booming" if p.booming_status == "booming" else ("📈 Growing" if p.booming_status == "growing" else "🧊 Dormant")
        lines.append(
            f"| [{p.channel_name}]({p.channel_url}) | {badge} | ${p.est_monthly_revenue_usd:,.0f}/mo | "
            f"${p.est_recent_revenue_mid_usd:,.0f} | {p.hits_500k_count}/{p.recent_videos_analyzed} ({p.hit_rate_500k_pct:.0f}%) | "
            f"{p.dominant_art_style_label} | {p.content_type} | {p.median_duration_minutes:.1f}m | `{p.re_skill_path}` |"
        )
    lines.append("")
    lines.append("## Top Booming Channels — Replication Blueprints")
    lines.append("")
    for p in booming[:15]:
        lines.extend([
            f"### {p.channel_name} — ~${p.est_monthly_revenue_usd:,.0f}/mo ({p.dominant_art_style_label})",
            f"- **Channel:** {p.channel_url} | **Subs:** {p.subscribers:,}" if p.subscribers else f"- **Channel:** {p.channel_url}",
            f"- **Content Type:** {p.content_type} (Median runtime: {p.median_duration_minutes:.1f}m, Style consistency: {p.style_consistency_pct:.0f}%)",
            f"- **500K+ Hit Rate:** {p.hits_500k_count}/{p.recent_videos_analyzed} videos ({p.hit_rate_500k_pct:.0f}%) | **Avg $/Video:** ${p.avg_revenue_per_video_usd:,.0f}",
            f"- **Replication Formula:** {p.replication_formula}",
            f"- **Reverse-Engineering Skill:** `{p.re_skill_path}`",
            "- **Top Videos:**",
        ])
        for tv in p.top_videos[:3]:
            lines.append(f"  - [{tv.title}]({tv.url}) — {tv.views:,} views · ~${tv.estimated_mid_usd:,.0f}")
        lines.append("")

    path.write_text("\n".join(lines), encoding="utf-8")
    return path
