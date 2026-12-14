---
name: re-style-cyberpunk-sci-fi
description: Reverse engineer viral (500k+ views) YouTube AI videos in the "Cyberpunk & Sci-Fi Futurism" art style. Extracts evidence-backed visual signatures, camera/motion cadence, lighting/color recipes, storyline hooks, audio design, prompt skeletons, and generation toolchains.
metadata:
  version: "1.0"
  art_style: "cyberpunk-sci-fi"
  rpm_multiplier: "1.25"
  methodology: "REA-inspired evidence workflow (https://github.com/morluto/rea)"
---

# Reverse Engineering Skill: Cyberpunk & Sci-Fi Futurism

> **Neon megacities, space operas, robotic futures, AI dystopias, and futuristic world-building shorts.**

Use this skill whenever a target 500k+ YouTube AI video is classified under `cyberpunk-sci-fi`. Follow the evidence-first discipline from `../ai-video-reverse-engineer/SKILL.md` (modeled on `morluto/rea`): cite observable evidence IDs (`EV-META-*`, `EV-FRAME-*`, `EV-PACE-*`, `EV-AUDIO-*`) and explicitly record residual unknowns.

## 1. Visual Signature & Forensics Checklist (`EV-FRAME-*`)

Inspect extracted keyframes for these defining traits of **Cyberpunk & Sci-Fi Futurism**:
- Rain-slicked asphalt neon reflections, holographic signage, massive brutalist megastructures
- Intricate mechanical greebles on androids, exosuits, and spacecraft hulls
- Atmospheric haze, volumetric searchlights, floating vehicles/drones

## 2. Camera, Motion & Cut Cadence (`EV-PACE-*`)

Measure shot boundaries with `ffmpeg` scene detection and compare against style norms:
- Sweeping aerial drone establishes through vertical city canyons
- Slow-motion tracking shots through neon rain; HUD/UI screen inserts
- Scale-emphasizing wide shots contrasting a tiny human against colossal architecture

## 3. Lighting, Color Science & Post-FX (`EV-VIS-*`)

Extract dominant color histograms and inspect highlight roll-off / grain:
- High-contrast cyan/electric-blue vs hot-magenta/amber neon split toning
- Wet specular reflections, bioluminescent accents, stark clinical white for lab scenes
- Anamorphic horizontal blue lens flares

## 4. Audio, Voiceover & Pacing Blueprint (`EV-AUDIO-*`)

- Vangelis/Blade Runner analog brass pads, pulsing cyberpunk basslines, glitch percussions
- Futuristic UI beeps, servo whirs, rain hiss, distant siren/hovercraft hum
- Philosophical narration about humanity, consciousness, or the singularity

## 5. Viral Storyline Archetypes (`EV-STORY-*`)

High-performing 500k+ videos in this art style typically follow these narrative structures:
- Speculative future timeline ('Humanity in 2050, 2100, 3000')
- Android discovering emotion or rebelling against a megacorporation
- Deep-space exploration / first-contact cosmic revelation

## 6. Reproducible Generation Toolchain

- Keyframes: Midjourney v6.1 / Flux.1 Dev+Pro (architectural & sci-fi precision)
- Video: Sora / Veo / Kling / Runway Gen-3 Alpha Turbo
- Audio: Suno/Udio cyberpunk score + ElevenLabs + sci-fi SFX pack
- Post: DaVinci Resolve halation + optical flare + subtle glitch transitions

## 7. Base Prompt Skeleton (Reverse-Engineered Template)

Adapt the bracketed slots using observed facts from your target's `EV-FRAME-*` and `EV-STORY-*` captures:

```text
Cinematic cyberpunk sci-fi film still, [android/explorer in futuristic techwear], [colossal rain-soaked neon megacity or orbital station], volumetric holographic fog, cyan and amber neon reflections, anamorphic lens flare, Blade Runner 2049 cinematography
```

## 8. Artifact Audit & Quality Gates

Audit both the reference video (for model fingerprinting) and your reconstructed output against these common failure modes:
- Nonsensical garbled text on neon signs and HUD displays
- Inconsistent vehicle trajectories or gravity-defying background traffic
- Mechanical limbs fusing together during walk cycles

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
| `EV-REF-01` | [End of Humanity \| Short AI Film](https://www.youtube.com/watch?v=VBlxAP8hGZ8) | 4.52M | 32.5K | $25,709 | Sci-Fi / Dystopian World-Building | Inferred |
| `EV-REF-02` | [THE LAST DELIVERY \| Post-Apocalyptic Sci-Fi Short Film](https://www.youtube.com/watch?v=DnJaEHzMy_4) | 3.40M | 23.2K | $19,329 | Sci-Fi / Dystopian World-Building | Inferred |
| `EV-REF-03` | [THE FUTURE OF HUMANITY: A.I Predicts 400 Years In 3 Minutes (4K)](https://www.youtube.com/watch?v=-UBaW1OIgTo) | 2.65M | 17.5K | $11,615 | Sci-Fi / Dystopian World-Building | Midjourney, ComfyUI / Stable Diffusion |
| `EV-REF-04` | [RESET \| AI Sci-Fi Short Film \| Higgsfield Film Festival](https://www.youtube.com/watch?v=BMLTQ0ouz1U) | 1.97M | 22.6K | $11,193 | Sci-Fi / Dystopian World-Building | Inferred |
| `EV-REF-05` | [Zombie Robots \| Sands of Steel (2026) \| AI Short Film by Unbox14 Group](https://www.youtube.com/watch?v=-1iJob_X-Rk) | 1.67M | 11.3K | $9,516 | Sci-Fi / Dystopian World-Building | Inferred |
| `EV-REF-06` | [It Woke Up After 1,000 Years \| Dystopian Sci-Fi Short Film](https://www.youtube.com/watch?v=1Pyp9dXleUE) | 1.04M | 6.4K | $4,562 | Sci-Fi / Dystopian World-Building | Seedance |
| `EV-REF-07` | [JACKPOT (2026) \| Sci-Fi Comedy AI Short Film](https://www.youtube.com/watch?v=q98WM0Gta0A) | 1.02M | 24.2K | $5,792 | Sci-Fi / Dystopian World-Building | Seedance |
| `EV-REF-08` | [Future City 2125: 100 Years From Now \| Sci-fi AI Short Film (4K)](https://www.youtube.com/watch?v=V328AMkg5XQ) | 956.5K | 12.0K | $4,189 | Sci-Fi / Dystopian World-Building | Google Veo, Runway Gen-3/4, Midjourney |
