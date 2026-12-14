---
name: re-style-historical-epic-documentary
description: Reverse engineer viral (500k+ views) YouTube AI videos in the "Historical Epic & Documentary POV" art style. Extracts evidence-backed visual signatures, camera/motion cadence, lighting/color recipes, storyline hooks, audio design, prompt skeletons, and generation toolchains.
metadata:
  version: "1.0"
  art_style: "historical-epic-documentary"
  rpm_multiplier: "1.35"
  methodology: "REA-inspired evidence workflow (https://github.com/morluto/rea)"
---

# Reverse Engineering Skill: Historical Epic & Documentary POV

> **Hyper-real ancient history reconstructions, 'A Day in the Life' POVs, mythology, and educational epics.**

Use this skill whenever a target 500k+ YouTube AI video is classified under `historical-epic-documentary`. Follow the evidence-first discipline from `../ai-video-reverse-engineer/SKILL.md` (modeled on `morluto/rea`): cite observable evidence IDs (`EV-META-*`, `EV-FRAME-*`, `EV-PACE-*`, `EV-AUDIO-*`) and explicitly record residual unknowns.

## 1. Visual Signature & Forensics Checklist (`EV-FRAME-*`)

Inspect extracted keyframes for these defining traits of **Historical Epic & Documentary POV**:
- Grounded naturalistic textures: dusty stone, sweat, woven linen, weathered bronze, mud streets
- Bustling crowds and architecturally researched landmarks (Colosseum, Giza, Tenochtitlan)
- Documentary handheld realism OR sweeping National Geographic / Ridley Scott epic framing

## 2. Camera, Motion & Cut Cadence (`EV-PACE-*`)

Measure shot boundaries with `ffmpeg` scene detection and compare against style norms:
- First-person GoPro/POV waking up and walking through an ancient city (viral 2025–2026 format!)
- Sweeping aerial reveals of reconstructed wonders + intimate close-ups of craftsmen/soldiers
- Measured 3–5s documentary shot pacing allowing viewers to absorb historical detail

## 3. Lighting, Color Science & Post-FX (`EV-VIS-*`)

Extract dominant color histograms and inspect highlight roll-off / grain:
- Naturalistic Mediterranean sunlight, dusty golden-hour haze, oil-lamp interiors
- Earthy ochre, terracotta, sand, bronze, and deep indigo skies
- Subtle documentary color grade without overly artificial neon/HDR bloom

## 4. Audio, Voiceover & Pacing Blueprint (`EV-AUDIO-*`)

- Authoritative British/cinematic documentary narrator (ElevenLabs)
- Rich historical soundscape: bustling market chatter, chariot wheels, blacksmith hammers, sea waves
- Evocative regional instrumentation (duduk, oud, war drums, strings)

## 5. Viral Storyline Archetypes (`EV-STORY-*`)

High-performing 500k+ videos in this art style typically follow these narrative structures:
- Immersive 2nd-person POV ('POV: You wake up as a Roman citizen in 79 AD')
- Rise-and-fall documentary of an empire, battle, or mythological figure
- Visually narrated biblical or ancient mythological epic

## 6. Reproducible Generation Toolchain

- Research & Script: Historical accuracy pass + beat-by-beat visual shot list
- Keyframes: Midjourney v6.1 / Flux.1 Pro (period-accurate costume & architecture prompts)
- Video: Kling / Veo / Sora / Runway (first-person POV motion prompts)
- Voice & Sound: ElevenLabs documentary voice + layered ambient crowd/nature stems

## 7. Base Prompt Skeleton (Reverse-Engineered Template)

Adapt the bracketed slots using observed facts from your target's `EV-FRAME-*` and `EV-STORY-*` captures:

```text
First-person POV documentary film still, [walking through bustling Ancient Rome market in 110 AD], historically accurate wool tunics and sandstone stalls, dusty golden Mediterranean sunlight, naturalistic skin and fabric textures, 35mm documentary realism, candid unposed crowd
```

## 8. Artifact Audit & Quality Gates

Audit both the reference video (for model fingerprinting) and your reconstructed output against these common failure modes:
- Anachronisms (modern glasses, wristwatches, paved asphalt, electric streetlights)
- Hollywood fantasy armor instead of historically plausible garments
- Repetitive clone faces in bustling market crowds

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
| `EV-REF-01` | [Ancient History One Shot Marathon Through Ai ! पुरा प्राचीन भारत का इतिहास एक ही बार में #aihistory](https://www.youtube.com/watch?v=IXWGmb5E9Js) | 2.11M | 48.5K | $12,972 | Historical / Mythological Epic | Inferred |
| `EV-REF-02` | [[ AI MOVIE ] The Alpha King Rejected the Wrong Bride… Now He Can't Let Her Go [PART 1]](https://www.youtube.com/watch?v=ffiUowqCdkg) | 1.35M | 5.6K | $8,314 | Visual Showcase / Short Film | ElevenLabs |
| `EV-REF-03` | [The Golden Pharaoh \| A Majestic Journey Through Ancient Egypt Reimagined](https://www.youtube.com/watch?v=XQQs3WnqxUY) | 1.33M | 9.3K | $6,292 | Historical / Mythological Epic | Inferred |
