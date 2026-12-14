"""Transparent YouTube AdSense RPM-based earnings estimator with language tier & ROI/min."""

from __future__ import annotations

import re

from .models import EarningsEstimate
from .taxonomy import ART_STYLES

# Baseline USD RPM (Revenue Per Mille = per 1,000 views) benchmarks
SHORTS_RPM_LOW = 0.04
SHORTS_RPM_MID = 0.08
SHORTS_RPM_HIGH = 0.15

LONGFORM_RPM_LOW = 1.80
LONGFORM_RPM_MID = 3.50
LONGFORM_RPM_HIGH = 6.50

MIDROLL_THRESHOLD_SECONDS = 480
MIDROLL_MULTIPLIER = 1.30

# Language-tier RPM multipliers reflecting global YouTube ad-market differences
LANGUAGE_TIER_MULTIPLIERS: dict[str, float] = {
    "tier1_en": 1.00,
    "tier2_global": 0.65,
    "tier3_regional": 0.35,
}

TIER1_LANG_CODES = {"en", "en-us", "en-gb", "en-ca", "en-au", "de", "fr", "ja", "ko", "nl", "sv", "no"}
TIER2_LANG_CODES = {"es", "pt", "it", "pl", "tr", "ru", "zh", "zh-hans", "zh-hant"}


def detect_language(title: str, description: str = "", raw_language: str | None = None) -> tuple[str, str]:
    """Detect primary language code and monetization tier from metadata and Unicode scripts."""
    sample = f"{title} {description[:220]}"

    # Script-based detection catches regional-audience videos even when yt-dlp language is missing
    if re.search(r"[\u0900-\u097F]", sample):
        return "hi", "tier3_regional"
    if re.search(r"[\u0400-\u04FF]", sample):
        return "ru", "tier2_global"
    if re.search(r"[\u0600-\u06FF]", sample):
        return "ar", "tier3_regional"
    if re.search(r"[\u3040-\u30FF]", sample):
        return "ja", "tier1_en"
    if re.search(r"[\uAC00-\uD7AF]", sample):
        return "ko", "tier1_en"
    if re.search(r"[\u4E00-\u9FFF]", sample):
        return "zh", "tier2_global"
    # Vietnamese diacritics
    if re.search(r"[ăâđêôơưĂÂĐÊÔƠƯệộựạặ]", sample):
        return "vi", "tier3_regional"

    if raw_language:
        code = raw_language.strip().lower()
        base = code.split("-")[0]
        if code in TIER1_LANG_CODES or base in TIER1_LANG_CODES:
            return base, "tier1_en"
        if code in TIER2_LANG_CODES or base in TIER2_LANG_CODES:
            return base, "tier2_global"
        return base, "tier3_regional"

    return "en", "tier1_en"


def estimate_earnings(
    views: int,
    duration_seconds: int,
    is_short: bool,
    art_style: str = "cinematic-photorealism",
    language_tier: str = "tier1_en",
) -> EarningsEstimate:
    """Estimate YouTube AdSense revenue range and ROI ($/generated minute)."""
    style_spec = ART_STYLES.get(art_style)
    niche_mult = style_spec.rpm_multiplier if style_spec else 1.0
    lang_mult = LANGUAGE_TIER_MULTIPLIERS.get(language_tier, 1.0)

    if is_short or (0 < duration_seconds <= 60):
        format_type = "short"
        total_mult = niche_mult * lang_mult
        rpm_low = round(SHORTS_RPM_LOW * total_mult, 3)
        rpm_mid = round(SHORTS_RPM_MID * total_mult, 3)
        rpm_high = round(SHORTS_RPM_HIGH * total_mult, 3)
        methodology = (
            f"YouTube Shorts AdSense RPM model (base $0.04/$0.08/$0.15 * "
            f"{niche_mult:.2f}x {art_style} * {lang_mult:.2f}x {language_tier}); excludes sponsorships."
        )
    else:
        format_type = "long_form"
        midroll_mult = MIDROLL_MULTIPLIER if duration_seconds >= MIDROLL_THRESHOLD_SECONDS else 1.0
        total_mult = niche_mult * midroll_mult * lang_mult
        rpm_low = round(LONGFORM_RPM_LOW * total_mult, 2)
        rpm_mid = round(LONGFORM_RPM_MID * total_mult, 2)
        rpm_high = round(LONGFORM_RPM_HIGH * total_mult, 2)
        midroll_note = " * 1.30x mid-roll (8m+)" if midroll_mult > 1.0 else ""
        methodology = (
            f"YouTube Long-form AdSense RPM model (base $1.80/$3.50/$6.50 * "
            f"{niche_mult:.2f}x {art_style}{midroll_note} * {lang_mult:.2f}x {language_tier}); excludes sponsorships."
        )

    thousands = max(0, views) / 1000.0
    est_low = round(thousands * rpm_low, 2)
    est_mid = round(thousands * rpm_mid, 2)
    est_high = round(thousands * rpm_high, 2)

    usd_per_minute: float | None = None
    if duration_seconds > 0:
        usd_per_minute = round(est_mid / (duration_seconds / 60.0), 2)

    return EarningsEstimate(
        format_type=format_type,
        rpm_low_usd=rpm_low,
        rpm_mid_usd=rpm_mid,
        rpm_high_usd=rpm_high,
        estimated_low_usd=est_low,
        estimated_mid_usd=est_mid,
        estimated_high_usd=est_high,
        usd_per_minute=usd_per_minute,
        methodology=methodology,
    )
