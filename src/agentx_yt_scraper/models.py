"""Data models for scraped YouTube AI videos, storylines, and earnings."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass(slots=True)
class EarningsEstimate:
    """Transparent YouTube AdSense RPM-based earnings estimate."""

    format_type: str  # "short" or "long_form"
    rpm_low_usd: float
    rpm_mid_usd: float
    rpm_high_usd: float
    estimated_low_usd: float
    estimated_mid_usd: float
    estimated_high_usd: float
    usd_per_minute: float | None = None
    methodology: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(slots=True)
class StorylineAnalysis:
    """Structured narrative & storyline breakdown extracted from a video."""

    hook: str
    summary: str
    narrative_archetype: str
    themes: list[str] = field(default_factory=list)
    chapters: list[str] = field(default_factory=list)
    pacing_format: str = "standard"
    is_series: bool = False
    evidence_sources: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(slots=True)
class VideoRecord:
    """Normalized record for a qualifying (500k+ views) AI-generated YouTube video."""

    video_id: str
    url: str
    title: str
    channel: str
    channel_id: str | None
    upload_date: str | None
    duration_seconds: int
    is_short: bool
    views: int
    likes: int | None
    like_ratio_pct: float | None
    art_style: str
    art_style_label: str
    art_style_confidence: float
    secondary_art_styles: list[str] = field(default_factory=list)
    ai_confidence: float = 0.0
    ai_signals: list[str] = field(default_factory=list)
    detected_ai_tools: list[str] = field(default_factory=list)
    storyline: StorylineAnalysis | None = None
    earnings: EarningsEstimate | None = None
    tags: list[str] = field(default_factory=list)
    description_snippet: str = ""
    discovery_query: str = ""
    scraped_at: str = ""
    # High-leverage analytical parameters
    channel_subscribers: int | None = None
    outlier_score: float | None = None  # views / channel_subscribers
    comments: int | None = None
    comment_ratio_pct: float | None = None  # (comments / views) * 100
    views_per_day: float | None = None
    language: str = "en"
    language_tier: str = "tier1_en"

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def to_flat_row(self) -> dict[str, Any]:
        """Flatten nested fields for CSV export."""
        return {
            "video_id": self.video_id,
            "url": self.url,
            "title": self.title,
            "channel": self.channel,
            "channel_subscribers": self.channel_subscribers if self.channel_subscribers is not None else "",
            "outlier_score": self.outlier_score if self.outlier_score is not None else "",
            "upload_date": self.upload_date or "",
            "format": "Short" if self.is_short else "Long-form",
            "duration_seconds": self.duration_seconds,
            "language": self.language,
            "language_tier": self.language_tier,
            "views": self.views,
            "views_per_day": self.views_per_day if self.views_per_day is not None else "",
            "likes": self.likes if self.likes is not None else "",
            "like_ratio_pct": self.like_ratio_pct if self.like_ratio_pct is not None else "",
            "comments": self.comments if self.comments is not None else "",
            "comment_ratio_pct": self.comment_ratio_pct if self.comment_ratio_pct is not None else "",
            "art_style": self.art_style,
            "art_style_label": self.art_style_label,
            "art_style_confidence": round(self.art_style_confidence, 2),
            "ai_confidence": round(self.ai_confidence, 2),
            "detected_ai_tools": ", ".join(self.detected_ai_tools),
            "storyline_archetype": self.storyline.narrative_archetype if self.storyline else "",
            "storyline_is_series": self.storyline.is_series if self.storyline else False,
            "storyline_hook": self.storyline.hook if self.storyline else "",
            "storyline_summary": self.storyline.summary if self.storyline else "",
            "storyline_themes": ", ".join(self.storyline.themes) if self.storyline else "",
            "estimated_earning_low_usd": self.earnings.estimated_low_usd if self.earnings else "",
            "estimated_earning_mid_usd": self.earnings.estimated_mid_usd if self.earnings else "",
            "estimated_earning_high_usd": self.earnings.estimated_high_usd if self.earnings else "",
            "usd_per_minute": self.earnings.usd_per_minute if (self.earnings and self.earnings.usd_per_minute is not None) else "",
            "rpm_mid_usd": self.earnings.rpm_mid_usd if self.earnings else "",
            "discovery_query": self.discovery_query,
        }
