#!/usr/bin/env python3
"""Draw all the artwork for the Ice TIR face (needs Pillow and the Ubuntu font)."""
import glob
import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "assets" / "gtr-4" / "images"
ARROWS = HERE.parent.parent / "assets" / "gtr-4" / "watchdrip"
S = 3
OFF = (58, 60, 64)


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


# light, dark, panel, side band; in the order the colour tap cycles through.
# Keep the count and light colours in step with THEMES in watchface/ice/index.js.
THEMES = [
    ("9fe0d4", "2f8078", "0c1a1c", "112c2c"),  # teal
    ("bcd9f5", "46719f", "0d1624", "172942"),  # ice blue
    ("eef0f2", "7f878f", "12161c", "23272d"),  # silver
    ("c9dcb8", "5f8560", "111a16", "1f2d22"),  # sage
    ("f2c4bc", "9c5a5a", "1a131a", "33222a"),  # rose
    ("f0c890", "a8702c", "101826", "3a2a18"),  # gold
]

fonts = glob.glob("/usr/share/fonts/**/Ubuntu[[]*.ttf", recursive=True)
if not fonts:
    raise SystemExit("Ubuntu font not found")

def font(size):
    f = ImageFont.truetype(fonts[0], size * S)
    f.set_variation_by_name("Medium")
    return f

def canvas(w, h):
    return Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))

def save(im, name):
    path = OUT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    im.resize((im.width // S, im.height // S), Image.LANCZOS).save(path)

def P(points):
    return [(x * S, y * S) for x, y in points]

def blend(a, b, t):
    return tuple(int(x + (y - x) * t) for x, y in zip(a, b))

def glyphs(folder, size, top, bottom=None, chars="0123456789", names=None):
    """Equal-sized images on one baseline, with an optional top-to-bottom fade."""
    f = font(size)
    boxes = [f.getbbox(c, anchor="ls") for c in "0123456789"]
    up, down = -min(b[1] for b in boxes), max(b[3] for b in boxes)
    width = max(f.getlength(c) for c in "0123456789")
    h = -(-(up + down) // S) + 2
    for i, c in enumerate(chars):
        w = -(-int(width if c.isdigit() else f.getlength(c)) // S) + 2
        mask = Image.new("L", (w * S, h * S), 0)
        ImageDraw.Draw(mask).text((w * S / 2, S + up), c, font=f, fill=255, anchor="ms")
        fill = Image.new("RGB", mask.size, top)
        if bottom:
            draw = ImageDraw.Draw(fill)
            for y in range(mask.height):
                t = y / mask.height
                draw.line([(0, y), (mask.width, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(top, bottom)))
        fill = fill.convert("RGBA")
        fill.putalpha(mask)
        save(fill, f"{folder}/{names[i] if names else c}.png")
    return h

def segments(draw, cx, cy, r, width, start, step, count, lit, colour):
    for i in range(count):
        a = start + i * step
        c = colour(i / count) if i < lit else OFF
        draw.arc([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S],
                 a - 90, a - 90 + abs(step) * 0.68, fill=c + (255,), width=width * S)

# Clear old artwork, keeping the thumbnail, which this script does not draw.
thumbnail = OUT / "preview.png"
kept = thumbnail.read_bytes() if thumbnail.exists() else None
shutil.rmtree(OUT, ignore_errors=True)
if kept:
    OUT.mkdir(parents=True)
    thumbnail.write_bytes(kept)

white = (255, 255, 255)
digits = [str(i) for i in range(10)]


def gauge(folder, y, start, step, colour):
    for level in range(25):
        full = canvas(466, 466)
        segments(ImageDraw.Draw(full), 233, 233, 232, 22, start, step, 24, level, colour)
        save(full.crop((50 * S, y * S, 416 * S, (y + 95) * S)), f"{folder}/{level}.png")


for n, colours in enumerate(THEMES):
    light, dark, panel, band = map(rgb, colours)
    mix = lambda t: blend(light, dark, t)
    theme = f"t{n}"

    # Static background: side bands, angled centre panel, dial faces, icons.
    bg = Image.new("RGBA", (466 * S, 466 * S), (0, 0, 0, 255))
    d = ImageDraw.Draw(bg)
    d.rectangle(P([(0, 168), (466, 298)]), fill=band)
    d.polygon(P([(70, 40), (396, 40), (342, 135), (342, 335), (396, 426), (70, 426), (124, 335), (124, 135)]), fill=panel)
    for cx in (62, 404):
        d.ellipse(P([(cx - 55, 178), (cx + 55, 288)]), fill=(8, 10, 14))
    # Ring round the date, travelled by the seconds marker.
    segments(d, 404, 233, 53, 9, 0, 10, 36, 36, lambda t: blend(dark, (0, 0, 0), 0.4))
    d.text((62 * S, 256 * S), "TIR", font=font(20), fill=light, anchor="mm")
    d.rounded_rectangle(P([(54, 356), (92, 370)]), 7 * S, fill=mix(0.4))
    d.polygon(P([(56, 357), (60, 344), (72, 348), (82, 357)]), fill=mix(0.4))
    for cx in (387, 401):
        d.ellipse(P([(cx - 9, 345), (cx + 9, 363)]), fill=mix(0.4))
    d.polygon(P([(379, 357), (409, 357), (394, 374)]), fill=mix(0.4))
    save(bg, f"{theme}/background.png")

    # Watch battery along the top, time in range round the left dial.
    gauge(f"{theme}/watch", 0, -48, 4, lambda t: mix(1 - t))
    for level in range(19):
        ring = canvas(112, 112)
        segments(ImageDraw.Draw(ring), 56, 56, 53, 9, 0, 20, 18, level, lambda t: mix(1 - t))
        save(ring, f"{theme}/tir/{level}.png")

    glyphs(f"{theme}/minute", 84, light, dark)
    glyphs(f"{theme}/minute_aod", 84, dark)
    glyphs(f"{theme}/small", 36, light)
    glyphs(f"{theme}/pct", 30, light, chars=digits + ["%"], names=digits + ["percent"])

# The same in every colour.
gauge("phone", 371, 228 - 2.72, -4, lambda t: (60, 120, 200))

# Seconds marker, turned by the watch round its bottom point.
hand = canvas(12, 59)
ImageDraw.Draw(hand).ellipse(P([(1, 1), (11, 11)]), fill=white + (255,))
save(hand, "second.png")

for folder, size, colour in (("bg", 76, white), ("bg_low", 76, (222, 110, 118)),
                             ("bg_high", 76, (224, 176, 104)), ("bg_aod", 76, (170, 170, 170))):
    glyphs(folder, size, colour, chars=digits + ["."], names=digits + ["dot"])
glyphs("hour", 84, (236, 238, 240), (130, 136, 142))
glyphs("colon", 76, (170, 174, 180), chars=":", names=["colon"])
glyphs("hour_aod", 84, (150, 150, 150))

shutil.copytree(ARROWS / "arrows", OUT.parent / "watchdrip" / "arrows", dirs_exist_ok=True)
shutil.copytree(ARROWS / "arrowsAOD", OUT.parent / "watchdrip" / "arrowsAOD", dirs_exist_ok=True)
print("art written")
