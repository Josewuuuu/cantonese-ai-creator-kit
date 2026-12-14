#!/usr/bin/env python3
"""Lint a YouTube video description before publishing (free tool).

Checks the things that quietly hurt a description: missing or invalid
chapters, too many hashtags, bare unlabelled URLs, over-long lines,
and an opening that is empty or just repeats the title.

Usage:
    python3 tools/description_lint.py description.txt
    python3 tools/description_lint.py description.txt --title "My title"
"""
import argparse
import re
import sys

CHAPTER_RE = re.compile(r"^(\d{1,2}:\d{2}(?::\d{2})?)\s+(\S.*)$")
URL_RE = re.compile(r"https?://\S+")
HASHTAG_RE = re.compile(r"(?<!\w)#\w+")


def chapter_seconds(stamp):
    parts = [int(p) for p in stamp.split(":")]
    if len(parts) == 2:
        return parts[0] * 60 + parts[1]
    return parts[0] * 3600 + parts[1] * 60 + parts[2]


def lint(text, title=""):
    """Return a list of warning strings; empty list means clean."""
    warnings = []
    lines = text.splitlines()
    stripped = [ln.strip() for ln in lines if ln.strip()]
    if not stripped:
        return ["description is empty"]
    if title and stripped[0].lower() == title.strip().lower():
        warnings.append("first line just repeats the title; "
                        "lead with the promise instead")
    if len(stripped[0]) < 20:
        warnings.append("first line is very short; the first ~100 "
                        "characters are what viewers see before 'more'")
    chapters = [(chapter_seconds(m.group(1)), m.group(2))
                for ln in stripped if (m := CHAPTER_RE.match(ln))]
    if chapters:
        if chapters[0][0] != 0:
            warnings.append("first chapter must start at 00:00")
        if len(chapters) < 3:
            warnings.append("chapters need at least 3 entries to work")
        for (a, _), (b, _) in zip(chapters, chapters[1:]):
            if b - a < 10:
                warnings.append("chapter gap under 10 seconds")
                break
    tags = HASHTAG_RE.findall(text)
    if len(tags) > 3:
        warnings.append(f"{len(tags)} hashtags; keep at most 3 specific ones")
    for ln in stripped:
        if URL_RE.search(ln) and len(URL_RE.sub("", ln).strip(" :-")) < 3:
            warnings.append(f"bare URL with no label: {ln[:60]}")
        if len(ln) > 200:
            warnings.append("a line is over 200 characters; "
                            "break it for readability")
            break
    return warnings


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("description", help="text file with the description")
    ap.add_argument("--title", default="", help="video title, to check repetition")
    args = ap.parse_args(argv)
    with open(args.description, encoding="utf-8-sig") as f:
        warnings = lint(f.read(), title=args.title)
    for w in warnings:
        print(f"WARN: {w}")
    print("OK: no warnings" if not warnings else f"{len(warnings)} warning(s)")
    return 0 if not warnings else 1


if __name__ == "__main__":
    raise SystemExit(main())
