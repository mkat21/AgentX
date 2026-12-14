"""AI-generated video detector and multi-signal art style classifier."""

from __future__ import annotations

import re
from dataclasses import dataclass

from .taxonomy import AI_TOOL_PATTERNS, ART_STYLES

# Strong signals that a video IS an AI-generated creation
AI_POSITIVE_PHRASES: tuple[str, ...] = (
    "ai generated", "ai-generated", "made with ai", "created with ai",
    "ai short film", "ai film", "ai movie", "ai trailer", "ai animation",
    "ai animated", "ai video", "ai story", "ai art", "#aivideo", "#aifilm",
    "#aiart", "#aianimation", "#aishortfilm", "#aistory", "generative ai",
    "text to video", "image to video", "super panavision 70",
    "synthetic media", "altered or synthetic content",
)

# Negative signals indicating a tutorial, news review, tool demo, or reaction rather than an AI video itself
NON_AI_CREATION_PATTERNS: tuple[str, ...] = (
    "how to make", "how to use", "how to create", "how i make", "how i made",
    "tutorial", "step by step", "beginner to pro", "full course", "free course",
    "ai tools", "best ai", "top 10 ai", "review and test", "vs ", "comparison",
    "prompt guide", "make money with ai", "faceless youtube", "i tried making",
    "make a full", "video generator", "are getting crazy", "is wild", "is insane",
    "new ai video tool", "new ai tool", "create cinematic ai", "create ai",
    "explained", "first look", "hands on", "tested", "masterclass", "workflow",
    "prompting guide", "free ai video", "for free", "youtube automation",
    "breaking:", "announced", "released", "breakdown",
)


def is_likely_non_creation_title(title: str) -> bool:
    """Fast Stage 1 title check to skip tutorials, reviews, and tool demos before Stage 2 fetch."""
    norm = _normalize(title)
    return any(_word_match(p, norm) for p in NON_AI_CREATION_PATTERNS)


@dataclass(slots=True)
class ClassificationResult:
    """Result of AI verification and art style categorization."""

    is_ai_video: bool
    ai_confidence: float
    ai_signals: list[str]
    detected_tools: list[str]
    art_style: str
    art_style_label: str
    art_style_confidence: float
    secondary_art_styles: list[str]


def _normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()


def _word_match(phrase: str, haystack: str) -> bool:
    if phrase.startswith("#"):
        return phrase in haystack
    return bool(re.search(rf"(?<![a-z0-9]){re.escape(phrase)}(?![a-z0-9])", haystack))


def detect_ai_tools(text: str) -> list[str]:
    """Identify specific AI video, image, or audio generation tools mentioned."""
    norm = _normalize(text)
    found: list[str] = []
    for tool_name, patterns in AI_TOOL_PATTERNS.items():
        if any(_word_match(p, norm) for p in patterns):
            found.append(tool_name)
    return found


def classify_video(
    title: str,
    description: str = "",
    tags: list[str] | None = None,
    channel: str = "",
    discovery_query: str = "",
    exclude_tutorials: bool = True,
) -> ClassificationResult:
    """Classify whether a video is AI-generated and assign its primary & secondary art styles."""
    tags = tags or []
    title_norm = _normalize(title)
    desc_norm = _normalize(description)
    tags_norm = _normalize(" ".join(tags))
    channel_norm = _normalize(channel)
    combined = f"{title_norm} {tags_norm} {desc_norm} {channel_norm}"

    # 1. Detect AI generation signals
    ai_signals: list[str] = []
    ai_score = 0.0

    for phrase in AI_POSITIVE_PHRASES:
        if _word_match(phrase, title_norm):
            ai_signals.append(f"title:{phrase}")
            ai_score += 0.40
        elif _word_match(phrase, tags_norm):
            ai_signals.append(f"tag:{phrase}")
            ai_score += 0.25
        elif _word_match(phrase, desc_norm):
            ai_signals.append(f"desc:{phrase}")
            ai_score += 0.20

    detected_tools = detect_ai_tools(combined)
    if detected_tools:
        ai_signals.extend(f"tool:{t}" for t in detected_tools)
        ai_score += min(0.50, 0.25 * len(detected_tools))

    if "ai" in re.findall(r"[a-z0-9]+", channel_norm):
        ai_signals.append("channel:ai")
        ai_score += 0.20

    # Strictly exclude tutorials/reviews/tool-demos if exclude_tutorials is enabled
    is_tutorial = is_likely_non_creation_title(title)
    if is_tutorial and exclude_tutorials:
        ai_score = 0.0
        ai_signals.append("excluded:tutorial_or_review")

    ai_confidence = max(0.0, min(1.0, ai_score))
    is_ai_video = ai_confidence >= 0.30 and not (is_tutorial and exclude_tutorials)

    # 2. Score each art style with weighted field matching
    style_scores: dict[str, float] = {}
    query_norm = _normalize(discovery_query)

    for slug, spec in ART_STYLES.items():
        score = 0.0
        for kw in spec.strong_keywords:
            if _word_match(kw, title_norm):
                score += 4.5
            if _word_match(kw, tags_norm):
                score += 2.5
            if _word_match(kw, desc_norm):
                score += 2.0
            if _word_match(kw, query_norm):
                score += 1.0

        for kw in spec.keywords:
            if _word_match(kw, title_norm):
                score += 2.2
            if _word_match(kw, tags_norm):
                score += 1.2
            if _word_match(kw, desc_norm):
                score += 0.7

        style_scores[slug] = score

    ranked = sorted(style_scores.items(), key=lambda kv: kv[1], reverse=True)
    top_slug, top_score = ranked[0]

    # Default fallback to cinematic-photorealism if no specific art-style keywords hit
    if top_score <= 0.0:
        top_slug = "cinematic-photorealism"
        confidence = 0.35
        secondary: list[str] = []
    else:
        total_top3 = sum(s for _, s in ranked[:3]) or 1.0
        confidence = min(0.98, max(0.40, (top_score / total_top3) * 0.85 + min(0.25, top_score * 0.03)))
        secondary = [
            slug for slug, sc in ranked[1:3]
            if sc >= max(2.0, top_score * 0.45)
        ]

    return ClassificationResult(
        is_ai_video=is_ai_video,
        ai_confidence=round(ai_confidence, 3),
        ai_signals=list(dict.fromkeys(ai_signals))[:12],
        detected_tools=detected_tools,
        art_style=top_slug,
        art_style_label=ART_STYLES[top_slug].label,
        art_style_confidence=round(confidence, 3),
        secondary_art_styles=secondary,
    )
