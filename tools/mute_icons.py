#!/usr/bin/env python3
"""Recolour the corner and centre icons to the muted palette (needs Pillow).

Only the colour changes, so it is safe to run again. Keep the colours in step
with EDITS in watchface/gtr-4/index.js.
"""
from pathlib import Path
from PIL import Image

IMAGES = Path(__file__).resolve().parent.parent / "assets" / "gtr-4" / "images"
ICONS = {"step": "c2ab5e", "cal": "c58f5a", "heart": "c0685f", "pai": "8a86b8",
         "battery": "6fb596", "phoneBattery": "6f8fc0", "tir": "5f9970"}

for folder in ("icons", "icons_l"):
    for name, colour in ICONS.items():
        path = IMAGES / folder / f"{name}.png"
        alpha = Image.open(path).convert("RGBA").getchannel("A")
        image = Image.new("RGBA", alpha.size, "#" + colour)
        image.putalpha(alpha)
        image.save(path)
