---
name: description-writer
description: Write or repair a YouTube video description — promise-first opening lines, valid chapters, labelled links, AI disclosure and at most three specific hashtags — then lint it before publishing.
---

# Description Writer (free, open source)

Use this skill when drafting or fixing a video description.
Skills here are free — use, adapt and share. 免費開源，隨便用。

## Inputs

- Video title and one-sentence promise (who it is for, what changes).
- Chapter markers or the subtitle SRT (draft chapters with
  `tools/srt_to_chapters.py`, then rename titles by hand).
- Links actually mentioned in the video; series/playlist link.
- Whether imagery, voice or music is AI-generated.

## Workflow

1. **Opening two lines.** Promise in the viewer's words; do not
   repeat the title verbatim. Read aloud — would you click?
2. **Chapters.** First at `00:00`, at least three, 10s+ gaps, titles
   naming the payoff, not "Part 2".
3. **Links.** Only mentioned links, each with a short label; one
   primary link first.
4. **Series line + disclosure.** One sentence on the series; plain
   AI disclosure sentence when applicable, plus the platform label.
5. **Hashtags.** Maximum three, specific over broad.
6. **Lint.** `python3 tools/description_lint.py description.txt`;
   fix every warning or state why it stays.

## Failure handling

- No chapters available: publish without a broken chapter list rather
  than inventing timestamps.
- Never pad with keyword soup to fill the character limit; a tight
  description serves viewers and search better.
