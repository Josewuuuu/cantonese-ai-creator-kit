#!/usr/bin/env python3
"""Rename a series of files to a clean numbered pattern.｜系列檔案批量改名

Creators end up with folders like:
    final.mp4, final2.mp4, NEW-final (1).mp4, book7.mp4, book10.mp4

This tool renames them to:
    book07.mp4, book08.mp4, book09.mp4, ... (sorted, zero-padded)

Dry-run by default: it prints the plan and changes nothing until you
pass --apply. It never overwrites an existing file.

Usage:
    python3 rename_series.py ./videos --prefix book --ext mp4
    python3 rename_series.py ./videos --prefix book --ext mp4 --apply
    python3 rename_series.py ./imgs --prefix scene --start 0 --pad 2 --apply
"""

import argparse
import os
import sys


def plan_renames(folder, prefix, ext, start=1, pad=2):
    """Return [(old_path, new_path), ...] for files matching ext, sorted."""
    ext = ext.lower().lstrip(".")
    names = sorted(
        n for n in os.listdir(folder)
        if n.lower().endswith("." + ext)
        and os.path.isfile(os.path.join(folder, n))
    )
    plan = []
    for i, name in enumerate(names):
        new_name = f"{prefix}{start + i:0{pad}d}.{ext}"
        plan.append((os.path.join(folder, name),
                     os.path.join(folder, new_name)))
    return plan


def apply_plan(plan):
    """Rename via temp names so swaps never overwrite. Returns count."""
    # Refuse if a target exists outside the plan itself.
    sources = {os.path.abspath(o) for o, _ in plan}
    for _, new in plan:
        if os.path.exists(new) and os.path.abspath(new) not in sources:
            raise FileExistsError(f"refusing to overwrite: {new}")
    temps = []
    for old, new in plan:
        if os.path.abspath(old) == os.path.abspath(new):
            continue
        tmp = old + ".renaming-tmp"
        os.rename(old, tmp)
        temps.append((tmp, new))
    for tmp, new in temps:
        os.rename(tmp, new)
    return len(temps)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("folder")
    ap.add_argument("--prefix", default="file")
    ap.add_argument("--ext", required=True, help="extension, e.g. mp4")
    ap.add_argument("--start", type=int, default=1)
    ap.add_argument("--pad", type=int, default=2)
    ap.add_argument("--apply", action="store_true",
                    help="actually rename (default is dry-run)")
    args = ap.parse_args(argv)

    if not os.path.isdir(args.folder):
        print(f"not a folder: {args.folder}", file=sys.stderr)
        return 2
    plan = plan_renames(args.folder, args.prefix, args.ext,
                        args.start, args.pad)
    if not plan:
        print("no matching files")
        return 0
    for old, new in plan:
        print(f"{os.path.basename(old)}  ->  {os.path.basename(new)}")
    if not args.apply:
        print(f"\nDry run: {len(plan)} file(s). Re-run with --apply to rename.")
        return 0
    n = apply_plan(plan)
    print(f"\nRenamed {n} file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
