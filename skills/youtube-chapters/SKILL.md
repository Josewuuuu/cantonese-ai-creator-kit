---
name: youtube-chapters
description: Build verified YouTube chapter timestamps from a script or SRT subtitles — first chapter 00:00, at least 3 chapters, gaps of 10 seconds or more, titles edited by a human and checked against the real video before publishing.
---

# YouTube Chapters (free, open source)

Use this skill when a long-form video needs chapters in its description.
Skills here are free — use, adapt and share. 免費開源，隨便用。

## Inputs

- The final exported video (timestamps must match this file, not an
  earlier cut).
- The script with section breaks, and/or the final `.srt` subtitles.
- The video title, so chapter language matches it.

## Workflow

1. **Sections first.** List the script's real sections (opening, each
   main step, recap). Aim for 5–8 chapters on an 8-minute video; merge
   tiny sections instead of chaptering every sentence.
2. **Draft timestamps from subtitles.** Run
   `python3 tools/srt_to_chapters.py subs.srt --every 60` for draft
   times, or find each section's first subtitle cue by searching the
   SRT for its opening line.
3. **Write real titles.** Short scannable labels (under ~40 characters),
   useful words first, same language as the title. Never publish raw
   subtitle lines as titles.
4. **Format and validate.** Put titles in a markers file and run
   `python3 tools/srt_to_chapters.py subs.srt --markers chapters.txt`.
   Fix every warning: first chapter `00:00`, at least 3 chapters, no
   gap under 10 seconds.
5. **Verify in the video.** Seek to each timestamp in the final export
   and confirm the section starts there within a second or two. If all
   chapters are off by the same amount, the subtitles are shifted —
   fix the SRT (see `tools/srt_shift.py`) and redo, do not hand-nudge
   each chapter.
6. **Paste into the description** above any links, one chapter per
   line, and re-check after any re-export.

## Rules

- Timestamps come from the final video/subtitles, never estimated from
  script proportions.
- A chapter title is a promise about that section — no bait the
  section does not deliver.
- Do not chapter an intro logo or subscribe ask as its own chapter;
  `00:00` is the opening of the content.
- If the video is re-cut, chapters are redone and re-verified, not
  assumed to still fit.

## Done when

- [ ] First chapter `00:00`, ≥3 chapters, all gaps ≥10s, no warnings
- [ ] Titles human-edited, short, same language as the video title
- [ ] Every timestamp clicked/seeked and confirmed in the final video
- [ ] Description updated with the verified list
