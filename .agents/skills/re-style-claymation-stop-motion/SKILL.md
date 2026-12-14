---
name: re-style-claymation-stop-motion
description: Reverse engineer viral (500k+ views) YouTube AI videos in the "Claymation & Stop-Motion" art style. Extracts evidence-backed visual signatures, camera/motion cadence, lighting/color recipes, storyline hooks, audio design, prompt skeletons, and generation toolchains.
metadata:
  version: "1.0"
  art_style: "claymation-stop-motion"
  rpm_multiplier: "1.00"
  methodology: "REA-inspired evidence workflow (https://github.com/morluto/rea)"
---

# Reverse Engineering Skill: Claymation & Stop-Motion

> **Tactile plasticine claymation, felt/wool stop-motion, Lego/miniature dioramas, and handcrafted AI animation.**

Use this skill whenever a target 500k+ YouTube AI video is classified under `claymation-stop-motion`. Follow the evidence-first discipline from `../ai-video-reverse-engineer/SKILL.md` (modeled on `morluto/rea`): cite observable evidence IDs (`EV-META-*`, `EV-FRAME-*`, `EV-PACE-*`, `EV-AUDIO-*`) and explicitly record residual unknowns.

## 1. Visual Signature & Forensics Checklist (`EV-FRAME-*`)

Inspect extracted keyframes for these defining traits of **Claymation & Stop-Motion**:
- Visible thumbprints on clay, stray wool fibers on felt, miniature set glue/wood grain
- Macro tilt-shift shallow depth of field making everything feel 6 inches tall
- Slightly imperfect hand-sculpted proportions with charming tactile flaws

## 2. Camera, Motion & Cut Cadence (`EV-PACE-*`)

Measure shot boundaries with `ffmpeg` scene detection and compare against style norms:
- Choppy 8–12fps stepped stop-motion frame rate (CRITICAL: never smooth 60fps!)
- Locked-off miniature tabletop camera or tiny incremental push-ins
- Micro-jitter between frames simulating physical puppet manipulation

## 3. Lighting, Color Science & Post-FX (`EV-VIS-*`)

Extract dominant color histograms and inspect highlight roll-off / grain:
- Warm tabletop practical lamps, miniature spotlights, softbox studio reflections on glossy clay
- Cozy earthy tones (Wes Anderson / Aardman) OR moody Coraline blues/purples
- Subtle vignette and real-world miniature shadow falloff

## 4. Audio, Voiceover & Pacing Blueprint (`EV-AUDIO-*`)

- Quirky pizzicato strings, accordion, marimba, or playful whistled melodies
- Tactile ASMR-like foley (squishing clay, tiny clicks, paper rustling, wooden taps)
- Whimsical deadpan narration or expressive gibberish/grunts

## 5. Viral Storyline Archetypes (`EV-STORY-*`)

High-performing 500k+ videos in this art style typically follow these narrative structures:
- Tiny handcrafted world/cooking/crafting loop with satisfying ASMR foley
- Quirky dark-comedy fable in a miniature town
- Pop-culture movie scenes recreated in tactile claymation or Lego

## 6. Reproducible Generation Toolchain

- Keyframes: Midjourney / Flux with claymation/stop-motion/tilt-shift descriptors
- Video: Kling / Runway / Hailuo -> POST-PROCESS frame rate down to 10–12fps (Posterize Time)
- Post: Premiere/After Effects Posterize Time (10fps) + slight luminance flicker

## 7. Base Prompt Skeleton (Reverse-Engineered Template)

Adapt the bracketed slots using observed facts from your target's `EV-FRAME-*` and `EV-STORY-*` captures:

```text
Handcrafted stop-motion claymation frame, [sculpted plasticine/felt character with visible thumbprints], [miniature cardboard and wood diorama set], macro tilt-shift lens, warm studio tabletop lighting, Aardman/Laika tactile craft aesthetic, shallow depth of field
```

## 8. Artifact Audit & Quality Gates

Audit both the reference video (for model fingerprinting) and your reconstructed output against these common failure modes:
- Smooth 30/60fps interpolation destroying the stop-motion illusion
- Clay surfaces suddenly turning smooth/glossy like standard 3D CGI
- Miniature scale breaking due to wrong depth-of-field or flat lighting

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
| `EV-REF-01` | [Surreal AI Film • A Very Unusual Town \| The Quiet Road of Returning Sheep (4K)](https://www.youtube.com/watch?v=C3TFFxeFReQ) | 1.91M | 46.9K | $6,690 | Visual Showcase / Short Film | Google Veo, Midjourney, Suno / Udio |
