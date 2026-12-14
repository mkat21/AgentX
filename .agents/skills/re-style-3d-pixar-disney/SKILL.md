---
name: re-style-3d-pixar-disney
description: Reverse engineer viral (500k+ views) YouTube AI videos in the "3D Pixar / Disney Animation" art style. Extracts evidence-backed visual signatures, camera/motion cadence, lighting/color recipes, storyline hooks, audio design, prompt skeletons, and generation toolchains.
metadata:
  version: "1.0"
  art_style: "3d-pixar-disney"
  rpm_multiplier: "0.85"
  methodology: "REA-inspired evidence workflow (https://github.com/morluto/rea)"
---

# Reverse Engineering Skill: 3D Pixar / Disney Animation

> **Stylized 3D CGI animated stories, expressive animal/character shorts, and wholesome emotional tales.**

Use this skill whenever a target 500k+ YouTube AI video is classified under `3d-pixar-disney`. Follow the evidence-first discipline from `../ai-video-reverse-engineer/SKILL.md` (modeled on `morluto/rea`): cite observable evidence IDs (`EV-META-*`, `EV-FRAME-*`, `EV-PACE-*`, `EV-AUDIO-*`) and explicitly record residual unknowns.

## 1. Visual Signature & Forensics Checklist (`EV-FRAME-*`)

Inspect extracted keyframes for these defining traits of **3D Pixar / Disney Animation**:
- Exaggerated expressive eyes (large iris, dual specular catchlights), soft subsurface scattering on skin/fur
- Rounded silhouettes, clean PBR materials, groomed strand-level fur/feathers
- Vibrant, high-saturation storybook color palettes with warm key lighting

## 2. Camera, Motion & Cut Cadence (`EV-PACE-*`)

Measure shot boundaries with `ffmpeg` scene detection and compare against style norms:
- Eye-level character tracking shots, gentle push-ins on emotional facial reactions
- Fast 1.5–3s cut cadence for Shorts; expressive squash-and-stretch micro-movements
- Clear figure-ground separation so characters pop on mobile vertical screens

## 3. Lighting, Color Science & Post-FX (`EV-VIS-*`)

Extract dominant color histograms and inspect highlight roll-off / grain:
- Warm golden key light paired with soft sky-blue fill and crisp rim light
- High contrast between sad/rainy blue Act 2 and warm glowing Act 3 resolution
- Clean, noise-free renders with gentle bloom on magic or sunlight

## 4. Audio, Voiceover & Pacing Blueprint (`EV-AUDIO-*`)

- Emotional piano/strings swells (or viral meow/sad-violin meme tracks for cat Shorts)
- Crisp cartoon foley (tiny footsteps, purrs, door creaks, sighs)
- Zero-dialogue visual storytelling (globally accessible across languages!)

## 5. Viral Storyline Archetypes (`EV-STORY-*`)

High-performing 500k+ videos in this art style typically follow these narrative structures:
- Underdog/abandoned animal overcomes hardship and finds love or success
- Silent emotional sacrifice -> twist reveal -> heartwarming reunion
- Comedic slice-of-life mishap with instant visual payoff in <45 seconds

## 6. Reproducible Generation Toolchain

- Character Sheets & Keyframes: Midjourney (--cref / --sref) or Flux LoRA for character consistency
- Animation: Kling AI / Hailuo MiniMax / Runway Gen-3 / Luma Dream Machine
- Audio: ElevenLabs SFX + Suno / Udio emotional instrumental score
- Editing: CapCut / Premiere Pro with speed ramps and subtle zoom keyframes

## 7. Base Prompt Skeleton (Reverse-Engineered Template)

Adapt the bracketed slots using observed facts from your target's `EV-FRAME-*` and `EV-STORY-*` captures:

```text
3D Pixar Disney style CGI render, [cute expressive character with consistent outfit/markings], [clear emotional pose and action], [cozy or dramatic miniature environment], soft subsurface scattering, studio rim lighting, Octane/RenderMan quality, 8k, --ar 9:16
```

## 8. Artifact Audit & Quality Gates

Audit both the reference video (for model fingerprinting) and your reconstructed output against these common failure modes:
- Character markings/clothing drifting between shots (broken character consistency)
- Extra paws/tails or morphing props during walk cycles
- Uncanny mouth movement when dialogue is attempted instead of silent acting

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
| `EV-REF-01` | [I Built a Supercar from a GIANT TREE! 😱🚗🪵 \| Wooden Lamborghini 3D Cat Story (A1-A2 Level)](https://www.youtube.com/watch?v=_-E4rkBvL1M) | 1.26M | 1.6K | $4,882 | Emotional Character / Animal Arc | Inferred |
| `EV-REF-02` | [I Built a Supercar from MUD! 😱🚗🟤 \| Heartwarming 3D Cat Story (A1-A2 Level)](https://www.youtube.com/watch?v=3hfxfW_gC1U) | 973.9K | 2.1K | $3,769 | Emotional Character / Animal Arc | Inferred |
