"""Tests for AI video detection and art style categorization."""

from agentx_yt_scraper.classifier import classify_video, is_likely_non_creation_title


def test_classifies_pixar_cat_story_as_3d_pixar():
    res = classify_video(
        title="Cute AI Cat Story - Heartwarming 3D Pixar Style Short Film",
        description="Created with Midjourney and Kling AI. A kitten saves his family.",
        tags=["ai cat", "pixar style", "3d animation"],
    )
    assert res.is_ai_video is True
    assert res.art_style == "3d-pixar-disney"
    assert "Midjourney" in res.detected_tools
    assert "Kling AI" in res.detected_tools


def test_classifies_historical_pov():
    res = classify_video(
        title="POV: You Wake Up in Ancient Rome (AI Historical Documentary)",
        description="Made with Google Veo 3 and ElevenLabs. Experience a day in the life of a Roman citizen.",
        tags=["ancient rome", "ai history", "pov"],
    )
    assert res.is_ai_video is True
    assert res.art_style == "historical-epic-documentary"
    assert "Google Veo" in res.detected_tools


def test_excludes_tutorials_and_tool_demos_by_default():
    for title in (
        "How to Make AI Short Films Better than 99% of People (Tutorial)",
        "Google’s new AI video tool Veo 3 is WILD!",
        "Create Cinematic AI Videos with Runway Gen-3",
        "FREE Veo 3 AI Video Generator : How to Use It",
    ):
        assert is_likely_non_creation_title(title) is True
        res = classify_video(
            title=title,
            description="Made with Runway Gen-3 and Veo 3.",
            exclude_tutorials=True,
        )
        assert res.is_ai_video is False
        assert res.ai_confidence == 0.0


def test_classifies_anime_and_scifi_without_cinematic_override():
    anime_res = classify_video(
        title="THE SIGNAL | Sci-Fi Anime Short Film",
        description="Animated AI anime short film made with Kling AI and Midjourney.",
        tags=["ai anime", "anime", "short film"],
    )
    assert anime_res.is_ai_video is True
    assert anime_res.art_style == "anime-ghibli"

    scifi_res = classify_video(
        title="Future City 2125: 100 Years From Now | Sci-fi AI Short Film (4K)",
        description="A futuristic cyberpunk city in 2125 with floating vehicles and neon lights.",
        tags=["sci-fi", "futuristic", "ai short film"],
    )
    assert scifi_res.is_ai_video is True
    assert scifi_res.art_style == "cyberpunk-sci-fi"


def test_classifies_dark_fantasy():
    res = classify_video(
        title="1970s Dark Fantasy AI Movie - The Cursed Knight of Eldritch Hollow",
        description="AI generated dark fantasy lore created with Midjourney and Kling.",
        tags=["dark fantasy", "1970s dark fantasy", "ai film"],
    )
    assert res.is_ai_video is True
    assert res.art_style == "dark-fantasy-gothic"
