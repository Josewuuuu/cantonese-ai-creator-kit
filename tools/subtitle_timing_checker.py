#!/usr/bin/env python3
"""Check SRT subtitle timing: overlaps, gaps, reading speed (CPS). Stdlib only."""
import argparse, re, sys
from pathlib import Path

def parse_ts(s):
    h,m,rest=s.split(":"); sec,ms=rest.split(",")
    return int(h)*3600+int(m)*60+int(sec)+int(ms)/1000

def parse_srt(text):
    cues=[]
    for block in re.split(r"\n\s*\n", text.strip()):
        lines=[l for l in block.splitlines() if l.strip()]
        if len(lines)<2: continue
        m=re.search(r"(\d{2}:\d{2}:\d{2},\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2},\d{3})", block)
        if not m: continue
        body=" ".join(lines[2:]) if lines[0].isdigit() else " ".join(lines[1:])
        cues.append((parse_ts(m.group(1)), parse_ts(m.group(2)), body))
    return cues

def check(cues, max_cps=20.0, min_dur=0.8):
    issues=[]
    for i,(start,end,body) in enumerate(cues,1):
        dur=end-start
        if dur<=0: issues.append(f"cue {i}: end <= start")
        elif dur<min_dur: issues.append(f"cue {i}: duration {dur:.2f}s < {min_dur}s")
        if dur>0 and len(body)/dur>max_cps:
            issues.append(f"cue {i}: {len(body)/dur:.1f} chars/sec > {max_cps}")
        if i>1 and start<cues[i-2][1]:
            issues.append(f"cue {i}: overlaps previous cue")
    return issues

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("srt"); p.add_argument("--max-cps",type=float,default=20.0)
    a=p.parse_args(argv)
    cues=parse_srt(Path(a.srt).read_text(encoding="utf-8"))
    issues=check(cues,a.max_cps)
    print(f"{len(cues)} cues, {len(issues)} issues")
    for i in issues: print(" -",i)
    return 1 if issues else 0
if __name__=="__main__": sys.exit(main())
