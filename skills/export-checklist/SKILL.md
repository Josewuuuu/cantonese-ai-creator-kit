---
name: export-checklist
description: Verify a finished video export before upload — resolution, frame rate, bitrate, colour tags, loudness, captions safe area, first frame and file naming — by checking the exported file itself, not the editing timeline.
---

# Export Checklist (free, open source)

Use this skill after exporting any video and before uploading it.
Skills here are free — use, adapt and share. 免費開源，隨便用。

## Inputs

- The exported file (the exact file that will be uploaded).
- Intended specs: resolution, frame rate, platform (long-form/Shorts).
- Subtitle file, if captions are uploaded separately.

## Workflow

1. **Probe the file.** With ffprobe or your player's info panel, confirm
   codec, resolution, frame rate, duration and audio sample rate match
   the intention. A silent frame-rate conversion (25→30) is a fail.
2. **Check colour.** Confirm Rec.709 tagging and limited range unless
   you deliberately chose otherwise. Grey blacks after a test upload
   usually mean a range/tag mismatch, not a grading problem.
3. **Check loudness.** Integrated loudness near −14 LUFS, true peak
   ≤ −1 dBTP. Listen once on a phone speaker.
4. **Watch the file, not the timeline.** Start, middle, end; first
   frame is the intended poster frame; no black frames, no frozen
   last frame, no clipped caption at the edges.
5. **Captions.** Burned-in captions sit clear of platform UI; separate
   SRT cues pass a timing check (see `tools/subtitle_timing_checker.py`)
   and match this export's timing, not an earlier cut.
6. **Name and keep.** `series-episode-title-1080p-v1.mp4`; never
   overwrite a verified export — bump the version. Keep the master;
   upload a copy.

## Failure handling

- Any spec mismatch: fix export settings and re-export; do not upload
  and hope the platform fixes it.
- State plainly which checks could not be performed (e.g. no loudness
  meter available) instead of claiming the file passed.
