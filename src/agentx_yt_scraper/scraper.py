"""Concurrent two-stage YouTube AI video scraper with SQLite caching."""

from __future__ import annotations

import logging
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Iterable

import yt_dlp

from .cache import VideoMetadataCache
from .classifier import classify_video, is_likely_non_creation_title
from .earnings import detect_language, estimate_earnings
from .models import VideoRecord
from .storyline import extract_storyline
from .taxonomy import ART_STYLES, GENERAL_AI_DISCOVERY_QUERIES

logger = logging.getLogger(__name__)


class _SilentYDLLogger:
    def debug(self, msg: str) -> None:
        pass

    def warning(self, msg: str) -> None:
        pass

    def error(self, msg: str) -> None:
        logger.debug("yt-dlp error: %s", msg)


@dataclass(slots=True)
class ScrapeConfig:
    """Configuration for a YouTube AI video scrape run."""

    min_views: int = 500_000
    per_query_limit: int = 25
    max_videos: int | None = None
    styles: list[str] | None = None
    extra_queries: list[str] | None = None
    include_general_queries: bool = True
    exclude_tutorials: bool = True
    request_delay_sec: float = 0.05
    workers: int = 6
    cache_path: Path | None = Path(".cache/youtube_cache.sqlite")
    cache_ttl_seconds: int = 86_400


def build_discovery_queries(config: ScrapeConfig) -> list[tuple[str, str]]:
    """Assemble deduplicated (style_hint, query) pairs across art styles and general AI queries."""
    pairs: list[tuple[str, str]] = []
    seen: set[str] = set()
    target_styles = config.styles or list(ART_STYLES.keys())

    for slug in target_styles:
        spec = ART_STYLES.get(slug)
        if not spec:
            continue
        for q in spec.search_queries:
            q_clean = q.strip()
            if q_clean and q_clean.lower() not in seen:
                seen.add(q_clean.lower())
                pairs.append((slug, q_clean))

    if config.include_general_queries and not config.styles:
        for q in GENERAL_AI_DISCOVERY_QUERIES:
            q_clean = q.strip()
            if q_clean and q_clean.lower() not in seen:
                seen.add(q_clean.lower())
                pairs.append(("general", q_clean))

    if config.extra_queries:
        for q in config.extra_queries:
            q_clean = q.strip()
            if q_clean and q_clean.lower() not in seen:
                seen.add(q_clean.lower())
                pairs.append(("custom", q_clean))

    return pairs


def _detect_is_short(info: dict, duration: int) -> bool:
    url = str(info.get("webpage_url") or info.get("url") or "")
    if "/shorts/" in url:
        return True
    if 0 < duration <= 60:
        return True
    width = info.get("width")
    height = info.get("height")
    if width and height and height > width and duration <= 180:
        return True
    return False


def _compute_views_per_day(views: int, upload_date: str | None) -> float | None:
    if not upload_date or len(str(upload_date)) != 8:
        return None
    try:
        dt = datetime.strptime(str(upload_date), "%Y%m%d").replace(tzinfo=timezone.utc)
    except ValueError:
        return None
    days = max(1, (datetime.now(timezone.utc) - dt).days)
    return round(views / days, 1)


