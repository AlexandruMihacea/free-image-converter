#!/usr/bin/env python3
"""
Generează icon.icns pentru aplicația macOS (folosit de PyInstaller).
Rulează: python3 make_icon.py
"""
import os
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

SCRIPT_DIR = Path(__file__).resolve().parent
ICONSET_DIR = SCRIPT_DIR / "icon.iconset"
ICNS_PATH = SCRIPT_DIR / "icon.icns"

# Dimensiuni pentru .icns (nume fișier -> (lățime, înălțime))
ICON_SIZES = [
    ("icon_16x16.png", 16),
    ("icon_16x16@2x.png", 32),
    ("icon_32x32.png", 32),
    ("icon_32x32@2x.png", 64),
    ("icon_128x128.png", 128),
    ("icon_128x128@2x.png", 256),
    ("icon_256x256.png", 256),
    ("icon_256x256@2x.png", 512),
    ("icon_512x512.png", 512),
    ("icon_512x512@2x.png", 1024),
]


def draw_icon(size: int) -> Image.Image:
    """Desenează o iconiță simplă: imagine (dreptunghi) cu săgeată de conversie."""
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    margin = max(2, size // 16)
    r = margin
    R = size - margin
    # Fundal rotunjit (albastru)
    d.rounded_rectangle([r, r, R, R], radius=size // 6, fill=(66, 133, 244), outline=(50, 100, 200), width=max(1, size // 64))
    # Dreptunghi interior = "imagine" (alb)
    inner_m = size // 5
    d.rounded_rectangle([inner_m, inner_m, size - inner_m, size - inner_m], radius=size // 20, fill=(255, 255, 255), outline=(200, 220, 255))
    # Mici dreptunghiuri = "format" (gri)
    w, h = max(2, size // 20), max(2, size // 12)
    d.rectangle([size // 4, size // 3, size // 4 + w, size // 3 + h], fill=(180, 190, 210))
    d.rectangle([size - size // 4 - w, size - size // 3 - h, size - size // 4, size - size // 3], fill=(180, 190, 210))
    return img


def main():
    ICONSET_DIR.mkdir(exist_ok=True)
    for name, size in ICON_SIZES:
        path = ICONSET_DIR / name
        draw_icon(size).save(path, "PNG")
    # Generează .icns cu iconutil (doar pe macOS)
    if sys.platform == "darwin":
        if ICNS_PATH.exists():
            ICNS_PATH.unlink()
        r = subprocess.run(
            ["iconutil", "-c", "icns", str(ICONSET_DIR), "-o", str(ICNS_PATH)],
            cwd=SCRIPT_DIR,
            capture_output=True,
            text=True,
        )
        if r.returncode != 0:
            print("iconutil eroare:", r.stderr or r.stdout, file=sys.stderr)
            sys.exit(1)
        print("Creat:", ICNS_PATH)
    else:
        # Pe Windows/Linux doar generăm PNG-urile; .icns nu e necesar
        print("Icon PNG-uri în", ICONSET_DIR, "(macOS: rulează iconutil pentru .icns)")


if __name__ == "__main__":
    main()
