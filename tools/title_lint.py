#!/usr/bin/env python3
"""Lint a video title before publishing (free tool).

Checks the things that quietly cost clicks: titles too long for
mobile, shouting caps, stacked punctuation, unbalanced brackets,
and a title with no searchable words up front.

Usage:
    python3 tools/title_lint.py "3 Morning Habits That Stop the Rush"
    python3 tools/title_lint.py --file titles.txt   # one title per line
"""
import argparse
import re
import sys

MAX_LEN = 60          # beyond this, mobile truncates hard
FRONT = 50            # searchable words should land inside here
STACKED_RE = re.compile(r"([!?.,])\1+|\?!|!\?")


def lint(title):
    """Return a list of warning strings; empty list means clean."""
    t = title.strip()
    if not t:
        return ["title is empty"]
    warnings = []
    if len(t) > MAX_LEN:
        warnings.append(f"{len(t)} characters; over {MAX_LEN} gets "
                        "truncated on mobile — front-load the promise")
    letters = [c for c in t if c.isalpha() and c.isascii()]
    if letters and sum(c.isupper() for c in letters) / len(letters) > 0.6:
        warnings.append("mostly ALL CAPS reads as shouting/spam")
    if STACKED_RE.search(t):
        warnings.append("stacked punctuation (!! ?? ?!) cheapens the promise")
    for open_c, close_c in (("(", ")"), ("[", "]"), ("{", "}")):
        if t.count(open_c) != t.count(close_c):
            warnings.append(f"unbalanced {open_c}{close_c} brackets")
    words = t.split()
    if len(words) < 3 and len(t) < 12:
        warnings.append("very short; no room for a promise or searchable words")
    if t.lower().startswith(("my ", "the video", "video about")):
        warnings.append("starts with topic, not promise; lead with the payoff")
    return warnings


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("title", nargs="?", help="the title to lint")
    ap.add_argument("--file", help="text file, one title per line")
    args = ap.parse_args(argv)
    if args.file:
        with open(args.file, encoding="utf-8-sig") as f:
            titles = [ln.strip() for ln in f if ln.strip()]
    elif args.title:
        titles = [args.title]
    else:
        ap.error("give a title or --file")
    bad = 0
    for t in titles:
        warnings = lint(t)
        for w in warnings:
            print(f"WARN [{t[:50]}]: {w}")
        if warnings:
            bad += 1
        else:
            print(f"OK: {t}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
