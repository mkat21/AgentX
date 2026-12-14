"""Tests for YouTube RPM estimated earnings model."""

from agentx_yt_scraper.earnings import estimate_earnings


def test_shorts_earnings_significantly_lower_than_longform():
    short_est = estimate_earnings(views=1_000_000, duration_seconds=45, is_short=True, art_style="3d-pixar-disney")
    long_est = estimate_earnings(views=1_000_000, duration_seconds=240, is_short=False, art_style="3d-pixar-disney")
    assert short_est.format_type == "short"
    assert long_est.format_type == "long_form"
    assert short_est.estimated_mid_usd < long_est.estimated_mid_usd
    assert short_est.estimated_low_usd < short_est.estimated_mid_usd < short_est.estimated_high_usd


def test_midroll_uplift_applies_at_8_minutes():
    under_8m = estimate_earnings(views=500_000, duration_seconds=300, is_short=False, art_style="historical-epic-documentary")
    over_8m = estimate_earnings(views=500_000, duration_seconds=600, is_short=False, art_style="historical-epic-documentary")
    assert over_8m.estimated_mid_usd > under_8m.estimated_mid_usd
    assert "mid-roll" in over_8m.methodology
