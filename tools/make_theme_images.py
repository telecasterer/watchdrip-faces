#!/usr/bin/env python3
"""Make tinted copies of the digit images for each accent theme (needs Pillow)."""
from pathlib import Path
from PIL import Image, ImageChops

IMAGES = Path(__file__).resolve().parent.parent / "assets" / "gtr-4" / "images"
THEMES = {"blue": "8fb4d6", "orange": "d8a878", "yellow": "d2c384", "green": "93bf9f"}
SOURCES = ["time_numbers/*.png", "bigNum/sp.png", "days/*.png",
           "status_numbers/*.png", "weather_numbers/*.png"]

for name, colour in THEMES.items():
    rgb = tuple(int(colour[i:i + 2], 16) for i in (0, 2, 4))
    count = 0
    for pattern in SOURCES:
        for source in sorted(IMAGES.glob(pattern)):
            image = Image.open(source).convert("RGBA")
            tinted = ImageChops.multiply(image.convert("RGB"), Image.new("RGB", image.size, rgb))
            tinted.putalpha(image.getchannel("A"))
            target = IMAGES / "theme" / name / source.relative_to(IMAGES)
            target.parent.mkdir(parents=True, exist_ok=True)
            tinted.save(target)
            count += 1
    print(f"{name}: {count} images")
