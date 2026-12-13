#!/usr/bin/env python3
"""Count words, characters and CJK characters; check a character limit.

Useful for video descriptions (keep under 1000 chars), prompt budgets
and narration scripts (estimate speaking time). Stdlib only.

Usage: python3 word_count.py [--limit 1000] [file ...]   (stdin if no file)
Exit code 1 if any input exceeds --limit.
"""
import argparse, re, sys

CJK = re.compile(r"[㐀-鿿぀-ヿ가-힯]")
WORD = re.compile(r"[A-Za-z0-9]+(?:['-][A-Za-z0-9]+)*")

def count(text):
    """Return dict of counts for text."""
    return {
        "chars": len(text),
        "chars_no_space": len(re.sub(r"\s", "", text)),
        "words": len(WORD.findall(text)),
        "cjk_chars": len(CJK.findall(text)),
        "lines": text.count("\n") + (1 if text and not text.endswith("\n") else 0),
    }

def speaking_seconds(text, cjk_per_min=260, words_per_min=150):
    """Rough narration time: CJK chars and English words at speaking pace."""
    c = count(text)
    return c["cjk_chars"] / cjk_per_min * 60 + c["words"] / words_per_min * 60

def check_limit(text, limit):
    """Return list of issues; empty means within limit."""
    n = len(text)
    return [f"over limit: {n} chars > {limit}"] if n > limit else []

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--limit", type=int, default=None, help="character limit to check")
    p.add_argument("files", nargs="*", help="files to count (default: stdin)")
    a = p.parse_args(argv)
    sources = [(f, open(f, encoding="utf-8").read()) for f in a.files] or [("<stdin>", sys.stdin.read())]
    failed = False
    for name, text in sources:
        c = count(text)
        print(f"{name}: {c['chars']} chars, {c['words']} words, "
              f"{c['cjk_chars']} CJK, {c['lines']} lines, "
              f"~{speaking_seconds(text):.0f}s narration")
        if a.limit:
            for issue in check_limit(text, a.limit):
                print(f"  {issue}", file=sys.stderr); failed = True
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main())
