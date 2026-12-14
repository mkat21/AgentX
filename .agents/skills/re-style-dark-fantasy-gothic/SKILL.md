---
name: re-style-dark-fantasy-gothic
description: Reverse engineer viral (500k+ views) YouTube AI videos in the "Dark Fantasy & Gothic Lore" art style. Extracts evidence-backed visual signatures, camera/motion cadence, lighting/color recipes, storyline hooks, audio design, prompt skeletons, and generation toolchains.
metadata:
  version: "1.0"
  art_style: "dark-fantasy-gothic"
  rpm_multiplier: "1.10"
  methodology: "REA-inspired evidence workflow (https://github.com/morluto/rea)"
---

# Reverse Engineering Skill: Dark Fantasy & Gothic Lore

> **1970s/80s dark fantasy aesthetic, medieval gothic worlds, eldritch knights, and atmospheric lore videos.**

Use this skill whenever a target 500k+ YouTube AI video is classified under `dark-fantasy-gothic`. Follow the evidence-first discipline from `../ai-video-reverse-engineer/SKILL.md` (modeled on `morluto/rea`): cite observable evidence IDs (`EV-META-*`, `EV-FRAME-*`, `EV-PACE-*`, `EV-AUDIO-*`) and explicitly record residual unknowns.

## 1. Visual Signature & Forensics Checklist (`EV-FRAME-*`)

Inspect extracted keyframes for these defining traits of **Dark Fantasy & Gothic Lore**:
- Heavy 1970s/80s Panavision optical grain, soft vintage lens bloom, muted moss/sepia/crimson palette
- Monumental gothic architecture, tattered cloaks, weathered armor, mist-shrouded swamps
- Frank Frazetta / Zdzislaw Beksinski / Pan's Labyrinth painterly chiaroscuro

## 2. Camera, Motion & Cut Cadence (`EV-PACE-*`)

Measure shot boundaries with `ffmpeg` scene detection and compare against style norms:
- Hypnotic slow push-ins and drifting atmospheric pans (often 3–6s per shot)
- Minimal frantic motion—subtle cape billow, flickering torchlight, drifting ash/fog
- Cross-dissolves and dip-to-black transitions that feel like cursed archival reels

## 3. Lighting, Color Science & Post-FX (`EV-VIS-*`)

Extract dominant color histograms and inspect highlight roll-off / grain:
- Low-key chiaroscuro lighting with deep crushed shadows and amber torch highlights
- Desaturated greens, bone whites, oxidized gold, and blood reds
- Heavy analog film halation, vignette, and occasional 16mm/35mm dust scratches

## 4. Audio, Voiceover & Pacing Blueprint (`EV-AUDIO-*`)

- Dungeon synth, dark ambient drones, slowed choral chants, or melancholic lute
- Deep gravelly narrator voice delivering mythic/cryptic lore
- Distant thunder, howling wind, clanking armor, crackling hearth fire

## 5. Viral Storyline Archetypes (`EV-STORY-*`)

High-performing 500k+ videos in this art style typically follow these narrative structures:
- World-building lore compendium ('Forbidden Realms', 'Lost Orders of Knights')
- Slow-burn gothic pilgrimage toward an ancient boss or curse
- Retro-styled 'lost 1982 fantasy movie' trailer or scene compilation

## 6. Reproducible Generation Toolchain

- Keyframes: Midjourney v6 (--sref vintage fantasy stills) / Flux Dark Fantasy LoRA
- Video: Kling / Runway Gen-3 / Luma with low motion-scale (0.2–0.4) to preserve painterly texture
- Music: Suno / Udio ('1980s dungeon synth dark ambient tape saturation')
- Post: DaVinci Resolve / Premiere with 16mm grain overlay + VHS/CRT softening

## 7. Base Prompt Skeleton (Reverse-Engineered Template)

Adapt the bracketed slots using observed facts from your target's `EV-FRAME-*` and `EV-STORY-*` captures:

```text
1978 dark fantasy film still shot on 35mm Panavision, [knight/sorcerer/eldritch creature], [misty gothic cathedral or cursed forest], chiaroscuro torchlight, muted earthy palette, heavy film grain, soft vintage halation, eerie mythic atmosphere
```

## 8. Artifact Audit & Quality Gates

Audit both the reference video (for model fingerprinting) and your reconstructed output against these common failure modes:
- Over-sharpened modern digital look breaking the 1970s/80s analog illusion
- Armor plates or sword hilts melting during camera movement
- Excessive motion speed ruining the hypnotic ambient pacing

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
| `EV-REF-01` | [THE LOST KIND \| FULL MOVIE \| 4K Epic Dark Fantasy Film (Complete Story)](https://www.youtube.com/watch?v=6pbhGtHRTwA) | 15.02M | 99.2K | $75,230 | Dark Fantasy / Lore Compendium | Inferred |
| `EV-REF-02` | [CRAFT (1979): The First Night \| Episode 1](https://www.youtube.com/watch?v=zX-e9LRR_ko) | 2.67M | 214.6K | $10,298 | Dark Fantasy / Lore Compendium | Runway Gen-3/4 |
| `EV-REF-03` | [The Hunt - Full Movie \| The Hunter Becomes the Hunted \| Dark Fantasy AI Film](https://www.youtube.com/watch?v=elxkk5_8nbI) | 2.52M | 17.5K | $12,636 | Dark Fantasy / Lore Compendium | Inferred |
| `EV-REF-04` | [The Chronicles of Bone: The Last Assassin \| Dark Fantasy Full AI Film](https://www.youtube.com/watch?v=0XyIGiUqhMs) | 585.2K | 4.0K | $2,932 | Dark Fantasy / Lore Compendium | Inferred |
| `EV-REF-05` | [The Most Epic AI Short Film You'll See Today (Seedance 2.5 & Astra)](https://www.youtube.com/watch?v=f8FHas1dmt8) | 565.2K | 8.1K | $2,176 | Dark Fantasy / Lore Compendium | Google Veo, Runway Gen-3/4, Seedance |
| `EV-REF-06` | [SHADOWBORNE - Welcome to the Nightmare \| Chapter Three \| Epic Dark Fantasy Short Film 2026](https://www.youtube.com/watch?v=MFBdD2JkyDk) | 561.6K | 6.3K | $2,814 | Horror / Found Footage / Phobia | Seedance |
