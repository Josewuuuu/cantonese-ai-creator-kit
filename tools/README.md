# Creator tools (free)

Stdlib-only Python tools, no install needed.

## Subtitle timing checker
Check an `.srt` for overlaps, too-short cues and reading speed (chars/sec).

```bash
python3 tools/subtitle_timing_checker.py subtitles.srt --max-cps 20
```

## Prompt compressor
Compress a long image prompt to a character budget while keeping identity, hair, pose, lighting and composition sentences first.

```bash
cat prompt.txt | python3 tools/prompt_compressor.py --limit 1000
```

## Tests
```bash
python3 -m pytest tests/ -q
```

## Contact sheet maker
Grid a folder of scene images or extracted video frames into one sheet
for identity/order verification. Layout maths is stdlib; drawing needs
Pillow (`pip install Pillow`).

```bash
python3 tools/make_contact_sheet.py frames/ --cols 5 --out sheet.png
```

## SRT shifter
Shift every subtitle cue by a fixed offset when subs are uniformly
early or late (e.g. after trimming an intro). Negative timestamps
clamp to zero with a warning.

```bash
python3 tools/srt_shift.py subs.srt --by 1.5 -o subs-shifted.srt
```

## SRT to YouTube chapters
Draft chapter timestamps from subtitles, or format and validate your
own chapter titles (first chapter 00:00, at least 3, gaps of 10s+).

```bash
python3 tools/srt_to_chapters.py subs.srt --every 60
python3 tools/srt_to_chapters.py subs.srt --markers chapters.txt
```

## SRT to plain-text transcript
Turn finished subtitles into a readable transcript for descriptions or
proofreading — no timestamps, cue numbers or markup.

```bash
python3 tools/srt_to_txt.py subs.srt
python3 tools/srt_to_txt.py subs.srt --paragraph -o transcript.txt
python3 tools/srt_to_txt.py subs.srt --timestamps
```

## Description linter
Check a YouTube description before publishing: chapter validity,
hashtag count, bare URLs, over-long lines, title repetition.

```bash
python3 tools/description_lint.py description.txt --title "My title"
```

## Title linter
Check a video title before publishing: mobile length, shouting caps,
stacked punctuation, unbalanced brackets, topic-first openings.

```bash
python3 tools/title_lint.py "3 Morning Habits That Stop the Rush"
python3 tools/title_lint.py --file titles.txt
```

## Backup manifest
Record size + SHA-256 for every file in a folder, then verify a
backup copy against it — prove the backup, do not trust it.

```bash
python3 tools/backup_manifest.py create videos/ -o manifest.json
python3 tools/backup_manifest.py verify manifest.json --root /backup/videos
```
