"""Tests for YouTube RPM estimated earnings model, language tiers, ROI/min, and dashboard rendering."""

from agentx_yt_scraper.dashboard import render_dashboard_html
from agentx_yt_scraper.earnings import detect_language, estimate_earnings
from agentx_yt_scraper.models import VideoRecord
from agentx_yt_scraper.storyline import extract_storyline


def test_shorts_earnings_significantly_lower_than_longform():
    short_est = estimate_earnings(views=1_000_000, duration_seconds=45, is_short=True, art_style="3d-pixar-disney")
    long_est = estimate_earnings(views=1_000_000, duration_seconds=240, is_short=False, art_style="3d-pixar-disney")
    assert short_est.format_type == "short"
    assert long_est.format_type == "long_form"
    assert short_est.estimated_mid_usd < long_est.estimated_mid_usd
    assert short_est.estimated_low_usd < short_est.estimated_mid_usd < short_est.estimated_high_usd


def test_midroll_uplift_and_roi_per_minute():
    under_8m = estimate_earnings(views=500_000, duration_seconds=300, is_short=False, art_style="historical-epic-documentary")
    over_8m = estimate_earnings(views=500_000, duration_seconds=600, is_short=False, art_style="historical-epic-documentary")
    assert over_8m.estimated_mid_usd > under_8m.estimated_mid_usd
    assert "mid-roll" in over_8m.methodology
    assert under_8m.usd_per_minute is not None
    assert under_8m.usd_per_minute > over_8m.usd_per_minute  # Shorter video has higher $/min ROI for same views


def test_language_detection_and_tier_rpm():
    assert detect_language("Ancient History Marathon", "पुरा प्राचीन भारत का इतिहास") == ("hi", "tier3_regional")
    assert detect_language("The Next Shift", "Нейросети и ИИ") == ("ru", "tier2_global")
    assert detect_language("Tsunami Cruise Ship", "Một du thuyền hạng sang") == ("vi", "tier3_regional")
    assert detect_language("THE LOST KIND", "Epic Dark Fantasy Film") == ("en", "tier1_en")

    en_est = estimate_earnings(1_000_000, 300, False, "cyberpunk-sci-fi", language_tier="tier1_en")
    hi_est = estimate_earnings(1_000_000, 300, False, "cyberpunk-sci-fi", language_tier="tier3_regional")
    assert hi_est.estimated_mid_usd < en_est.estimated_mid_usd


def test_dashboard_html_includes_storyline_summary_and_metrics():
    rec = VideoRecord(
        video_id="vid123",
        url="https://www.youtube.com/watch?v=vid123",
        title="Test Cyberpunk Short",
        channel="TestAI",
        channel_id="UC1",
        upload_date="20261101",
        duration_seconds=180,
        is_short=False,
        views=1_000_000,
        likes=25_000,
        like_ratio_pct=2.5,
        art_style="cyberpunk-sci-fi",
        art_style_label="Cyberpunk & Sci-Fi Futurism",
        art_style_confidence=0.9,
        storyline=extract_storyline("Test Cyberpunk Short", "A lone android escapes Neo-Tokyo.", duration_seconds=180),
        earnings=estimate_earnings(1_000_000, 180, False, "cyberpunk-sci-fi"),
        channel_subscribers=10_000,
        outlier_score=100.0,
        comments=1_200,
        comment_ratio_pct=0.12,
        views_per_day=23_000.0,
        language="en",
        language_tier="tier1_en",
    )
    html = render_dashboard_html([rec])
    assert "Storyline Summary" in html
    assert "Outlier" in html
    assert "$/Min" in html
    assert "A lone android escapes Neo-Tokyo." in html
