"""Storyline & narrative arc extractor for YouTube AI videos."""

from __future__ import annotations

import re

from .models import StorylineAnalysis

# Narrative archetypes common in viral 500k+ AI YouTube videos
ARCHETYPE_PATTERNS: list[tuple[str, tuple[str, ...]]] = [
    ("POV / First-Person Immersion", ("pov", "you wake up", "day in the life", "living as", "imagine being")),
    ("Horror / Found Footage / Phobia", ("horror", "scary", "backrooms", "liminal", "thalassophobia", "megalophobia", "found footage", "3am", "haunted", "creepy", "nightmare")),
    ("Historical / Mythological Epic", ("ancient rome", "ancient egypt", "pharaoh", "viking", "biblical", "bible", "empire", "spartan", "greek mythology", "gladiator", "pompeii", "medieval history")),
    ("Dark Fantasy / Lore Compendium", ("dark fantasy", "eldritch", "cursed knight", "dungeon", "necromancer", "elden ring", "berserk", "forbidden realm", "gothic")),
    ("Sci-Fi / Dystopian World-Building", ("2050", "2077", "2100", "2125", "3000", "future city", "robot", "mars", "spaceship", "cyberpunk", "dystopia", "alien", "ai takeover", "sci-fi", "scifi")),
    ("Emotional Character / Animal Arc", ("cat story", "kitten", "puppy", "dog story", "heartwarming", "rescue", "sad story", "abandoned", "saves his", "saves her", "cute cat")),
    ("Visual Parable / Philosophical Fable", ("parable", "zen", "stoic", "fairy tale", "fable", "three little pigs", "bedtime story", "folk tale", "folklore", "life lesson")),
    ("Concept Trailer / Reimagining", ("super panavision", "concept trailer", "official trailer", "movie trailer", "anime trailer", "reimagined as", "as a 1950s", "as an 80s", "as a 1980s")),
]

THEME_KEYWORDS: dict[str, tuple[str, ...]] = {
    "survival": ("survive", "survival", "apocalypse", "escape", "last", "alone"),
    "empathy-emotion": ("sad", "heartwarming", "cry", "love", "friendship", "rescue", "mother", "baby", "cat"),
    "nostalgia": ("1950s", "1970s", "1980s", "80s", "90s", "retro", "vhs", "nostalgia", "childhood"),
    "mystery-dread": ("scary", "horror", "creepy", "unexplained", "liminal", "backrooms", "dark", "cursed"),
    "epic-scale": ("empire", "war", "battle", "colossal", "ancient", "gods", "dragon", "titan", "megalophobia"),
    "futurism-ai": ("future", "robot", "cyberpunk", "space", "mars", "singularity", "neon", "sci-fi"),
    "humor-satire": ("funny", "parody", "commercial", "sitcom", "comedy", "absurd", "meme"),
    "history-culture": ("rome", "egypt", "medieval", "viking", "samurai", "history", "bible", "ancient"),
}

# Lines in YouTube descriptions that are boilerplate rather than storyline content
BOILERPLATE_PREFIXES: tuple[str, ...] = (
    "subscribe", "follow me", "follow us", "http://", "https://", "www.",
    "business inquiries", "for business", "music by", "music:", "tools used",
    "created using", "made with", "disclaimer", "copyright", "affiliate",
    "patreon", "discord", "instagram", "tiktok", "twitter", "x.com",
    "join my", "check out", "support the channel", "credits:", "#",
)


def _has_term(term: str, text: str) -> bool:
    return bool(re.search(rf"(?<![a-z0-9]){re.escape(term)}(?![a-z0-9])", text))


