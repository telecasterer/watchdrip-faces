"""Draw the faces' thumbnails and the pictures in docs/ from the watchface code.

Run by tools/draw-faces.sh after it has assembled each face in build/.
"""
import json, math, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parents[2]
NAMES = ("chrono", "glass", "aura", "curves", "dial")
SAMPLE = {"data.STEP": "6214", "data.HEART": "68", "data.BATTERY": "72", "data.WEATHER_CURRENT": "16"}
F = "/usr/share/fonts/truetype/ubuntu/Ubuntu[wdth,wght].ttf"
S = 3  # drawn three times over, then reduced
GAP = 10


def draw(name):
    A = REPO / "build" / name / "assets" / "gtr-4"
    shown = subprocess.run(["node", str(REPO / "tools" / "draw" / "run.mjs"), str(A.parents[1]), name],
                           capture_output=True, text=True, check=True, timeout=60).stdout
    widgets = json.loads(shown)

    def img(p):
        return Image.open(A / p).convert("RGBA")

    def hexc(c):
        return "#%06x" % c

    im = Image.new("RGBA", (466 * S, 466 * S), (0, 0, 0, 255)); d = ImageDraw.Draw(im)
    def put(src, x, y):
        im.alpha_composite(src.resize((src.width * S, src.height * S), Image.LANCZOS), (int(x) * S, int(y) * S))
    def row(chars, x, y, space=0):
        for c in chars:
            g = img(c); put(g, x, y); x += g.width + space
    for w in widgets:
        t = w["type"]; x, y = w.get("x", 0), w.get("y", 0)
        if t == "IMG" and "src" in w: put(img(w["src"]), x, y)
        elif t == "FILL_RECT":
            r = min(w.get("radius", 0), min(w["w"], w["h"]) // 2)
            d.rounded_rectangle([x * S, y * S, (x + w["w"]) * S - 1, (y + w["h"]) * S - 1], r * S, fill=hexc(w["color"]))
        elif t == "TEXT" and w.get("text"):
            f = ImageFont.truetype(F, w["text_size"] * S); f.set_variation_by_name("Medium")
            left = w.get("align_h") == "align.LEFT"
            d.text(((x + (0 if left else w["w"] / 2)) * S, (y + w["h"] / 2) * S), w["text"], font=f, fill=hexc(w["color"]), anchor="lm" if left else "mm")
        elif t == "ARC_PROGRESS":
            level = w.get("level", {"data.BATTERY": 72, "data.STEP": 62, "data.HEART": 45}.get(w.get("data"), 0))
            a0, a1 = w["start_angle"], w["start_angle"] + (w["end_angle"] - w["start_angle"]) * level / 100
            if level <= 0: continue
            r, lw, cx, cy = w["radius"], w["line_width"], w["center_x"], w["center_y"]
            d.arc([(cx - r - lw / 2) * S, (cy - r - lw / 2) * S, (cx + r + lw / 2) * S, (cy + r + lw / 2) * S], min(a0, a1) - 90, max(a0, a1) - 90, fill=hexc(w["color"]), width=int(lw * S))
            for a in (a0, a1):
                px_, py = cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a))
                d.ellipse([(px_ - lw / 2) * S, (py - lw / 2) * S, (px_ + lw / 2) * S, (py + lw / 2) * S], fill=hexc(w["color"]))
        elif t == "TEXT_IMG":
            text = str(w["text"]) if "text" in w else SAMPLE[w["data"]]
            chars = [w["negative_image"] if c == "-" else w["dot_image"] if c == "." else w["font_array"][int(c)] for c in text]
            if "unit_en" in w: chars.append(w["unit_en"])
            width = sum(img(c).width for c in chars)
            row(chars, x + (w["w"] - width) // 2, y)
        elif t == "IMG_TIME":
            row([w["hour_array"][c] for c in (1, 5)], w["hour_startX"], w["hour_startY"])
            row([w["minute_array"][c] for c in (3, 9)], w["minute_startX"], w["minute_startY"])
        elif t == "IMG_LEVEL": put(img(w["image_array"][1]), x, y)
        elif t == "TIME_POINTER":
            hand = Image.new("RGBA", (466 * S, 466 * S)); src = img(w["second_path"])
            hand.alpha_composite(src.resize((src.width * S, src.height * S)), ((w["second_centerX"] - w["second_posX"]) * S, (w["second_centerY"] - w["second_posY"]) * S))
            im.alpha_composite(hand.rotate(-128, center=(w["second_centerX"] * S, w["second_centerY"] * S), resample=Image.BICUBIC))
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).ellipse([0, 0, im.width - 1, im.height - 1], fill=255)
    face = im.resize((466, 466), Image.LANCZOS)
    face.putalpha(mask.resize((466, 466), Image.LANCZOS))
    return face


faces = [draw(n) for n in NAMES]
(REPO / "docs" / "img").mkdir(exist_ok=True)
for name, face in zip(NAMES, faces):
    face.save(REPO / "docs" / "img" / f"{name}.png")
for name, face in zip(NAMES, faces):
    face.resize((314, 314), Image.LANCZOS).save(
        REPO / "variants" / name / "assets" / "gtr-4" / "images" / "preview.png")
# three across, the rest centred underneath
CELL, ACROSS = 466 + GAP, 3
rows = [faces[i:i + ACROSS] for i in range(0, len(faces), ACROSS)]
sheet = Image.new("RGBA", (ACROSS * CELL + GAP, len(rows) * CELL + GAP), (62, 62, 66, 255))
for y, row in enumerate(rows):
    left = GAP + (ACROSS - len(row)) * CELL // 2
    for x, face in enumerate(row):
        sheet.alpha_composite(face, (left + x * CELL, GAP + y * CELL))
sheet.convert("RGB").save(REPO / "docs" / "faces.png")
print("drew", ", ".join(NAMES), "and docs/faces.png")