def _record_from_info(
    info: dict,
    discovery_query: str = "",
    exclude_tutorials: bool = True,
) -> tuple[VideoRecord | None, bool]:
    """Convert raw yt-dlp metadata dict into (VideoRecord, is_ai_video)."""
    video_id = str(info.get("id") or "").strip()
    if not video_id:
        return None, False

    views = int(info.get("view_count") or 0)
    likes_raw = info.get("like_count")
    likes = int(likes_raw) if likes_raw is not None else None
    comments_raw = info.get("comment_count")
    comments = int(comments_raw) if comments_raw is not None else None
    subs_raw = info.get("channel_follower_count")
    channel_subscribers = int(subs_raw) if (subs_raw is not None and int(subs_raw) > 0) else None
    duration = int(info.get("duration") or 0)
    is_short = _detect_is_short(info, duration)

    title = str(info.get("title") or "").strip()
    description = str(info.get("description") or "").strip()
    tags = [str(t) for t in (info.get("tags") or []) if t]
    channel = str(info.get("channel") or info.get("uploader") or "Unknown").strip()
    channel_id = info.get("channel_id") or info.get("uploader_id")
    upload_date = info.get("upload_date")
    url = str(info.get("webpage_url") or f"https://www.youtube.com/watch?v={video_id}")

    language, language_tier = detect_language(
        title=title,
        description=description,
        raw_language=info.get("language"),
    )

    cls = classify_video(
        title=title,
        description=description,
        tags=tags,
        channel=channel,
        discovery_query=discovery_query,
        exclude_tutorials=exclude_tutorials,
    )

    storyline = extract_storyline(
        title=title,
        description=description,
        chapters=info.get("chapters"),
        tags=tags,
        duration_seconds=duration,
        is_short=is_short,
    )

    earnings = estimate_earnings(
        views=views,
        duration_seconds=duration,
        is_short=is_short,
        art_style=cls.art_style,
        language_tier=language_tier,
    )

    like_ratio = round((likes / views) * 100.0, 2) if (likes is not None and views > 0) else None
    comment_ratio = round((comments / views) * 100.0, 3) if (comments is not None and views > 0) else None
    outlier_score = round(views / channel_subscribers, 2) if channel_subscribers else None
    views_per_day = _compute_views_per_day(views, str(upload_date) if upload_date else None)
    desc_snippet = description[:360].replace("\n", " ").strip()

    record = VideoRecord(
        video_id=video_id,
        url=url,
        title=title,
        channel=channel,
        channel_id=str(channel_id) if channel_id else None,
        upload_date=str(upload_date) if upload_date else None,
        duration_seconds=duration,
        is_short=is_short,
        views=views,
        likes=likes,
        like_ratio_pct=like_ratio,
        art_style=cls.art_style,
        art_style_label=cls.art_style_label,
        art_style_confidence=cls.art_style_confidence,
        secondary_art_styles=cls.secondary_art_styles,
        ai_confidence=cls.ai_confidence,
        ai_signals=cls.ai_signals,
        detected_ai_tools=cls.detected_tools,
        storyline=storyline,
        earnings=earnings,
        tags=tags[:20],
        description_snippet=desc_snippet,
        discovery_query=discovery_query,
        scraped_at=datetime.now(timezone.utc).isoformat(timespec="seconds"),
        channel_subscribers=channel_subscribers,
        outlier_score=outlier_score,
        comments=comments,
        comment_ratio_pct=comment_ratio,
        views_per_day=views_per_day,
        language=language,
        language_tier=language_tier,
    )
    return record, cls.is_ai_video


