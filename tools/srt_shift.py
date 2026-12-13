#!/usr/bin/env python3
"""Shift every cue in an .srt file by a fixed offset (seconds). Stdlib only.

Use when subtitles are uniformly early or late against the voice —
e.g. after trimming an intro or joining segments. For drift that
grows over time, re-time against the voice instead; a fixed shift
cannot fix proportional drift.

Examples:
    python3 tools/srt_shift.py subs.srt --by 1.5            # 1.5s later
    python3 tools/srt_shift.py subs.srt --by -0.8 -o out.srt # 0.8s earlier

Cues that would start before 00:00:00,000 are clamped to zero and
reported on stderr. The input file is never overwritten unless you
pass it again with -o.
"""
import argparse, re, sys
from pathlib import Path

TS = re.compile(r"(\d{2,}):(\d{2}):(\d{2}),(\d{3})")


def parse_ts(s):
    m = TS.fullmatch(s.strip())
    if not m:
        raise ValueError(f"bad timestamp: {s!r}")
    h, mi, sec, ms = (int(x) for x in m.groups())
    return h * 3600 + mi * 60 + sec + ms / 1000


def format_ts(seconds):
    if seconds < 0:
        seconds = 0
    total_ms = round(seconds * 1000)
    h, rem = divmod(total_ms, 3600000)
    mi, rem = divmod(rem, 60000)
    sec, ms = divmod(rem, 1000)
    return f"{h:02d}:{mi:02d}:{sec:02d},{ms:03d}"


def shift_srt(text, offset):
    """Return (new_text, clamped_count). Only timestamp lines change."""
    clamped = 0

    def repl(m):
        nonlocal clamped
        t = parse_ts(m.group(0)) + offset
        if t < 0:
            clamped += 1
        return format_ts(t)

    return TS.sub(repl, text), clamped


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("srt")
    p.add_argument("--by", type=float, required=True,
                   help="offset in seconds; positive = later, negative = earlier")
    p.add_argument("-o", "--out", help="output file (default: stdout)")
    a = p.parse_args(argv)
    text = Path(a.srt).read_text(encoding="utf-8")
    out, clamped = shift_srt(text, a.by)
    if clamped:
        print(f"warning: {clamped} timestamp(s) clamped to 00:00:00,000",
              file=sys.stderr)
    if a.out:
        Path(a.out).write_text(out, encoding="utf-8")
        print(f"wrote {a.out} (shifted {a.by:+.3f}s)")
    else:
        sys.stdout.write(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
