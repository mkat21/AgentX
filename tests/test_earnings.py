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


def test_dashboard_html_includes_channel_replication_playbook():
    from agentx_yt_scraper.channels import ChannelProfile, ChannelVideoItem

    ch = ChannelProfile(
        channel_id="@TestAIStudio",
        channel_name="TestAIStudio",
        channel_url="https://www.youtube.com/@TestAIStudio",
        subscribers=12_000,
        language="en",
        language_tier="tier1_en",
        recent_videos_analyzed=5,
        total_recent_views=5_000_000,
        avg_views_per_video=1_000_000,
        hits_500k_count=3,
        hit_rate_500k_pct=60.0,
        median_duration_minutes=24.0,
        est_recent_revenue_low_usd=12_000,
        est_recent_revenue_mid_usd=25_000,
        est_recent_revenue_high_usd=45_000,
        avg_revenue_per_video_usd=5_000,
        est_monthly_revenue_usd=10_000,
        dominant_art_style="dark-fantasy-gothic",
        dominant_art_style_label="Dark Fantasy & Gothic Lore",
        style_consistency_pct=100.0,
        content_type="Full-Length AI Movies & Compilations (30m+)",
        replication_formula="Release 20m serialized parts then stitch into a 60m full movie.",
        booming_status="booming",
        booming_score=20.0,
        latest_known_upload="20261114",
        detected_tools=["Seedance", "Midjourney"],
        re_skill_path=".agents/skills/re-style-dark-fantasy-gothic/SKILL.md",
        prompt_skeleton="1978 dark fantasy film still...",
        typical_toolchain=["Midjourney", "Kling"],
        top_videos=[
            ChannelVideoItem("v1", "https://youtube.com/watch?v=v1", "Epic Movie", 3_000_000, 1800, 15_000, "dark-fantasy-gothic")
        ],
    )
    html = render_dashboard_html(channels=[ch])
    assert "Booming AI YouTube Channels" in html
    assert "TestAIStudio" in html
    assert "How to Replicate" in html
    assert "Release 20m serialized parts" in html
