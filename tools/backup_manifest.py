#!/usr/bin/env python3
"""Checksum manifest for a backup folder (free tool).

Record size + SHA-256 for every file under a folder, then verify a
copy against that manifest so a backup is proven, not hoped for.

Usage:
    python3 tools/backup_manifest.py create videos/ -o manifest.json
    python3 tools/backup_manifest.py verify manifest.json --root /backup/videos
"""
import argparse
import hashlib
import json
import os
import sys


def file_sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def build_manifest(root):
    """Return {relative_path: {size, sha256}} for files under root."""
    entries = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        for name in sorted(filenames):
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, root)
            entries[rel] = {"size": os.path.getsize(full),
                            "sha256": file_sha256(full)}
    return entries


def verify_manifest(entries, root):
    """Return list of problem strings; empty means the copy is intact."""
    problems = []
    for rel, meta in sorted(entries.items()):
        full = os.path.join(root, rel)
        if not os.path.isfile(full):
            problems.append(f"MISSING {rel}")
        elif os.path.getsize(full) != meta["size"]:
            problems.append(f"CHANGED {rel} (size differs)")
        elif file_sha256(full) != meta["sha256"]:
            problems.append(f"CHANGED {rel} (checksum differs)")
    return problems


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("create")
    c.add_argument("root")
    c.add_argument("-o", "--out", default="manifest.json")
    v = sub.add_parser("verify")
    v.add_argument("manifest")
    v.add_argument("--root", required=True)
    args = ap.parse_args(argv)
    if args.cmd == "create":
        entries = build_manifest(args.root)
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(entries, f, ensure_ascii=False, indent=1, sort_keys=True)
        print(f"{len(entries)} files -> {args.out}")
        return 0
    with open(args.manifest, encoding="utf-8") as f:
        entries = json.load(f)
    problems = verify_manifest(entries, args.root)
    for p in problems:
        print(p)
    if problems:
        print(f"{len(problems)} problem(s); backup NOT verified")
        return 1
    print(f"OK: {len(entries)} files verified under {args.root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
