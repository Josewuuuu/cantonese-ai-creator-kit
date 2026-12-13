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
