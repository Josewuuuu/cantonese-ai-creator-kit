# Write SRT Subtitles｜寫 SRT 字幕教學

SRT is the simplest subtitle format that every platform accepts. If you can write a text file, you can subtitle a video — no special software needed.

## The format

Each subtitle block is four parts: a number, a time range, the text, a blank line.

```srt
1
00:00:00,500 --> 00:00:03,200
Love is not luck.

2
00:00:03,400 --> 00:00:06,800
Love is an art you practise.
```

Rules that matter:

- Times are `HH:MM:SS,mmm` — note the **comma** before milliseconds, not a dot. This is the number one cause of "my subtitles won't upload".
- The arrow is exactly `-->`, with spaces around it.
- Numbering starts at 1 and never skips.
- Save as UTF-8 plain text with the `.srt` extension.

## Timing that reads well

- **Minimum display:** about 1 second per short line; under that, viewers cannot finish reading.
- **Reading speed:** roughly 15–20 characters per second maximum. A 60-character line needs about 3–4 seconds.
- **No overlaps:** the next block starts after the previous one ends. Leave a small gap (100–200ms) so the change is visible.
- **Two lines maximum** per block, break at a natural phrase boundary, not mid-word.
- Sync to the voice, not the picture: a subtitle should appear when the words are spoken, and leave when they end.

## Workflow

1. Transcribe or take your narration script — the script is the most accurate source.
2. Split the script into subtitle-sized chunks (one idea per block).
3. Time each block against the audio. If narration was generated segment by segment, you already have exact segment durations — accumulate them.
4. Run a checker before uploading. This repo includes one: [`tools/subtitle_timing_checker.py`](../tools/subtitle_timing_checker.py) flags overlaps, too-short blocks and lines that are too fast to read.

```bash
python3 tools/subtitle_timing_checker.py subtitles.en.srt
```

## Uploading

- YouTube: Studio → Subtitles → Add language → Upload file → choose the `.srt`. Upload one language per file; name files clearly (`video.en.srt`, `video.zh.srt`).
- Keep the `.srt` as your editable source even if you also burn subtitles into the picture. Fixing a typo in text takes seconds; re-rendering video takes minutes.
- One language is enough to start. Add more only when you can keep them accurate — a wrong subtitle is worse than none.

## Common mistakes

- Dot instead of comma in timestamps.
- Overlapping blocks from copy-pasting times.
- Whole paragraphs in one block.
- Subtitles timed to scene changes instead of speech.
- Saving in a word processor with smart quotes and formatting — use a plain text editor.

---

Free tutorial from Akit. Want the full prompt set and identity-lock templates?
[Cantonese AI Creator Kit — US$2.99](https://www.creem.io/product/prod_e0ngzsENacv6OwUjf5PyW) ·
[AI Portrait Consistency Skill — US$2.99](https://www.creem.io/product/prod_7cSm36tGRDNhXA7YKy9IWr) ·
All links: [linktr.ee/akitreads](https://linktr.ee/akitreads)