def _clean_description_sentences(description: str) -> list[str]:
    """Extract clean narrative sentences from a YouTube description, stripping links/hashtags/boilerplate."""
    if not description:
        return []

    kept_lines: list[str] = []
    for raw_line in description.splitlines():
        line = raw_line.strip()
        if not line or len(line) < 20:
            continue
        low = line.lower()
        if any(low.startswith(prefix) for prefix in BOILERPLATE_PREFIXES):
            continue
        # Remove inline URLs and trailing hashtag blocks
        cleaned = re.sub(r"https?://\S+", "", line)
        cleaned = re.sub(r"(?:#\w+\s*)+$", "", cleaned).strip()
        cleaned = re.sub(r"\s+", " ", cleaned)
        # Skip timestamp-only lines like "0:00 Intro"
        if re.match(r"^\d{1,2}:\d{2}\b", cleaned):
            continue
        if len(cleaned) >= 24:
            kept_lines.append(cleaned)

    return kept_lines[:5]


def _classify_pacing(duration_seconds: int, is_short: bool) -> str:
    if is_short or duration_seconds <= 60:
        return "short-form-hook (<60s)"
    if duration_seconds <= 240:
        return "micro-short-film (1-4m)"
    if duration_seconds <= 600:
        return "narrative-short (4-10m)"
    return "long-form-feature (10m+)"


def extract_storyline(
    title: str,
    description: str = "",
    chapters: list[dict] | None = None,
    tags: list[str] | None = None,
    duration_seconds: int = 0,
    is_short: bool = False,
) -> StorylineAnalysis:
    """Build a structured storyline & narrative analysis from video metadata."""
    tags = tags or []
    chapters = chapters or []
    title_low = title.lower()
    desc_low = description.lower()
    tags_low = " ".join(tags).lower()
    combined = f"{title_low} {desc_low} {tags_low}"

    # 1. Score narrative archetypes with weighted word-boundary matching (title > tags > description)
    best_archetype = "Visual Showcase / Short Film"
    best_score = 0.0
    for name, patterns in ARCHETYPE_PATTERNS:
        score = 0.0
        for p in patterns:
            if _has_term(p, title_low):
                score += 3.0
            elif _has_term(p, tags_low):
                score += 1.5
            elif _has_term(p, desc_low):
                score += 1.0
        if score > best_score:
            best_score = score
            best_archetype = name
    archetype = best_archetype

    # 2. Extract themes
    themes = [
        theme for theme, kws in THEME_KEYWORDS.items()
        if any(_has_term(kw, combined) for kw in kws)
    ][:4]
    if not themes:
        themes = ["visual-storytelling"]

    # 3. Extract chapter titles if present
    chapter_titles = [
        str(ch.get("title", "")).strip()
        for ch in chapters
        if ch.get("title")
    ][:12]

    # 4. Build hook and storyline summary
    evidence_sources = ["title"]
    clean_title = re.sub(r"\s*[\(\[].*?[\)\]]\s*", " ", title).strip()
    hook = clean_title or title.strip()

    narrative_lines = _clean_description_sentences(description)
    if narrative_lines:
        evidence_sources.append("description")
    if chapter_titles:
        evidence_sources.append("chapters")

    if narrative_lines:
        summary_body = " ".join(narrative_lines[:2])
        if len(summary_body) > 320:
            summary_body = summary_body[:317].rsplit(" ", 1)[0] + "..."
    elif chapter_titles:
        summary_body = f"Structured in {len(chapter_titles)} beats: " + " -> ".join(chapter_titles[:5])
    else:
        summary_body = (
            f"{archetype} centered on '{hook}' "
            f"(themes: {', '.join(themes)})."
        )

    is_series = bool(
        re.search(r"\b(?:episode|ep\.?|chapter|part|season)\s*(?:\d+|one|two|three|iv|v)\b", title_low)
    )

    return StorylineAnalysis(
        hook=hook,
        summary=summary_body,
        narrative_archetype=archetype,
        themes=themes,
        chapters=chapter_titles,
        pacing_format=_classify_pacing(duration_seconds, is_short),
        is_series=is_series,
        evidence_sources=evidence_sources,
    )
