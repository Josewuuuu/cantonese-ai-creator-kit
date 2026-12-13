#!/usr/bin/env python3
"""Build a contact sheet (grid of thumbnails) from images or video frames.

Use it to verify a set of scene images or extracted frames at a glance:
same face, same hair, right order, no duplicates. The grid layout maths
is standard-library only; drawing the sheet uses Pillow if installed.

Examples:
    python3 tools/make_contact_sheet.py frames/ --cols 5 --out sheet.png
    python3 tools/make_contact_sheet.py a.png b.png c.png --thumb 320
"""
import argparse, math, sys
from pathlib import Path

IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif"}


def collect_images(paths):
    """Expand files/directories into a sorted list of image paths."""
    images = []
    for p in paths:
        p = Path(p)
        if p.is_dir():
            images += sorted(f for f in p.iterdir()
                               if f.suffix.lower() in IMAGE_SUFFIXES)
        elif p.suffix.lower() in IMAGE_SUFFIXES:
            images.append(p)
    return images


def grid_layout(count, cols):
    """Return (cols, rows) for `count` thumbnails; cols clamped to count."""
    if count <= 0:
        return (0, 0)
    cols = max(1, min(cols, count))
    return (cols, math.ceil(count / cols))


def sheet_size(count, cols, thumb_w, thumb_h, gap):
    """Pixel size of the sheet for the given grid and thumbnail box."""
    cols, rows = grid_layout(count, cols)
    if rows == 0:
        return (0, 0)
    return (cols * thumb_w + (cols + 1) * gap,
            rows * thumb_h + (rows + 1) * gap)


def make_sheet(images, out, cols=5, thumb=320, gap=8, bg=(24, 24, 32)):
    """Draw thumbnails (aspect preserved, centred) onto one image."""
    try:
        from PIL import Image
    except ImportError:
        raise SystemExit("Pillow is needed to draw the sheet: "
                         "pip install Pillow")
    thumb_h = thumb  # square cells; letterboxing keeps aspect honest
    width, height = sheet_size(len(images), cols, thumb, thumb_h, gap)
    sheet = Image.new("RGB", (width, height), bg)
    cols, _ = grid_layout(len(images), cols)
    for i, path in enumerate(images):
        with Image.open(path) as im:
            im = im.convert("RGB")
            im.thumbnail((thumb, thumb_h))
            x = gap + (i % cols) * (thumb + gap) + (thumb - im.width) // 2
            y = gap + (i // cols) * (thumb_h + gap) + (thumb_h - im.height) // 2
            sheet.paste(im, (x, y))
    sheet.save(out)
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("paths", nargs="+", help="image files or folders")
    p.add_argument("--cols", type=int, default=5)
    p.add_argument("--thumb", type=int, default=320,
                   help="thumbnail cell size in px (square)")
    p.add_argument("--gap", type=int, default=8)
    p.add_argument("--out", default="contact-sheet.png")
    a = p.parse_args(argv)
    images = collect_images(a.paths)
    if not images:
        print("no images found", file=sys.stderr)
        return 1
    make_sheet(images, a.out, cols=a.cols, thumb=a.thumb, gap=a.gap)
    cols, rows = grid_layout(len(images), a.cols)
    print(f"{len(images)} images, {cols}x{rows} grid -> {a.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
