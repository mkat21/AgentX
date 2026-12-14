# Evidence, Comparison, and Verification Workflows

Adapted from `morluto/rea`'s evidence-driven reverse-engineering methodology for AI video production analysis.

## Evidence Ledger Schema

Every reverse-engineering dossier should cite stable `evidence_id` entries:

| Evidence ID Prefix | Source Artifact | What It Establishes |
| --- | --- | --- |
| `EV-META-*` | `yt-dlp` / `agentx-scrape` JSON | Views, likes, upload date, duration, tags, chapters, creator-disclosed tools |
| `EV-STORY-*` | Title, description, captions, chapters | Hook structure, 3-act beats, retention twists, emotional arc |
| `EV-PROBE-*` | `ffprobe` stream dump | Exact codec, resolution, SAR/DAR, FPS, audio sample rate/loudness |
| `EV-PACE-*` | `ffmpeg` scene-change log | Exact cut timestamps, Average Shot Length (ASL), pacing acceleration curve |
| `EV-FRAME-*` | Extracted keyframes (`frames/key_*.png`) | Composition, lens, color palette, lighting, texture, AI model artifacts |
| `EV-AUDIO-*` | Extracted audio / stems | Voiceover cadence, music genre/BPM, SFX layering, silence drops |
| `EV-REA-*` | `morluto/rea` capture/analysis JSON | Web/desktop AI studio internals, API payloads, preset parameters (when applicable) |

## Recording Residual Unknowns

Never present an inferred hypothesis as an observed fact. Track unknowns explicitly:

```json
{
  "unknown_id": "UNK-01",
  "question": "Which exact Flux/Midjourney style reference (--sref) produced the grain & color grade?",
  "supporting_evidence": ["EV-FRAME-02", "EV-FRAME-05"],
  "blocking_limitation": "Rendered YouTube MP4 strips image generation metadata and seeds.",
  "verification_plan": "Test 3 candidate --sref / LUT combinations and compare palette histograms against EV-FRAME-02."
}
```

## Parity Verification Checklist

Before declaring a style reverse-engineered:
1. **Hook parity (0–3s):** Does the opening frame + audio hook establish the premise as fast as the reference?
2. **Pacing parity:** Is the reconstructed ASL within +/- 0.5s of `EV-PACE-*`?
3. **Visual parity:** Do dominant color tones, grain/texture, and lighting contrast match `EV-FRAME-*`?
4. **Artifact cleanliness:** Did you avoid every failure mode listed in the style's Artifact Audit section?
