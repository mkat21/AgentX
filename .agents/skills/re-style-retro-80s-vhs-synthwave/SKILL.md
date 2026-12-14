---
name: re-style-retro-80s-vhs-synthwave
description: Reverse engineer viral (500k+ views) YouTube AI videos in the "Retro 80s / VHS / Synthwave" art style. Extracts evidence-backed visual signatures, camera/motion cadence, lighting/color recipes, storyline hooks, audio design, prompt skeletons, and generation toolchains.
metadata:
  version: "1.0"
  art_style: "retro-80s-vhs-synthwave"
  rpm_multiplier: "1.15"
  methodology: "REA-inspired evidence workflow (https://github.com/morluto/rea)"
---

# Reverse Engineering Skill: Retro 80s / VHS / Synthwave

> **1980s/90s VHS commercials, retro Panavision parodies, analog sitcoms, and neon synthwave edits.**

Use this skill whenever a target 500k+ YouTube AI video is classified under `retro-80s-vhs-synthwave`. Follow the evidence-first discipline from `../ai-video-reverse-engineer/SKILL.md` (modeled on `morluto/rea`): cite observable evidence IDs (`EV-META-*`, `EV-FRAME-*`, `EV-PACE-*`, `EV-AUDIO-*`) and explicitly record residual unknowns.

## 1. Visual Signature & Forensics Checklist (`EV-FRAME-*`)

Inspect extracted keyframes for these defining traits of **Retro 80s / VHS / Synthwave**:
- 4:3 aspect ratio (for VHS/TV) or 2.20:1 (for Super Panavision 70), scanlines, chroma bleed
- Period-accurate hair, wardrobe, CRT monitors, wood-panel interiors, practical puppet/matte effects
- Warm Technicolor saturation (50s/60s) OR neon magenta/cyan haze (80s)

## 2. Camera, Motion & Cut Cadence (`EV-PACE-*`)

Measure shot boundaries with `ffmpeg` scene detection and compare against style norms:
- Static tripod sitcom framing, cheesy zoom-ins, whip-pans, and cheesy freeze-frame intros
- Deliberate slight tracking wobble and VHS tape jitter
- Quick commercial montage cuts (1.5–2.5s) synced to upbeat synth beats

## 3. Lighting, Color Science & Post-FX (`EV-VIS-*`)

Extract dominant color histograms and inspect highlight roll-off / grain:
- Harsh studio tungsten lighting for 80s TV/commercials; Technicolor three-strip for 50s trailers
- Chromatic aberration (RGB channel split), bloom on highlights, lowered sharpness
- Timestamp OSD overlays ('PLAY ►', 'REC ●', '1987-08-14') when mimicking home video

## 4. Audio, Voiceover & Pacing Blueprint (`EV-AUDIO-*`)

- Transatlantic 1950s announcer or cheesy 1980s infomercial voiceover with band-pass EQ (300Hz–3kHz)
- Analog synthwave, slap-bass sitcom jingles, or vintage orchestral brass
- Tape hiss, vinyl crackle, and VCR mechanical click transitions

## 5. Viral Storyline Archetypes (`EV-STORY-*`)

High-performing 500k+ videos in this art style typically follow these narrative structures:
- Modern franchise reimagined as a 1950s Panavision or 1980s sitcom trailer
- Absurdist retro infomercial / cursed 80s instructional video
- Nostalgic era-encapsulation montage with ironic humor

## 6. Reproducible Generation Toolchain

- Keyframes: Midjourney v6 ('1950s Super Panavision 70' / '1984 VHS screenshot')
- Video: Runway Gen-3 / Kling / Hailuo / Sora
- Audio: ElevenLabs (vintage narrator) + EQ/tape-saturation filter + Suno retro track
- Post: NTSC-RS / After Effects VHS plugin for authentic analog signal degradation

## 7. Base Prompt Skeleton (Reverse-Engineered Template)

Adapt the bracketed slots using observed facts from your target's `EV-FRAME-*` and `EV-STORY-*` captures:

```text
[1950s Super Panavision 70 film still / 1986 VHS commercial frame], [reimagined modern pop-culture subject], period-accurate practical costumes and set design, [Technicolor / studio tungsten] lighting, authentic optical grain, slight lens softness, vintage color science
```

## 8. Artifact Audit & Quality Gates

Audit both the reference video (for model fingerprinting) and your reconstructed output against these common failure modes:
- Modern smartphones, LED fonts, or contemporary haircuts leaking into period scenes
- Fake digital VHS overlays that look too clean instead of true chroma subsampling
- Garbled vintage product text/logos on commercial packaging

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
| `EV-REF-01` | [CRAFT (1979): The First Night \| Episode 1](https://www.youtube.com/watch?v=zX-e9LRR_ko) | 2.67M | 214.6K | $10,752 | Dark Fantasy / Lore Compendium | Runway Gen-3/4 |
| `EV-REF-02` | [Betrayed, left with nothing. 5 years later — queen with 5 kids. Ex-husband and others kneel.#yw #ai](https://www.youtube.com/watch?v=QJIh2sYYaLA) | 1.41M | 11.5K | $7,369 | Visual Showcase / Short Film | Inferred |
| `EV-REF-03` | [Burger Blast Ad 1995 - AI Generated Commercial](https://www.youtube.com/watch?v=0bJ_kO12f-I) | 1.35M | 26.3K | $5,418 | Visual Showcase / Short Film | Runway Gen-3/4, Midjourney |
| `EV-REF-04` | [The Herculoids as a 1980s Dark Fantasy - Super Panavision 70](https://www.youtube.com/watch?v=nPvf6coSKLo) | 984.8K | 20.4K | $3,959 | Concept Trailer / Reimagining | Runway Gen-3/4, Midjourney |
| `EV-REF-05` | [SAILOR MOON Trailer \| Retro 1950's Super Panavision 70 AI Concept](https://www.youtube.com/watch?v=5Lt4Wkzn5Tc) | 815.5K | 26.4K | $3,278 | Concept Trailer / Reimagining | Midjourney, ElevenLabs, Suno / Udio |
| `EV-REF-06` | [Star Wars A New Hope - 1950's Super Panavision 70 Movie Trailer](https://www.youtube.com/watch?v=ldbz5eZr5RY) | 736.2K | 10.0K | $2,960 | Concept Trailer / Reimagining | Inferred |
| `EV-REF-07` | [Reimagining Sholay as an 80s Sitcom Show \| AI Parody](https://www.youtube.com/watch?v=QnP4IKSgecA) | 693.2K | 1.4K | $64 | Concept Trailer / Reimagining | Inferred |
| `EV-REF-08` | [Friends - 1950's Super Panavision 70](https://www.youtube.com/watch?v=NCAW7WGmV3E) | 684.2K | 9.5K | $2,751 | Concept Trailer / Reimagining | OpenAI Sora, Midjourney, ElevenLabs |
