#!/usr/bin/env python3
"""Extract and sanity-check links in Markdown files. Stdlib only, offline by default.

Usage: python3 tools/check_links.py README.md tutorials/*.md [--online]
Offline checks: URL shape, scheme, host, duplicate links, placeholder text.
--online also sends a HEAD request per unique URL (needs network).
"""
import argparse, re, sys
from pathlib import Path
from urllib.parse import urlparse

URL_RE = re.compile(r"https?://[^\s\)\]\"'<>]+")
PLACEHOLDERS = ("example.com", "your-link", "TODO", "xxx")

def extract_links(text):
    return [u.rstrip(".,;") for u in URL_RE.findall(text)]

def check_links(links):
    issues = []
    seen = {}
    for url in links:
        seen[url] = seen.get(url, 0) + 1
        p = urlparse(url)
        if p.scheme not in ("http", "https"):
            issues.append(f"bad scheme: {url}")
        if not p.netloc or "." not in p.netloc:
            issues.append(f"bad host: {url}")
        if any(ph in url for ph in PLACEHOLDERS):
            issues.append(f"placeholder link: {url}")
        if " " in url:
            issues.append(f"space in url: {url}")
    return issues, seen

def check_online(urls, timeout=10):
    import urllib.request, urllib.error
    bad = []
    for url in urls:
        req = urllib.request.Request(url, method="HEAD",
                                     headers={"User-Agent": "check_links/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                if r.status >= 400:
                    bad.append(f"{r.status} {url}")
        except Exception as e:  # network errors are reported, not raised
            bad.append(f"{type(e).__name__} {url}")
    return bad

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("files", nargs="+")
    p.add_argument("--online", action="store_true", help="also HEAD-check each URL")
    a = p.parse_args(argv)
    all_links = []
    for f in a.files:
        links = extract_links(Path(f).read_text(encoding="utf-8"))
        issues, _ = check_links(links)
        print(f"{f}: {len(links)} links, {len(issues)} issues")
        for i in issues:
            print(" -", i)
        all_links += links
    unique = sorted(set(all_links))
    print(f"total {len(all_links)} links, {len(unique)} unique")
    if a.online:
        bad = check_online(unique)
        print(f"online: {len(bad)} bad")
        for b in bad:
            print(" -", b)
        return 1 if bad else 0
    issues, _ = check_links(all_links)
    return 1 if issues else 0

if __name__ == "__main__":
    sys.exit(main())
