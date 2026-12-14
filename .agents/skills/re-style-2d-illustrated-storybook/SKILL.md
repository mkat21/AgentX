---
name: re-style-2d-illustrated-storybook
description: Reverse engineer viral (500k+ views) YouTube AI videos in the "2D Illustrated & Storybook Motion" art style. Extracts evidence-backed visual signatures, camera/motion cadence, lighting/color recipes, storyline hooks, audio design, prompt skeletons, and generation toolchains.
metadata:
  version: "1.0"
  art_style: "2d-illustrated-storybook"
  rpm_multiplier: "1.10"
  methodology: "REA-inspired evidence workflow (https://github.com/morluto/rea)"
---

# Reverse Engineering Skill: 2D Illustrated & Storybook Motion

> **Oil-painted, watercolor, comic-book, ukiyo-e, or illustrated motion-comic visual storytelling.**

Use this skill whenever a target 500k+ YouTube AI video is classified under `2d-illustrated-storybook`. Follow the evidence-first discipline from `../ai-video-reverse-engineer/SKILL.md` (modeled on `morluto/rea`): cite observable evidence IDs (`EV-META-*`, `EV-FRAME-*`, `EV-PACE-*`, `EV-AUDIO-*`) and explicitly record residual unknowns.

## 1. Visual Signature & Forensics Checklist (`EV-FRAME-*`)

Inspect extracted keyframes for these defining traits of **2D Illustrated & Storybook Motion**:
- Visible brushwork, cold-press watercolor paper grain, ink cross-hatching, or gold-leaf accents
- Cohesive illustration style locked via style reference (--sref) across every scene
- Clean compositional negative space for captions, quotes, or storybook typography

## 2. Camera, Motion & Cut Cadence (`EV-PACE-*`)

Measure shot boundaries with `ffmpeg` scene detection and compare against style norms:
- Gentle 2.5D parallax/Ken Burns camera drift combined with subtle localized AI motion (water, clouds, eyes)
- Page-turn or ink-bleed transitions between narrative beats
- Calm 4–7s scene holds suited for reflective narration

## 3. Lighting, Color Science & Post-FX (`EV-VIS-*`)

Extract dominant color histograms and inspect highlight roll-off / grain:
- Harmonious limited color palettes (2–3 dominant hues per chapter)
- Painterly luminous highlights and soft warm paper undertones
- Consistent contrast curve so consecutive illustrations feel drawn by one artist

## 4. Audio, Voiceover & Pacing Blueprint (`EV-AUDIO-*`)

- Warm storytelling voiceover (calm, measured cadence with deliberate pauses)
- Acoustic guitar, solo cello, harp, or gentle rain/fireplace ambience
- Soft page-turn, quill-scratch, or wind-chime beat transitions

## 5. Viral Storyline Archetypes (`EV-STORY-*`)

High-performing 500k+ videos in this art style typically follow these narrative structures:
- Philosophical / stoic / Zen parable with a closing life lesson
- Folklore fairy tale or original bedtime storybook narrative
- Serialized comic-book / graphic-novel chapters

## 6. Reproducible Generation Toolchain

- Keyframes: Midjourney (--sref style lock) / Flux Style LoRA / Leonardo AI
- Video: Kling / Runway / Hailuo with low motion intensity OR CapCut/AE 2.5D depth parallax
- Voice & Music: ElevenLabs warm narrator + Suno acoustic/ambient score

## 7. Base Prompt Skeleton (Reverse-Engineered Template)

Adapt the bracketed slots using observed facts from your target's `EV-FRAME-*` and `EV-STORY-*` captures:

```text
Hand-painted [watercolor and ink / oil-on-canvas] storybook illustration, [subject and symbolic scene], visible textured brushwork on cold-press paper, warm harmonious limited palette, luminous painterly lighting, classic picture-book composition, consistent style
```

## 8. Artifact Audit & Quality Gates

Audit both the reference video (for model fingerprinting) and your reconstructed output against these common failure modes:
- Style drift between scenes (e.g., watercolor turning into glossy 3D render)
- Textured paper grain stretching unnaturally during AI camera movement
- Over-animated limbs breaking the delicate illustrated aesthetic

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
| `EV-REF-01` | [Sora AI is getting out of hand bro..](https://www.youtube.com/watch?v=Vi5hpMN6R24) | 596.5K | 29.5K | $2,297 | Visual Showcase / Short Film | OpenAI Sora |