class YouTubeAIVideoScraper:
    """Concurrent two-stage YouTube scraper filtering strictly for 500k+ AI-generated videos."""

    def __init__(self, config: ScrapeConfig | None = None) -> None:
        self.config = config or ScrapeConfig()
        self.cache = (
            VideoMetadataCache(self.config.cache_path, ttl_seconds=self.config.cache_ttl_seconds)
            if self.config.cache_path
            else None
        )

    def _flat_ydl_opts(self) -> dict:
        return {
            "quiet": True,
            "no_warnings": True,
            "extract_flat": True,
            "skip_download": True,
            "ignoreerrors": True,
            "logger": _SilentYDLLogger(),
        }

    def _full_ydl_opts(self) -> dict:
        return {
            "quiet": True,
            "no_warnings": True,
            "extract_flat": False,
            "skip_download": True,
            "ignoreerrors": True,
            "ignore_no_formats_error": True,
            "js_runtimes": {"node": {}},
            "logger": _SilentYDLLogger(),
        }

    def _search_one_query(self, style_hint: str, query: str) -> list[dict]:
        search_url = f"ytsearch{self.config.per_query_limit}:{query}"
        found: list[dict] = []
        with yt_dlp.YoutubeDL(self._flat_ydl_opts()) as ydl:
            try:
                result = ydl.extract_info(search_url, download=False)
            except Exception as exc:
                logger.warning("Search failed for %r: %s", query, exc)
                return found

        entries = (result or {}).get("entries") or []
        for entry in entries:
            if not entry:
                continue
            vid = entry.get("id")
            if not vid:
                continue
            title = str(entry.get("title") or "")
            if self.config.exclude_tutorials and is_likely_non_creation_title(title):
                continue
            view_count = entry.get("view_count")
            if view_count is not None and int(view_count) < self.config.min_views:
                continue
            found.append(
                {
                    "id": vid,
                    "url": entry.get("url") or f"https://www.youtube.com/watch?v={vid}",
                    "title": title,
                    "view_count": int(view_count) if view_count is not None else None,
                    "discovery_query": query,
                    "style_hint": style_hint,
                }
            )
        if self.config.request_delay_sec > 0:
            time.sleep(self.config.request_delay_sec)
        return found

    def discover_candidates(
        self,
        query_pairs: Iterable[tuple[str, str]],
        on_progress: Callable[[str], None] | None = None,
    ) -> dict[str, dict]:
        """Stage 1: Concurrent flat search with immediate >= min_views & tutorial pre-filtering."""
        pairs = list(query_pairs)
        candidates: dict[str, dict] = {}
        workers = max(1, min(self.config.workers, len(pairs)))

        with ThreadPoolExecutor(max_workers=workers) as pool:
            futures = {
                pool.submit(self._search_one_query, style_hint, query): (style_hint, query)
                for style_hint, query in pairs
            }
            done_count = 0
            for fut in as_completed(futures):
                done_count += 1
                _hint, query = futures[fut]
                try:
                    items = fut.result()
                except Exception as exc:
                    logger.warning("Discovery worker error for %r: %s", query, exc)
                    continue
                for item in items:
                    vid = item["id"]
                    if vid not in candidates:
                        candidates[vid] = item
                if on_progress:
                    on_progress(
                        f"Stage 1 [{done_count}/{len(pairs)}]: '{query}' -> {len(candidates)} unique 500k+ candidates"
                    )

        return candidates

    def _fetch_full_info(self, video_id: str, url: str) -> dict | None:
        if self.cache:
            cached = self.cache.get(video_id)
            if cached:
                return cached

        with yt_dlp.YoutubeDL(self._full_ydl_opts()) as ydl:
            try:
                info = ydl.extract_info(url, download=False)
            except Exception as exc:
                logger.warning("Metadata fetch failed for %s: %s", video_id, exc)
                return None

        if info and self.cache:
            self.cache.put(video_id, info)
        if self.config.request_delay_sec > 0:
            time.sleep(self.config.request_delay_sec)
        return info

    def analyze_url(self, url: str, discovery_query: str = "direct-url") -> VideoRecord | None:
        """Fetch full metadata and classify a single YouTube video URL."""
        with yt_dlp.YoutubeDL(self._full_ydl_opts()) as ydl:
            info = ydl.extract_info(url, download=False)
        if not info:
            return None
        if self.cache and info.get("id"):
            self.cache.put(str(info["id"]), info)
        record, _is_ai = _record_from_info(
            info,
            discovery_query=discovery_query,
            exclude_tutorials=self.config.exclude_tutorials,
        )
        return record

    def _order_balanced_candidates(self, candidates: dict[str, dict]) -> list[dict]:
        """Round-robin across style hints (highest views first within each) so all 10 art styles get coverage."""
        by_hint: dict[str, list[dict]] = {}
        for cand in candidates.values():
            by_hint.setdefault(cand.get("style_hint", "general"), []).append(cand)
        for group in by_hint.values():
            group.sort(key=lambda c: c.get("view_count") or 0, reverse=True)

        ordered: list[dict] = []
        buckets = list(by_hint.values())
        while buckets:
            next_buckets: list[list[dict]] = []
            for bucket in buckets:
                ordered.append(bucket.pop(0))
                if bucket:
                    next_buckets.append(bucket)
            buckets = next_buckets
        return ordered

    def scrape(
        self,
        on_progress: Callable[[str], None] | None = None,
    ) -> list[VideoRecord]:
        """Run concurrent two-stage scrape and return sorted 500k+ AI-generated VideoRecords."""
        query_pairs = build_discovery_queries(self.config)
        candidates = self.discover_candidates(query_pairs, on_progress=on_progress)
        ordered = self._order_balanced_candidates(candidates)

        if self.config.max_videos:
            # Enrich up to 2.5x max_videos candidates to account for post-enrichment AI verification
            ordered = ordered[: max(self.config.max_videos * 3, 60)]

        records: list[VideoRecord] = []
        workers = max(1, min(self.config.workers, len(ordered) or 1))

        def _enrich_one(cand: dict) -> VideoRecord | None:
            url = cand["url"]
            if not url.startswith("http"):
                url = f"https://www.youtube.com/watch?v={cand['id']}"
            info = self._fetch_full_info(cand["id"], url)
            if not info:
                return None
            views = int(info.get("view_count") or 0)
            if views < self.config.min_views:
                return None
            record, is_ai = _record_from_info(
                info,
                discovery_query=cand["discovery_query"],
                exclude_tutorials=self.config.exclude_tutorials,
            )
            if not record or not is_ai:
                return None
            if self.config.styles and record.art_style not in self.config.styles:
                return None
            return record

        with ThreadPoolExecutor(max_workers=workers) as pool:
            futures = {pool.submit(_enrich_one, cand): cand for cand in ordered}
            done_count = 0
            for fut in as_completed(futures):
                done_count += 1
                try:
                    rec = fut.result()
                except Exception as exc:
                    logger.warning("Enrichment worker error: %s", exc)
                    continue
                if rec:
                    records.append(rec)
                if on_progress and (done_count % 5 == 0 or done_count == len(ordered)):
                    on_progress(
                        f"Stage 2 [{done_count}/{len(ordered)}]: {len(records)} verified 500k+ AI videos"
                    )

        records.sort(key=lambda r: r.views, reverse=True)
        if self.config.max_videos:
            records = records[: self.config.max_videos]
        return records
