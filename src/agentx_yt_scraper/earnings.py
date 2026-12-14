"""Transparent YouTube AdSense RPM-based earnings estimator."""

from __future__ import annotations

from .models import EarningsEstimate
from .taxonomy import ART_STYLES

# Baseline USD RPM (Revenue Per Mille = per 1,000 views) benchmarks
# YouTube Shorts typically monetize at $0.03–$0.15 RPM globally.
SHORTS_RPM_LOW = 0.04
SHORTS_RPM_MID = 0.08
SHORTS_RPM_HIGH = 0.15

# Long-form entertainment/film/documentary videos typically earn $1.80–$6.50 RPM
# before niche multiplier and 8+ minute mid-roll uplift.
LONGFORM_RPM_LOW = 1.80
LONGFORM_RPM_MID = 3.50
LONGFORM_RPM_HIGH = 6.50

# Videos >= 8 minutes (480s) qualify for mid-roll ads, lifting effective RPM ~1.30x
MIDROLL_THRESHOLD_SECONDS = 480
MIDROLL_MULTIPLIER = 1.30


def estimate_earnings(
    views: int,
    duration_seconds: int,
    is_short: bool,
    art_style: str = "cinematic-photorealism",
) -> EarningsEstimate:
    """Estimate YouTube AdSense revenue range from views, format, duration, and art style niche."""
    style_spec = ART_STYLES.get(art_style)
    niche_mult = style_spec.rpm_multiplier if style_spec else 1.0

    if is_short or (0 < duration_seconds <= 60):
        format_type = "short"
        rpm_low = round(SHORTS_RPM_LOW * niche_mult, 3)
        rpm_mid = round(SHORTS_RPM_MID * niche_mult, 3)
        rpm_high = round(SHORTS_RPM_HIGH * niche_mult, 3)
        methodology = (
            f"YouTube Shorts AdSense RPM model (base $0.04/$0.08/$0.15 * "
            f"{niche_mult:.2f}x {art_style} niche factor); excludes sponsorships/brand deals."
        )
    else:
        format_type = "long_form"
        midroll_mult = MIDROLL_MULTIPLIER if duration_seconds >= MIDROLL_THRESHOLD_SECONDS else 1.0
        total_mult = niche_mult * midroll_mult
        rpm_low = round(LONGFORM_RPM_LOW * total_mult, 2)
        rpm_mid = round(LONGFORM_RPM_MID * total_mult, 2)
        rpm_high = round(LONGFORM_RPM_HIGH * total_mult, 2)
        midroll_note = " * 1.30x mid-roll (8m+)" if midroll_mult > 1.0 else ""
        methodology = (
            f"YouTube Long-form AdSense RPM model (base $1.80/$3.50/$6.50 * "
            f"{niche_mult:.2f}x {art_style} niche factor{midroll_note}); excludes sponsorships."
        )

    thousands = max(0, views) / 1000.0
    return EarningsEstimate(
        format_type=format_type,
        rpm_low_usd=rpm_low,
        rpm_mid_usd=rpm_mid,
        rpm_high_usd=rpm_high,
        estimated_low_usd=round(thousands * rpm_low, 2),
        estimated_mid_usd=round(thousands * rpm_mid, 2),
        estimated_high_usd=round(thousands * rpm_high, 2),
        methodology=methodology,
    )
