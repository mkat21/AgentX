# AgentX — YouTube AI Video Scraper (500K+ Views) & Reverse-Engineering Skills

A concurrent Python web scraping utility and REA-inspired reverse-engineering skill suite that:
1. **Scrapes YouTube AI-generated videos** using a concurrent two-stage `yt-dlp` pipeline with SQLite caching (no YouTube Data API quota limits required).
2. **Strictly filters for viral videos with `500,000+` views** (configurable via `--min-views`), excluding tutorials, tool demos, and reviews.
3. **Categorizes each video** by **Art Style** (10 curated AI video art styles), **Video Storyline** (hook, narrative archetype, summary, themes, chapters, pacing), **Likes**, **Views**, **Detected AI Tools**, and **Estimated AdSense Earnings** (transparent Shorts vs. Long-form RPM model).
4. **Generates REA-inspired Reverse-Engineering Skills** (`.agents/skills/`) for **every art style**, modeled on [morluto/rea](https://github.com/morluto/rea) and automatically enriched with verified 500K+ YouTube benchmark references.

## Repository Structure

```text
AgentX/
├── .github/workflows/ci.yml        # GitHub Actions pytest CI
├── .agents/skills/                 # REA-inspired reverse-engineering skills
│   ├── ai-video-reverse-engineer/  # Master orchestrator + evidence & REA references
│   ├── re-style-cinematic-photorealism/
│   ├── re-style-3d-pixar-disney/
│   ├── re-style-anime-ghibli/
│   ├── re-style-dark-fantasy-gothic/
│   ├── re-style-retro-80s-vhs-synthwave/
│   ├── re-style-claymation-stop-motion/
│   ├── re-style-cyberpunk-sci-fi/
│   ├── re-style-surreal-horror-liminal/
│   ├── re-style-historical-epic-documentary/
│   └── re-style-2d-illustrated-storybook/
├── src/agentx_yt_scraper/          # Scraper, classifier, storyline, earnings & skill generator
│   ├── cache.py                    # Thread-safe SQLite metadata cache (24h TTL)
│   ├── classifier.py               # AI verification, tutorial filter & art-style scorer
│   ├── cli.py                      # Rich CLI (`agentx-scrape`)
│   ├── earnings.py                 # Transparent Shorts vs. Long-form RPM estimator
│   ├── exporters.py                # JSON, CSV & Markdown report exporters
│   ├── models.py                   # Normalized dataclasses
│   ├── scraper.py                  # Concurrent two-stage `yt-dlp` engine
│   ├── skill_generator.py          # Generates/updates `.agents/skills/` with live benchmarks
│   ├── storyline.py                # Narrative archetype, hook & summary extractor
│   └── taxonomy.py                 # 10 art styles, search queries & RE blueprints
├── output/                         # Latest verified 500K+ scrape dataset (10/10 art styles)
│   ├── report.md                   # Categorized Markdown report & storyline breakdowns
│   ├── videos.json                 # Complete structured dataset
│   └── videos.csv                  # Flat spreadsheet-ready export
├── tests/                          # Pytest unit test suite
├── pyproject.toml
└── requirements.txt
```

## Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

### 1. Scrape 500K+ AI-Generated YouTube Videos & Update Skills

```bash
agentx-scrape scrape \
  --min-views 500000 \
  --per-query 20 \
  --workers 6 \
  --output-dir output \
  --update-skills
```

Outputs generated in `output/`:
- [`output/report.md`](output/report.md) — Categorized Markdown report grouped by Art Style with top storyline breakdowns.
- [`output/videos.json`](output/videos.json) — Complete structured dataset with metadata, art style scores, storyline breakdown, and RPM earnings estimates.
- [`output/videos.csv`](output/videos.csv) — Flat spreadsheet-ready table for Excel / Google Sheets / Pandas.

### 2. Target Specific Art Styles or Custom Queries

```bash
agentx-scrape scrape \
  --styles cinematic-photorealism,3d-pixar-disney,historical-epic-documentary \
  --query "Veo 3 viral short film" \
  --per-query 30 \
  --workers 6 \
  --update-skills
```

### 3. Analyze a Single YouTube Video URL

```bash
agentx-scrape analyze-url "https://www.youtube.com/watch?v=f8FHas1dmt8"
agentx-scrape analyze-url "https://www.youtube.com/watch?v=f8FHas1dmt8" --json
```

### 4. Regenerate Reverse-Engineering Skills from Saved JSON

```bash
agentx-scrape generate-skills --from-json output/videos.json --skills-dir .agents/skills
```

## Supported Art Styles & Reverse-Engineering Skills

All skills live in `.agents/skills/` and follow `morluto/rea`'s evidence-driven architecture (`EV-META-*`, `EV-FRAME-*`, `EV-PACE-*`, `EV-AUDIO-*`, `EV-STORY-*`, plus explicit `UNK-*` residual unknown tracking):

- **Master Orchestrator:** [`.agents/skills/ai-video-reverse-engineer/SKILL.md`](.agents/skills/ai-video-reverse-engineer/SKILL.md)
  - [`references/evidence-workflows.md`](.agents/skills/ai-video-reverse-engineer/references/evidence-workflows.md) — Evidence ledger schema & parity verification loop
  - [`references/rea-integration.md`](.agents/skills/ai-video-reverse-engineer/references/rea-integration.md) — Using `morluto/rea` (`npx -y rea-agents@latest`) when inspecting web/desktop AI video studios
- **Per-Art-Style Skills:**
  1. `cinematic-photorealism` → [`.agents/skills/re-style-cinematic-photorealism/SKILL.md`](.agents/skills/re-style-cinematic-photorealism/SKILL.md)
  2. `3d-pixar-disney` → [`.agents/skills/re-style-3d-pixar-disney/SKILL.md`](.agents/skills/re-style-3d-pixar-disney/SKILL.md)
  3. `anime-ghibli` → [`.agents/skills/re-style-anime-ghibli/SKILL.md`](.agents/skills/re-style-anime-ghibli/SKILL.md)
  4. `dark-fantasy-gothic` → [`.agents/skills/re-style-dark-fantasy-gothic/SKILL.md`](.agents/skills/re-style-dark-fantasy-gothic/SKILL.md)
  5. `retro-80s-vhs-synthwave` → [`.agents/skills/re-style-retro-80s-vhs-synthwave/SKILL.md`](.agents/skills/re-style-retro-80s-vhs-synthwave/SKILL.md)
  6. `claymation-stop-motion` → [`.agents/skills/re-style-claymation-stop-motion/SKILL.md`](.agents/skills/re-style-claymation-stop-motion/SKILL.md)
  7. `cyberpunk-sci-fi` → [`.agents/skills/re-style-cyberpunk-sci-fi/SKILL.md`](.agents/skills/re-style-cyberpunk-sci-fi/SKILL.md)
  8. `surreal-horror-liminal` → [`.agents/skills/re-style-surreal-horror-liminal/SKILL.md`](.agents/skills/re-style-surreal-horror-liminal/SKILL.md)
  9. `historical-epic-documentary` → [`.agents/skills/re-style-historical-epic-documentary/SKILL.md`](.agents/skills/re-style-historical-epic-documentary/SKILL.md)
  10. `2d-illustrated-storybook` → [`.agents/skills/re-style-2d-illustrated-storybook/SKILL.md`](.agents/skills/re-style-2d-illustrated-storybook/SKILL.md)

## Estimated Earnings Methodology

YouTube does not expose private creator revenue publicly, so `agentx-scrape` computes a transparent **low / mid / high USD AdSense range**:
- **YouTube Shorts** (`<= 60s` or `/shorts/`): baseline `$0.04 / $0.08 / $0.15` RPM × art-style niche multiplier.
- **Long-form Videos** (`> 60s`): baseline `$1.80 / $3.50 / $6.50` RPM × art-style niche multiplier × `1.30x` mid-roll uplift for videos `>= 8 minutes`.
- Estimates reflect AdSense only and exclude sponsorships, affiliate links, and merch.

## Running Tests

```bash
pytest -v
```
