"""Tests for storyline extractor and REA-inspired skill generator."""

from pathlib import Path

from agentx_yt_scraper.earnings import estimate_earnings
from agentx_yt_scraper.models import VideoRecord
from agentx_yt_scraper.skill_generator import generate_all_skills
from agentx_yt_scraper.storyline import extract_storyline
from agentx_yt_scraper.taxonomy import ART_STYLES


def test_extracts_storyline_stripping_boilerplate():
    desc = (
        "Subscribe to my channel for more!\n"
        "https://example.com/sponsor\n"
        "In the year 2099, a lone android discovers an abandoned greenhouse beneath Neo-Tokyo.\n"
        "As corporate drones close in, it must choose between obedience and protecting the last living tree.\n"
        "#cyberpunk #aifilm"
    )
    story = extract_storyline(
        title="THE LAST TREE - Cyberpunk AI Short Film",
        description=desc,
        duration_seconds=195,
        is_short=False,
    )
    assert story.narrative_archetype == "Sci-Fi / Dystopian World-Building"
    assert "lone android" in story.summary
    assert "Subscribe" not in story.summary
    assert story.pacing_format == "micro-short-film (1-4m)"


def test_generates_master_and_all_style_skills(tmp_path: Path):
    sample = VideoRecord(
        video_id="abc12345678",
        url="https://www.youtube.com/watch?v=abc12345678",
        title="Epic Cyberpunk AI Short Film",
        channel="NeoCinema AI",
        channel_id="UC123",
        upload_date="20260501",
        duration_seconds=210,
        is_short=False,
        views=1_250_000,
        likes=54_000,
        like_ratio_pct=4.32,
        art_style="cyberpunk-sci-fi",
        art_style_label="Cyberpunk & Sci-Fi Futurism",
        art_style_confidence=0.91,
        ai_confidence=0.85,
        detected_ai_tools=["Kling AI", "Midjourney"],
        storyline=extract_storyline("Epic Cyberpunk AI Short Film", duration_seconds=210),
        earnings=estimate_earnings(1_250_000, 210, False, "cyberpunk-sci-fi"),
    )

    created = generate_all_skills(tmp_path, records=[sample])
    assert (tmp_path / "ai-video-reverse-engineer" / "SKILL.md").exists()
    assert (tmp_path / "ai-video-reverse-engineer" / "references" / "evidence-workflows.md").exists()
    assert (tmp_path / "ai-video-reverse-engineer" / "references" / "rea-integration.md").exists()

    for slug in ART_STYLES:
        skill_file = tmp_path / f"re-style-{slug}" / "SKILL.md"
        assert skill_file.exists(), f"Missing skill for {slug}"

    cyber_text = (tmp_path / "re-style-cyberpunk-sci-fi" / "SKILL.md").read_text(encoding="utf-8")
    assert "Epic Cyberpunk AI Short Film" in cyber_text
    assert "EV-REF-01" in cyber_text
    assert len(created) == 3 + len(ART_STYLES)
