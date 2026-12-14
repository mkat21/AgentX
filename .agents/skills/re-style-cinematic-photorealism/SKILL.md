---
name: re-style-cinematic-photorealism
description: Reverse engineer viral (500k+ views) YouTube AI videos in the "Cinematic Photorealism" art style. Extracts evidence-backed visual signatures, camera/motion cadence, lighting/color recipes, storyline hooks, audio design, prompt skeletons, and generation toolchains.
metadata:
  version: "1.0"
  art_style: "cinematic-photorealism"
  rpm_multiplier: "1.15"
  methodology: "REA-inspired evidence workflow (https://github.com/morluto/rea)"
---

# Reverse Engineering Skill: Cinematic Photorealism

> **Live-action photorealistic AI films, concept movie trailers, and high-budget VFX shorts.**

Use this skill whenever a target 500k+ YouTube AI video is classified under `cinematic-photorealism`. Follow the evidence-first discipline from `../ai-video-reverse-engineer/SKILL.md` (modeled on `morluto/rea`): cite observable evidence IDs (`EV-META-*`, `EV-FRAME-*`, `EV-PACE-*`, `EV-AUDIO-*`) and explicitly record residual unknowns.

## 1. Visual Signature & Forensics Checklist (`EV-FRAME-*`)

Inspect extracted keyframes for these defining traits of **Cinematic Photorealism**:
- Shallow depth-of-field (f/1.4–f/2.8 bokeh), subtle anamorphic lens flares, 2.39:1 cinemascope letterboxing
- Natural skin micro-texture, specular eye catchlights, filmic halation on highlights
- Consistent 24fps motion blur cadence with controlled camera shake

## 2. Camera, Motion & Cut Cadence (`EV-PACE-*`)

Measure shot boundaries with `ffmpeg` scene detection and compare against style norms:
- Slow dolly-in, orbital hero shots, crane establishing shots, low-angle power framing
- Shot duration 2.5–4.5s per cut to hide temporal drift on faces and hands
- Match cuts on motion vectors (turning head, vehicle pass, door opening)

## 3. Lighting, Color Science & Post-FX (`EV-VIS-*`)

Extract dominant color histograms and inspect highlight roll-off / grain:
- Teal-and-orange or desaturated bleach-bypass film LUTs
- Motivated practical lighting (rim light, volumetric fog shafts, golden-hour backlight)
- Lifted blacks with fine 35mm film grain overlay applied in post

## 4. Audio, Voiceover & Pacing Blueprint (`EV-AUDIO-*`)

- Hans Zimmer-style sub-bass braams, risers, and whooshes timed to scene transitions
- Foley layering (footsteps, cloth rustle, wind ambience) to mask silent AI generations
- Deep dramatic voiceover or sparse dialogue with lip-sync pass

## 5. Viral Storyline Archetypes (`EV-STORY-*`)

High-performing 500k+ videos in this art style typically follow these narrative structures:
- High-concept 'What If' trailer montage escalating in 3 acts
- Lone protagonist surviving an apocalyptic or sci-fi revelation
- Twist-ending 2–4 minute micro-thriller

## 6. Reproducible Generation Toolchain

- Keyframes: Midjourney v6.1 / Flux.1 Pro / Imagen 3
- Image-to-Video: Kling 1.6/2.0, Runway Gen-3/4, Google Veo 2/3, OpenAI Sora, Seedance
- Face/Lip-Sync: LivePortrait, HeyGen, Sync Labs, Kling Lip-Sync
- Post/Upscale: Topaz Video AI (4K + 24fps), DaVinci Resolve (LUT + halation + grain)

## 7. Base Prompt Skeleton (Reverse-Engineered Template)

Adapt the bracketed slots using observed facts from your target's `EV-FRAME-*` and `EV-STORY-*` captures:

```text
[Shot Type + Lens e.g. 35mm anamorphic medium close-up], [Subject + wardrobe + expression], [Environment + atmospheric weather], [Lighting e.g. dramatic volumetric rim light], [Camera movement e.g. slow dolly-in], photorealistic cinema still, 24fps film grain, --ar 21:9
```

## 8. Artifact Audit & Quality Gates

Audit both the reference video (for model fingerprinting) and your reconstructed output against these common failure modes:
- Finger/hand topology drift across frames
- Background crowd faces warping during camera pans
- Inconsistent costume/prop continuity between cuts
- Unnatural eye-blink cadence or micro-jitter in lip-sync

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
| `EV-REF-01` | [LEVIATHAN \| AI Short Film \| Higgsfield Talent Contest](https://www.youtube.com/watch?v=kJi_Z4IeE_A) | 4.09M | 21.6K | $16,445 | Visual Showcase / Short Film | Inferred |
| `EV-REF-02` | [Tsunami hits The Lucky Cruise Ship but failed to sink \| Short Film (Ai Cinematic)](https://www.youtube.com/watch?v=6mAUWZDCt-s) | 3.59M | 25.4K | $6,568 | Visual Showcase / Short Film | Inferred |
| `EV-REF-03` | [The Sacred Healer - Awakening the Royal Bloodline - ENGLISH SUB FULL MOVIES #shorts #drama #movies](https://www.youtube.com/watch?v=9AME0-JP47U) | 2.27M | 13.3K | $11,885 | Historical / Mythological Epic | Inferred |
| `EV-REF-04` | [[ AI MOVIE ] The Alpha King Rejected the Wrong Bride… Now He Can't Let Her Go [PART 1]](https://www.youtube.com/watch?v=ffiUowqCdkg) | 1.35M | 5.6K | $7,082 | Visual Showcase / Short Film | ElevenLabs |
| `EV-REF-05` | [Copernicus (2024) (Trailer) \| 4K AI Short Film](https://www.youtube.com/watch?v=VZuMcqI9xoo) | 909.0K | 10.7K | $3,654 | Concept Trailer / Reimagining | ElevenLabs |
| `EV-REF-06` | [The Legend of Zelda: AI Movie Trailer! \| Made by VideoMax AI & Midjourney](https://www.youtube.com/watch?v=0tXVP93KjGM) | 649.1K | 6.9K | $2,609 | Concept Trailer / Reimagining | Midjourney |
