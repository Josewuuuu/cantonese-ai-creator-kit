#!/usr/bin/env python3
"""Turn an .srt subtitle file into YouTube chapter timestamps (free tool).

Two modes:
  1. Auto: pick the first cue at/after every N seconds and use its text
     (cleaned and shortened) as a draft chapter title.
  2. Markers: you supply the real titles, one per line, e.g.
         00:00 Opening
         01:23 The first mistake
         125 Why it matters          (plain seconds also work)
     The tool formats and validates them.

YouTube chapter rules checked here: the first chapter must start at
00:00, there must be at least 3 chapters, and each chapter must be at
least 10 seconds long. Titles are yours to write -- auto titles are only
a draft to edit, never publish them unchecked.

Usage:
    python3 tools/srt_to_chapters.py subs.srt --every 60
    python3 tools/srt_to_chapters.py subs.srt --markers chapters.txt
"""
import argparse
import re
import sys

TS_RE = re.compile(r"(\d+):(\d{2}):(\d{2})[,.](\d{3})")
MARKER_RE = re.compile(
    r"^\s*(?:(\d+):)?(\d{1,2}):(\d{2})\s+(.+?)\s*$|^\s*(\d+(?:\.\d+)?)\s+(.+?)\s*$"
)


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
        body = " ".join(ln for ln in lines if "-->" not in ln and not ln.isdigit())
        cues.append((to_sec(stamps[0]), to_sec(stamps[1]), body))
    return cues


def format_timestamp(seconds):
    """0 -> '00:00', 83 -> '01:23', 3723 -> '1:02:03'."""
    seconds = max(0, int(round(seconds)))
    h, rem = divmod(seconds, 3600)
    m, s = divmod(rem, 60)
    if h:
        return f"{h}:{m:02d}:{s:02d}"
    return f"{m:02d}:{s:02d}"


def clean_title(text, limit=40):
    """Strip markup, collapse spaces, shorten at a word boundary."""
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\s+", " ", text).strip(" .,-")
    if len(text) <= limit:
        return text
    cut = text[:limit].rsplit(" ", 1)[0].rstrip(" .,-")
    return (cut or text[:limit]) + "…"


def auto_chapters(cues, every=60):
    """Draft chapters: first cue at/after each `every`-second mark."""
    if not cues:
        return []
    chapters = [(0, clean_title(cues[0][2]) or "Opening")]
    next_mark = every
    for start, _end, body in cues[1:]:
        if start >= next_mark:
            title = clean_title(body)
            if title and title != chapters[-1][1]:
                chapters.append((int(start), title))
            next_mark = int(start) + every
    return chapters


def parse_markers(text):
    """Parse 'MM:SS Title' / 'H:MM:SS Title' / 'seconds Title' lines."""
    chapters = []
    for line in text.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        m = MARKER_RE.match(line)
        if not m:
            raise ValueError(f"Cannot parse marker line: {line!r}")
        if m.group(5) is not None:
            start, title = float(m.group(5)), m.group(6)
        else:
            h = int(m.group(1) or 0)
            start = h * 3600 + int(m.group(2)) * 60 + int(m.group(3))
            title = m.group(4)
        chapters.append((int(start), title.strip()))
    return sorted(chapters)


def validate_chapters(chapters, min_gap=10):
    """Return a list of warnings against YouTube's chapter rules."""
    warnings = []
    if not chapters:
        return ["no chapters"]
    if chapters[0][0] != 0:
        warnings.append("first chapter must start at 00:00")
    if len(chapters) < 3:
        warnings.append("YouTube needs at least 3 chapters")
    for (prev, _), (start, title) in zip(chapters, chapters[1:]):
        if start - prev < min_gap:
            warnings.append(
                f"chapter at {format_timestamp(start)} ({title}) is less "
                f"than {min_gap}s after the previous one"
            )
    return warnings


def render(chapters):
    return "\n".join(f"{format_timestamp(s)} {t}" for s, t in chapters)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("srt", help="subtitle .srt file (timing reference)")
    ap.add_argument("--every", type=int, default=60,
                    help="auto mode: seconds between draft chapters (default 60)")
    ap.add_argument("--markers", help="file of 'MM:SS Title' lines (your real titles)")
    args = ap.parse_args(argv)

    with open(args.srt, encoding="utf-8-sig") as f:
        cues = parse_srt_cues(f.read())
    if not cues:
        print("No cues found in SRT.", file=sys.stderr)
        return 1
    if args.markers:
        with open(args.markers, encoding="utf-8-sig") as f:
            chapters = parse_markers(f.read())
    else:
        chapters = auto_chapters(cues, every=args.every)
        print("# Draft titles from subtitle text -- edit before publishing.",
              file=sys.stderr)
    print(render(chapters))
    for w in validate_chapters(chapters):
        print(f"warning: {w}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
