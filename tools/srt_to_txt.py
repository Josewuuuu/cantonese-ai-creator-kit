#!/usr/bin/env python3
"""Extract a plain-text transcript from an .srt subtitle file (free tool).

Useful for turning finished subtitles into a readable transcript for a
video description, a blog post, or proofreading -- without timestamps,
cue numbers or markup tags.

Modes:
  default        one cue per line
  --paragraph    join cues into flowing text, breaking paragraphs where
                 the gap between cues exceeds --gap seconds (default 2)
  --timestamps   prefix each line with [MM:SS] for reference

Usage:
    python3 tools/srt_to_txt.py subs.srt
    python3 tools/srt_to_txt.py subs.srt --paragraph -o transcript.txt
"""
import argparse
import re
import sys

TS_RE = re.compile(r"(\d+):(\d{2}):(\d{2})[,.](\d{3})")
TAG_RE = re.compile(r"<[^>]+>|\{[^}]*\}")


def parse_srt_cues(text):
    """Return [(start_seconds, end_seconds, cue_text), ...]."""
    cues = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
        timing = next((ln for ln in lines if "-->" in ln), None)
        if not timing:
            continue
        stamps = TS_RE.findall(timing)
        if len(stamps) < 2:
            continue

        def to_sec(t):
            h, m, s, ms = (int(x) for x in t)
            return h * 3600 + m * 60 + s + ms / 1000

        body = " ".join(
            TAG_RE.sub("", ln).strip()
            for ln in lines
            if "-->" not in ln and not ln.isdigit()
        )
        body = re.sub(r"\s+", " ", body).strip()
        if body:
            cues.append((to_sec(stamps[0]), to_sec(stamps[1]), body))
    return cues


def format_mmss(seconds):
    total = int(seconds)
    return f"{total // 60:02d}:{total % 60:02d}"


def to_lines(cues, timestamps=False):
    if timestamps:
        return [f"[{format_mmss(start)}] {body}" for start, _, body in cues]
    return [body for _, _, body in cues]


def to_paragraphs(cues, gap=2.0):
    """Join cues; a silence longer than `gap` seconds starts a paragraph."""
    paragraphs, current, prev_end = [], [], None
    for start, end, body in cues:
        if prev_end is not None and start - prev_end > gap and current:
            paragraphs.append(" ".join(current))
            current = []
        current.append(body)
        prev_end = end
    if current:
        paragraphs.append(" ".join(current))
    return paragraphs


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("srt", help="input .srt file")
    ap.add_argument("--paragraph", action="store_true",
                    help="join cues into paragraphs split on long silences")
    ap.add_argument("--gap", type=float, default=2.0,
                    help="silence in seconds that starts a new paragraph")
    ap.add_argument("--timestamps", action="store_true",
                    help="prefix each line with [MM:SS]")
    ap.add_argument("-o", "--out", help="write to this file instead of stdout")
    args = ap.parse_args(argv)

    with open(args.srt, encoding="utf-8-sig") as f:
        cues = parse_srt_cues(f.read())
    if not cues:
        print("No subtitle cues found.", file=sys.stderr)
        return 1
    if args.paragraph:
        text = "\n\n".join(to_paragraphs(cues, gap=args.gap))
    else:
        text = "\n".join(to_lines(cues, timestamps=args.timestamps))
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
