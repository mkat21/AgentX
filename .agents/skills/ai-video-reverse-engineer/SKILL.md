---
name: ai-video-reverse-engineer
description: Master evidence-driven reverse-engineering workflow for viral (500k+ views) AI-generated YouTube videos. Decomposes visual art style, storyline beats, camera motion, lighting/LUTs, audio stems, and generation toolchains using an evidence ledger modeled on morluto/rea, then routes to the matching art-style skill.
metadata:
  version: "1.0"
  reference_methodology: "https://github.com/morluto/rea"
---

# AI Video Reverse Engineer (REA-Inspired Evidence Workflow)

Use this skill to reverse engineer any viral AI-generated YouTube video into a reproducible creative & technical production blueprint.

## Core Principles (Adapted from `morluto/rea`)

1. **Treat video & metadata as evidence, not truth claims.**
   Creator titles/descriptions may omit or exaggerate tools used. Ground every claim in an `evidence_id` (e.g., `EV-META-01`, `EV-FRAME-04`, `EV-AUDIO-02`, `EV-PACE-01`).
2. **Separate observed facts, inferred hypotheses, and residual unknowns.**
   - *Observed*: exact resolution, FPS, shot cut timestamps, color histogram, waveform peaks, caption text, visible generation artifacts.
   - *Inferred*: probable image/video model (e.g., Midjourney + Kling vs Veo 3), prompt structure, LUT/grain stack.
   - *Residual Unknowns*: exact private seed, proprietary LoRA weights, unpublished post-processing node graph—record these explicitly rather than fabricating certainty.
3. **Route by Art Style first.**
   Run `agentx-scrape analyze-url <youtube-url>` to classify the video's art style, storyline archetype, and baseline metrics, then load the matching art-style skill below.
4. **Use REA (`morluto/rea`) when inspecting AI studio apps/pipelines.**
   If you also need to reverse-engineer a web-based AI video studio, Electron editor, or packaged pipeline tool, follow [REA integration](references/rea-integration.md).

## Art-Style Skill Routing Table

| Art Style Slug | Display Name | Reverse-Engineering Skill |
| --- | --- | --- |
| `cinematic-photorealism` | Cinematic Photorealism | `../re-style-cinematic-photorealism/SKILL.md` |
| `3d-pixar-disney` | 3D Pixar / Disney Animation | `../re-style-3d-pixar-disney/SKILL.md` |
| `anime-ghibli` | Anime & Studio Ghibli | `../re-style-anime-ghibli/SKILL.md` |
| `dark-fantasy-gothic` | Dark Fantasy & Gothic Lore | `../re-style-dark-fantasy-gothic/SKILL.md` |
| `retro-80s-vhs-synthwave` | Retro 80s / VHS / Synthwave | `../re-style-retro-80s-vhs-synthwave/SKILL.md` |
| `claymation-stop-motion` | Claymation & Stop-Motion | `../re-style-claymation-stop-motion/SKILL.md` |
| `cyberpunk-sci-fi` | Cyberpunk & Sci-Fi Futurism | `../re-style-cyberpunk-sci-fi/SKILL.md` |
| `surreal-horror-liminal` | Surreal Horror & Liminal Spaces | `../re-style-surreal-horror-liminal/SKILL.md` |
| `historical-epic-documentary` | Historical Epic & Documentary POV | `../re-style-historical-epic-documentary/SKILL.md` |
| `2d-illustrated-storybook` | 2D Illustrated & Storybook Motion | `../re-style-2d-illustrated-storybook/SKILL.md` |

## 5-Phase Reverse-Engineering Pipeline

### Phase 1: Metadata & Storyline Capture (`EV-META-*`)
```bash
agentx-scrape analyze-url "<YOUTUBE_URL>" --json > evidence-meta.json
```
Record views, likes, like-to-view ratio, duration, Short vs Long-form format, detected AI tools, chapters, and storyline beats.

### Phase 2: Media & Temporal Forensics (`EV-PACE-*`, `EV-FRAME-*`)
Extract stream metadata, scene-cut timestamps, and representative keyframes:
```bash
yt-dlp -f "bestvideo[height<=1080]+bestaudio/best" -o "target.%(ext)s" "<YOUTUBE_URL>"
ffprobe -v quiet -print_format json -show_format -show_streams target.mp4 > evidence-ffprobe.json
ffmpeg -i target.mp4 -vf "select='gt(scene,0.32)',showinfo" -vsync vfr frames/key_%03d.png 2> evidence-scenes.log
```
Measure average shot length (ASL), aspect ratio, frame-rate cadence (e.g., 12fps anime/claymation vs 24fps cinema), and recurring visual motifs.

### Phase 3: Visual, Prompt & Artifact Decomposition (`EV-VIS-*`)
Inspect keyframes against the art-style skill's checklist:
- Composition, lens focal length, depth of field, and aspect ratio.
- Lighting direction, color palette (dominant hexes), and post-FX (halation, grain, scanlines, bloom).
- AI model fingerprints (temporal hand/text drift, motion scale, lip-sync cadence, character consistency strategy).

### Phase 4: Audio, Voice & Pacing Decomposition (`EV-AUDIO-*`)
```bash
ffmpeg -i target.mp4 -vn -acodec pcm_s16le audio.wav
```
Separate dialogue, music, and foley layers. Map audio hits (risers, impacts, silence drops) to visual cut timestamps.

### Phase 5: Reconstruction & Verification Loop
Reproduce a 10–15 second benchmark slice using the art-style skill's prompt skeleton and toolchain. Compare side-by-side against the target on:
- Shot cadence delta (target ASL vs reconstructed ASL)
- Palette & contrast parity
- Storyline hook clarity within the first 3 seconds
- Artifact audit (zero unintended defects from the style's audit list)

See [evidence workflows](references/evidence-workflows.md) for the Evidence Ledger schema and unknown-tracking rules.
