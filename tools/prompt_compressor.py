#!/usr/bin/env python3
"""Compress an image prompt to a character budget, keeping identity/pose/scene keywords. Stdlib only."""
import argparse, re, sys
KEEP=("same face","same person","hair","eyebrow","full-body","half-body","portrait","lighting","composition","vertical","horizontal")
def compress(text, limit=1000):
    text=re.sub(r"\s+"," ",text).strip()
    if len(text)<=limit: return text
    sentences=re.split(r"(?<=[.!?])\s+",text)
    kept=[s for s in sentences if any(k in s.lower() for k in KEEP)]
    rest=[s for s in sentences if s not in kept]
    out=""
    for s in kept+rest:
        if len(out)+len(s)+1<=limit: out=(out+" "+s).strip()
    return out[:limit].rstrip()
def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--limit",type=int,default=1000)
    a=p.parse_args(argv); result=compress(sys.stdin.read(),a.limit)
    print(result); print(f"\n[{len(result)} chars]",file=sys.stderr); return 0
if __name__=="__main__": sys.exit(main())
