---
name: re-style-surreal-horror-liminal
description: Reverse engineer viral (500k+ views) YouTube AI videos in the "Surreal Horror & Liminal Spaces" art style. Extracts evidence-backed visual signatures, camera/motion cadence, lighting/color recipes, storyline hooks, audio design, prompt skeletons, and generation toolchains.
metadata:
  version: "1.0"
  art_style: "surreal-horror-liminal"
  rpm_multiplier: "1.05"
  methodology: "REA-inspired evidence workflow (https://github.com/morluto/rea)"
---

# Reverse Engineering Skill: Surreal Horror & Liminal Spaces

> **Uncanny valley horror, analog horror, backrooms/liminal spaces, megalophobia, and eerie dreamcore.**

Use this skill whenever a target 500k+ YouTube AI video is classified under `surreal-horror-liminal`. Follow the evidence-first discipline from `../ai-video-reverse-engineer/SKILL.md` (modeled on `morluto/rea`): cite observable evidence IDs (`EV-META-*`, `EV-FRAME-*`, `EV-PACE-*`, `EV-AUDIO-*`) and explicitly record residual unknowns.

## 1. Visual Signature & Forensics Checklist (`EV-FRAME-*`)

Inspect extracted keyframes for these defining traits of **Surreal Horror & Liminal Spaces**:
- Uncanny symmetry, endless empty fluorescent corridors, colossal submerged or fog-shrouded entities
- Found-footage camcorder grain, bodycam/dashcam fisheye distortion, night-vision green
- Intentionally leveraging AI's eerie morphing/dream-logic as a feature rather than a bug

## 2. Camera, Motion & Cut Cadence (`EV-PACE-*`)

Measure shot boundaries with `ffmpeg` scene detection and compare against style norms:
- First-person handheld POV walking down hallways or diving underwater
- Unsettling slow zoom-ins on a figure standing too still in the distance
- Sudden hard cuts, brief static glitches, or jarring perspective shifts

## 3. Lighting, Color Science & Post-FX (`EV-VIS-*`)

Extract dominant color histograms and inspect highlight roll-off / grain:
- Sickly fluorescent yellow-green, pitch-black flashlights, murky deep-ocean teal
- Crushed shadows leaving 60%+ of frame in darkness to trigger imagination
- Harsh direct flash photography look (liminal / 2000s digicam aesthetic)

## 4. Audio, Voiceover & Pacing Blueprint (`EV-AUDIO-*`)

- Sub-bass infrasound hums, fluorescent buzz, distant echoing footsteps, distorted music boxes
- Long tense silences broken by sudden metallic groans or whispered distortion
- Minimal or clinical EAS (Emergency Alert System) / TTS narration

## 5. Viral Storyline Archetypes (`EV-STORY-*`)

High-performing 500k+ videos in this art style typically follow these narrative structures:
- Escalating phobia countdown ('Deepest Ocean Creatures', 'Scariest Places on Earth')
- Found-footage expedition that encounters an inexplicable entity
- Rules-based survival horror ('If you hear knocking at 3 AM, do not look up')

## 6. Reproducible Generation Toolchain

- Keyframes: Midjourney (--weird / --chaos parameters) / Flux
- Video: Runway Gen-3 / Kling / Luma (morphing between keyframes for nightmare transitions)
- Audio: Freesound/ElevenLabs SFX + pitched-down reverb ambience
- Post: Camcorder/bodycam OSD overlay, chromatic aberration, tape glitch cuts

## 7. Base Prompt Skeleton (Reverse-Engineered Template)

Adapt the bracketed slots using observed facts from your target's `EV-FRAME-*` and `EV-STORY-*` captures:

```text
Found footage 2004 camcorder frame, [eerie liminal space or colossal shadowed entity], harsh direct flashlight beam cutting through thick fog, sickly fluorescent cast, uncanny unsettling atmosphere, low-res VHS compression artifacts, first-person POV
```

## 8. Artifact Audit & Quality Gates

Audit both the reference video (for model fingerprinting) and your reconstructed output against these common failure modes:
- Accidental comedy when monster anatomy looks silly rather than obscured in shadow
- Over-lit frames killing suspense (horror relies on negative space)
- Clean modern UI/fonts breaking found-footage immersion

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
| `EV-REF-01` | [MORA - Short Horror Film](https://www.youtube.com/watch?v=mUXpTAdu_8U) | 6.24M | 83.4K | $29,833 | Horror / Found Footage / Phobia | Midjourney, ComfyUI / Stable Diffusion |
| `EV-REF-02` | [LEVIATHAN \| AI Short Film \| Higgsfield Talent Contest](https://www.youtube.com/watch?v=kJi_Z4IeE_A) | 4.09M | 21.6K | $15,050 | Horror / Found Footage / Phobia | Inferred |
| `EV-REF-03` | [You’re in an AI video](https://www.youtube.com/watch?v=rHDf2DCnBKw) | 4.01M | 95.8K | $337 | Visual Showcase / Short Film | Inferred |
| `EV-REF-04` | [Pizza Nuggets Ad 1993 (Found Footage) - AI Made](https://www.youtube.com/watch?v=Zrg4t3_PdLM) | 1.50M | 33.7K | $5,517 | Horror / Found Footage / Phobia | Runway Gen-3/4, Midjourney |
| `EV-REF-05` | [Surreal AI Film • The Quiet People By The Sea (4K)](https://www.youtube.com/watch?v=zOS0oOeTO64) | 1.47M | 31.4K | $5,421 | Visual Showcase / Short Film | Google Veo, Midjourney, Suno / Udio |
| `EV-REF-06` | [Why Old AI Generated Videos Are So Terrifying](https://www.youtube.com/watch?v=nVQSbNJI0Gg) | 1.06M | 36.1K | $3,896 | Horror / Found Footage / Phobia | Inferred |
| `EV-REF-07` | [MARCO POLO \| Short AI movie\| Higgsfield Film Festival](https://www.youtube.com/watch?v=odUiyPKVOOQ) | 749.7K | 11.6K | $2,759 | Horror / Found Footage / Phobia | Inferred |
| `EV-REF-08` | [SHADOWBORNE - Welcome to the Nightmare \| Chapter Three \| Epic Dark Fantasy Short Film 2026](https://www.youtube.com/watch?v=MFBdD2JkyDk) | 561.5K | 6.3K | $2,684 | Horror / Found Footage / Phobia | Seedance |
