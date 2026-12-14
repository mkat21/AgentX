---
name: re-style-anime-ghibli
description: Reverse engineer viral (500k+ views) YouTube AI videos in the "Anime & Studio Ghibli" art style. Extracts evidence-backed visual signatures, camera/motion cadence, lighting/color recipes, storyline hooks, audio design, prompt skeletons, and generation toolchains.
metadata:
  version: "1.0"
  art_style: "anime-ghibli"
  rpm_multiplier: "0.95"
  methodology: "REA-inspired evidence workflow (https://github.com/morluto/rea)"
---

# Reverse Engineering Skill: Anime & Studio Ghibli

> **2D cel-shaded Japanese anime, painterly Ghibli worlds, shonen battles, and atmospheric anime shorts.**

Use this skill whenever a target 500k+ YouTube AI video is classified under `anime-ghibli`. Follow the evidence-first discipline from `../ai-video-reverse-engineer/SKILL.md` (modeled on `morluto/rea`): cite observable evidence IDs (`EV-META-*`, `EV-FRAME-*`, `EV-PACE-*`, `EV-AUDIO-*`) and explicitly record residual unknowns.

## 1. Visual Signature & Forensics Checklist (`EV-FRAME-*`)

Inspect extracted keyframes for these defining traits of **Anime & Studio Ghibli**:
- Crisp ink lineart with cel-shaded 2-tone/3-tone shadows OR hand-painted gouache backgrounds (Ghibli)
- Dramatic sky clouds, volumetric sunbeams, floating cherry blossoms/embers/dust motes
- Expressive anime eye highlights, speed lines, and impact frames in action beats

## 2. Camera, Motion & Cut Cadence (`EV-PACE-*`)

Measure shot boundaries with `ffmpeg` scene detection and compare against style norms:
- Limited-animation 12fps (animated on 2s) feel for authentic anime cadence
- Dynamic sakuga camera sweeps during combat; serene parallax pans for Ghibli landscapes
- Hold frames with fluttering hair/cloth/grass to convey mood without warping

## 3. Lighting, Color Science & Post-FX (`EV-VIS-*`)

Extract dominant color histograms and inspect highlight roll-off / grain:
- Makoto Shinkai twilight magentas/cyans OR Miyazaki lush emerald greens and warm creams
- Strong bloom/glow pass on magic, blades, and sunlit cloud rims
- Subtle paper/cel texture and chromatic aberration on high-impact frames

## 4. Audio, Voiceover & Pacing Blueprint (`EV-AUDIO-*`)

- J-Rock / orchestral anime OP music OR nostalgic Joe Hisaishi-inspired piano & flute
- Japanese voiceover (ElevenLabs / Fish Audio) with stylized English subtitles
- Sharp sword-clash, wind-whoosh, and cicada/train-crossing ambient SFX

## 5. Viral Storyline Archetypes (`EV-STORY-*`)

High-performing 500k+ videos in this art style typically follow these narrative structures:
- Nostalgic slice-of-life journey through magical countryside
- High-stakes shonen duel or anime opening (OP) montage
- Reimagining classic Western movies/games as 1990s anime

## 6. Reproducible Generation Toolchain

- Keyframes: Niji 6 (Midjourney) / Pony/Illustrious SDXL / Flux Anime LoRAs
- Video: Kling AI (anime mode), Vidu, Hailuo, Runway, AnimateDiff/ComfyUI
- Post: Frame-rate decimation to 12fps/15fps + After Effects glow/shake/impact frames

## 7. Base Prompt Skeleton (Reverse-Engineered Template)

Adapt the bracketed slots using observed facts from your target's `EV-FRAME-*` and `EV-STORY-*` captures:

```text
2D Japanese anime film still, [Studio Ghibli painterly / modern MAPPA sakuga] style, [character design + dynamic pose], [detailed hand-painted background], dramatic cel shading, volumetric sunlight, crisp linework, 1990s/modern anime aesthetic
```

## 8. Artifact Audit & Quality Gates

Audit both the reference video (for model fingerprinting) and your reconstructed output against these common failure modes:
- Lineart boiling/swimming across consecutive frames
- 2D anime suddenly morphing into 3D CGI texture mid-clip
- Inconsistent weapon geometry or asymmetric eyes during camera pans

## 9. Step-by-Step Reverse-Engineering Runbook

1. **Collect target metadata:**
   ```bash
   agentx-scrape analyze-url "<YOUTUBE_URL>" --json > ev-meta.json
   ```
2. **Extract keyframes & cut cadence:**
   ```bash
   yt-dlp -f "bestvideo[height<=1080]+bestaudio/best" -o "target.%(ext)s" "<YOUTUBE_URL>"
   ffmpeg -i target.mp4 -vf "select='gt(scene,0.32)',showinfo" -vsync vfr frames/key_%03d.png 2> ev-scenes.log
   ```
3. **Map storyline beats:** Pair each scene cluster with its spoken/captioned line to produce a beat-by-beat storyboard (`EV-STORY-01..N`).
4. **Infer & lock style parameters:** Match keyframes against Sections 1–3, fill the Section 7 prompt skeleton, and document any unobservable parameters (exact seeds/LoRAs) as `UNK-*` entries.
5. **Reconstruct & verify:** Generate a 3-shot test sequence, apply the Section 3 & 4 post-FX/audio stack, and verify against Section 8 quality gates.
6. **Deep pipeline inspection (optional):** If reverse-engineering a web or desktop AI studio used to create this style, invoke `morluto/rea` (`npx -y rea-agents@latest`) per `../ai-video-reverse-engineer/references/rea-integration.md`.

## 10. Verified 500K+ Reference Benchmarks (`EV-REF-*`)

| Evidence ID | Title | Views | Likes | Est. Earnings (Mid) | Storyline Archetype | Detected Tools |
| --- | --- | ---: | ---: | ---: | --- | --- |
| `EV-REF-01` | [DEADLINK \| AI Anime Trailer](https://www.youtube.com/watch?v=4udj0bH9Ouo) | 1.23M | 5.1K | $4,075 | Concept Trailer / Reimagining | Wan / Vidu |
| `EV-REF-02` | [THE SIGNAL \| Sci-Fi Anime Short Film](https://www.youtube.com/watch?v=H-1x66MkQuU) | 954.9K | 10.3K | $3,170 | Sci-Fi / Dystopian World-Building | Inferred |
| `EV-REF-03` | [Create This New Ai Niche & Go Viral In 48hrs \| 100% FREE Tools](https://www.youtube.com/watch?v=9Ln-WuSBluw) | 877.2K | 21.4K | $2,912 | Visual Showcase / Short Film | Inferred |
| `EV-REF-04` | [The Next Shift \| AI Short Film \| #SpecialForAAIFF](https://www.youtube.com/watch?v=Gy93gzllD4I) | 509.6K | 3.3K | $1,692 | Visual Showcase / Short Film | Inferred |
