# YouTube Chapters From Your SRT｜用字幕檔做章節時間

Free tutorial. Chapters help viewers jump to the part they need, and they
cost you five minutes if you already have subtitles. 免費教學：有字幕檔，
章節時間唔使逐秒估，照字幕時間對準就得。

## The rules that actually matter

- The first chapter must start at `00:00`.
- You need at least 3 chapters.
- Every chapter must be at least 10 seconds long.
- Put the list in the video description, one chapter per line:
  `01:23 Title`.

If any rule breaks, YouTube silently shows no chapters at all — that is
the usual reason "chapters don't work".

## Step 1: mark sections while you write, not after

While scripting, note each section change ("opening", "the mistake",
"the fix", "recap"). Chapters are section titles, not a summary of every
sentence. 5–8 chapters for an 8-minute video is plenty; 20 chapters is a
table of contents nobody reads.

寫稿嗰陣已經分好段，之後對章節就會快好多，唔使剪完先估邊度轉段。

## Step 2: get draft timestamps from the SRT

Use the free tool in this repo:

```bash
python3 tools/srt_to_chapters.py subs.srt --every 60
```

It picks the first subtitle cue at/after each minute and uses the cue
text as a **draft** title. Draft means draft: subtitle text is spoken
language, chapter titles should be short labels a viewer can scan.

## Step 3: replace drafts with your real titles

Write your titles in a markers file and let the tool format + validate:

```text
00:00 Opening
01:23 The mistake most people make
03:40 The fix, step by step
06:15 Recap and next step
```

```bash
python3 tools/srt_to_chapters.py subs.srt --markers chapters.txt
```

The tool warns if the first chapter is not `00:00`, if there are fewer
than 3, or if two chapters sit closer than 10 seconds.

## Step 4: verify against the actual video

Timestamps drift when you trim an intro after subtitling. Before
publishing, click each chapter in the draft description preview (or seek
to each time in your editor) and confirm the section really starts
there, within a second or two. 發布前逐個章節撳一次，確認真係嗰段開始，
唔好淨係信檔案時間。

If every chapter is off by the same amount, your subtitles are uniformly
shifted — fix the SRT first with `tools/srt_shift.py`, then redo the
chapters.

## Title tips

- Front-load the useful words: "The fix" beats "Now let me show you…".
- Keep titles under about 40 characters so they survive mobile.
- No clickbait mismatch: a chapter title is a promise about that section.
- Same language as the video title; mixing languages confuses search.

## Common mistakes

1. First chapter at `00:05` instead of `00:00` → no chapters shown.
2. Chapters every 15 seconds → clutter, and any gap under 10s kills it.
3. Copying subtitle lines as titles → unreadable in the chapter list.
4. Updating the video file but not the description timestamps.

## Checklist

- [ ] First chapter `00:00`, at least 3 chapters, gaps ≥ 10s
- [ ] Titles are short labels, edited by a human
- [ ] Each timestamp clicked and verified in the real video
- [ ] Description updated if the video was re-exported
