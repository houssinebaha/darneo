#!/usr/bin/env python3
"""
Remplace le logo DARNEO par la nouvelle image « DarNeo » (icône maison).

- Recadre le logo (supprime les marges blanches + watermark « HIGGSFIELD AI »)
- Écrit les variantes : logo-darneo.png, logo.png, favicon.png
- Préserve la transparence si dispo ; sinon fond transparent construit depuis le blanc
"""
from __future__ import annotations

import os
from pathlib import Path

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(
    "/Users/apple/.cursor/projects/Users-apple-Desktop-DAR-NEO/assets/"
    "b19cbdc4-a8e6-46af-a591-b02e4263ba68-8e667efe-8225-45bf-aede-b53d68d0fac4.png"
)

WATERMARK_FRACTION_H = 0.09


def white_to_alpha(img: Image.Image, threshold: int = 240) -> Image.Image:
    img = img.convert("RGBA")
    datas = img.getdata()
    new = []
    for r, g, b, a in datas:
        if r >= threshold and g >= threshold and b >= threshold:
            new.append((r, g, b, 0))
        else:
            new.append((r, g, b, a))
    img.putdata(new)
    return img


def trim_to_content(img: Image.Image) -> Image.Image:
    """Crop transparent / white margins tight to the logo."""
    alpha = img.split()[-1]
    bbox = alpha.getbbox()
    if not bbox:
        bg = Image.new("RGB", img.size, (255, 255, 255))
        diff = ImageChops.difference(img.convert("RGB"), bg)
        bbox = diff.getbbox()
    if bbox:
        img = img.crop(bbox)
    return img


def main() -> None:
    img = Image.open(SRC)
    w, h = img.size
    cropped = img.crop((0, 0, w, int(h * (1 - WATERMARK_FRACTION_H))))
    transparent = white_to_alpha(cropped)
    trimmed = trim_to_content(transparent)

    out_logo = ROOT / "logo-darneo.png"
    out_logo_short = ROOT / "logo.png"
    out_favicon = ROOT / "favicon.png"

    if out_logo.exists():
        backup = ROOT / "logo-darneo.pre-dar-neo-backup.png"
        if not backup.exists():
            out_logo.replace(backup)
        else:
            out_logo.unlink(missing_ok=True)

    trimmed.save(out_logo, format="PNG", optimize=True)

    max_w = 1024
    if trimmed.width > max_w:
        scale = max_w / trimmed.width
        small = trimmed.resize((max_w, int(trimmed.height * scale)), Image.LANCZOS)
        small.save(out_logo_short, format="PNG", optimize=True)
    else:
        trimmed.save(out_logo_short, format="PNG", optimize=True)

    side = max(trimmed.size)
    square = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    square.paste(trimmed, ((side - trimmed.width) // 2, (side - trimmed.height) // 2), trimmed)
    fav = square.resize((512, 512), Image.LANCZOS)
    fav.save(out_favicon, format="PNG", optimize=True)

    print("Nouveaux logos écrits :")
    for p in (out_logo, out_logo_short, out_favicon):
        print(" ", p.relative_to(ROOT), p.stat().st_size, "octets")


if __name__ == "__main__":
    main()
