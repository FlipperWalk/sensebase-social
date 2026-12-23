#!/usr/bin/env python3
"""Make a render copy of a company logo with its empty margins trimmed, so it fills the cover badge.

Official logo files often sit on a wide transparent canvas (NVIDIA's SVG is 2560x1440 with the mark in the
middle), which makes the logo look tiny inside the round white badge. This script trims that empty space and
writes a PNG copy for rendering. The file in logos/ is never changed: it stays exactly as downloaded.

Usage:
    python3 tools/logo_fit.py logos/NVDA.svg /path/to/work_dir
Prints the path of the trimmed PNG, to use as the cover badge "src".

Needs Pillow, and cairosvg for SVG files (pip install cairosvg).
"""
import io
import sys
from pathlib import Path

from PIL import Image

RASTER_WIDTH = 2400   # SVGs are rasterized this wide before trimming; the badge is ~300 px, so this is plenty
MARGIN = 0.03         # keep a 3% breathing margin around the trimmed mark
OUT_MAX = 1200        # longest side of the output PNG


def load(path: Path) -> Image.Image:
    if path.suffix.lower() == ".svg":
        import cairosvg
        png = cairosvg.svg2png(url=str(path), output_width=RASTER_WIDTH)
        return Image.open(io.BytesIO(png)).convert("RGBA")
    return Image.open(path).convert("RGBA")


def content_box(img: Image.Image):
    alpha = img.getchannel("A")
    if alpha.getextrema()[0] < 250:                       # has transparency: trim transparent margins
        mask = alpha.point(lambda a: 255 if a > 8 else 0)
    else:                                                 # opaque file: trim near-white margins
        gray = img.convert("L")
        mask = gray.point(lambda v: 255 if v < 245 else 0)
    return mask.getbbox()


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
    img = load(src)
    box = content_box(img)
    if not box:
        sys.exit(f"{src}: no visible content found")
    x0, y0, x1, y1 = box
    pad = int(max(x1 - x0, y1 - y0) * MARGIN)
    x0, y0 = max(0, x0 - pad), max(0, y0 - pad)
    x1, y1 = min(img.width, x1 + pad), min(img.height, y1 + pad)
    out = img.crop((x0, y0, x1, y1))
    out.thumbnail((OUT_MAX, OUT_MAX), Image.LANCZOS)
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / f"{src.stem}_badge.png"
    out.save(dest)
    print(dest)


if __name__ == "__main__":
    main()
