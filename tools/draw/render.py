import os
"""Draw the faces' thumbnails and the pictures in docs/ from the watchface code.

Run by tools/draw-faces.sh after it has assembled each face in build/.
"""
import json, math, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parents[2]
NAMES = ("chrono", "glass", "aura", "curves", "dial", "winter")
THEMES = {"winter": 5}  # skies; the others have six colours
SAMPLE = {"data.STEP": "6214", "data.HEART": "68", "data.BATTERY": "72", "data.WEATHER_CURRENT": "16"}
F = "/usr/share/fonts/truetype/ubuntu/Ubuntu[wdth,wght].ttf"
S = 3  # drawn three times over, then reduced
GAP = 10


def draw(name, theme=0, trend=None):
    A = REPO / "build" / name / "assets" / "gtr-4"
    shown = subprocess.run(["node", str(REPO / "tools" / "draw" / "run.mjs"), str(A.parents[1]), name, str(theme)],
                           capture_output=True, text=True, check=True, timeout=60,
                           env={**os.environ, **({"TREND": trend} if trend else {})}).stdout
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
        elif t == "IMG_LEVEL":
            frames = w["image_array"]  # a battery picture shows the sample level; the weather icon, the second
            put(img(frames[min(len(frames) - 1, int(int(SAMPLE["data.BATTERY"]) * len(frames) / 100))] if w.get("data") == "data.BATTERY" else frames[1]), x, y)
        elif t == "TIME_POINTER":
            hand = Image.new("RGBA", (466 * S, 466 * S)); src = img(w["second_path"])
            hand.alpha_composite(src.resize((src.width * S, src.height * S)), ((w["second_centerX"] - w["second_posX"]) * S, (w["second_centerY"] - w["second_posY"]) * S))
            im.alpha_composite(hand.rotate(-128, center=(w["second_centerX"] * S, w["second_centerY"] * S), resample=Image.BICUBIC))
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).ellipse([0, 0, im.width - 1, im.height - 1], fill=255)
    face = im.resize((466, 466), Image.LANCZOS)
    face.putalpha(mask.resize((466, 466), Image.LANCZOS))
    return face


# Where a tap changes the colour theme: the centre of the time-in-range ring or text.
TAP = {"chrono": (233, 386), "glass": (233, 394), "aura": (233, 47), "curves": (233, 392), "dial": (233, 350)}
_hand = None


def with_hand(face, name, size=50):
    """A copy of the face with a pointing hand and a tap ring where the colour theme is changed."""
    global _hand
    if _hand is None:
        emoji = Image.new("RGBA", (136, 128), (0, 0, 0, 0))
        ImageDraw.Draw(emoji).text((0, 0), "\U0001F446", font=ImageFont.truetype(
            "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109), embedded_color=True)
        _hand = emoji.crop(emoji.getbbox())
    x, y = TAP[name]
    out = face.copy()
    ring = Image.new("RGBA", out.size, (0, 0, 0, 0))
    ImageDraw.Draw(ring).ellipse([x - 20, y - 20, x + 20, y + 20], outline=(255, 255, 255, 200), width=3)
    out.alpha_composite(ring)
    h = _hand.resize((size, round(size * _hand.height / _hand.width)), Image.LANCZOS)
    # tilt it so that it points up and to the left, like a finger coming in from the lower right
    pad = Image.new("RGBA", (h.width * 2, h.height * 2), (0, 0, 0, 0)); pad.alpha_composite(h, (h.width // 2, h.height // 2))
    pad = pad.rotate(25, resample=Image.BICUBIC, center=(pad.width / 2, pad.height / 2))
    pad.putalpha(pad.getchannel("A").point(lambda a: a * 85 // 100))
    # fingertip of the rotated hand
    fx, fy = pad.width / 2 - 0.3 * h.width * 0.0 - 0.17 * h.width, pad.height / 2 - h.height / 2 + 0.02 * h.height
    out.alpha_composite(pad, (round(x - fx), round(y - fy)))
    return out


def sheet_of(faces):
    CELL, ACROSS = 466 + GAP, 3
    rows = [faces[i:i + ACROSS] for i in range(0, len(faces), ACROSS)]
    sheet = Image.new("RGBA", (ACROSS * CELL + GAP, len(rows) * CELL + GAP), (62, 62, 66, 255))
    for y, row in enumerate(rows):
        left = GAP + (ACROSS - len(row)) * CELL // 2
        for x, face in enumerate(row):
            sheet.alpha_composite(face, (left + x * CELL, GAP + y * CELL))
    return sheet.convert("RGB")


def make_gifs(themes=6, size=480, ms=1500):
    """One GIF per face cycling through the colour themes, plus one of all five together."""
    def frames(f):
        return [f(t).resize((size, size), Image.LANCZOS) for t in range(themes)]
    def save(path, fr):
        # flatten on black and share nothing between frames; pixels outside the round face
        # (alpha under half) become the one transparent colour, so the corners show the page
        out = []
        for im in fr:
            bg = Image.new("RGB", im.size, (0, 0, 0)); bg.paste(im, mask=im.getchannel("A"))
            q = bg.quantize(255, dither=Image.Dither.NONE)
            outside = im.getchannel("A").point(lambda a: 255 if a < 128 else 0)
            pal = q.getpalette()[:765]; q.putpalette(pal + [0] * (768 - len(pal)))
            q.paste(255, mask=outside)
            out.append(q)
        out[0].save(path, save_all=True, append_images=out[1:], duration=ms, loop=0,
                    transparency=255, disposal=2, optimize=False)
    for n in NAMES:
        count = THEMES.get(n, themes)
        # the colour is changed by tapping, except on Winter, whose sky follows the time
        shot = lambda t, n=n: with_hand(draw(n, t), n) if n in TAP else draw(n, t)
        shots = [draw(n, t, "FortyFiveDown") if n == "winter" else shot(t) for t in range(count)]
        if n == "winter":  # then the skier's poses, in the daytime sky
            shots += [draw(n, 2, trend) for trend in ("Flat", "FortyFiveUp", "DoubleUp", "FortyFiveDown", "DoubleDown", "None")]
        save(REPO / "docs" / "img" / f"{n}-themes.gif", [f.resize((size, size), Image.LANCZOS) for f in shots])
    allf = [[(with_hand(draw(n, t % THEMES.get(n, themes)), n) if n in TAP else draw(n, t % THEMES.get(n, themes))) for n in NAMES] for t in range(themes)]
    sheets = [sheet_of(a).resize((960, 640 if False else int(960 * sheet_of(a).height / sheet_of(a).width)), Image.LANCZOS) for a in allf]
    sheets = [s.convert("RGBA") for s in sheets]
    for s in sheets: s.putalpha(255)
    save(REPO / "docs" / "faces-themes.gif", sheets)


faces = [draw(n, 2 if n == "winter" else 0) for n in NAMES]  # Winter: the daytime sky
(REPO / "docs" / "img").mkdir(exist_ok=True)
for name, face in zip(NAMES, faces):
    face.save(REPO / "docs" / "img" / f"{name}.png")
for name, face in zip(NAMES, faces):
    face.resize((314, 314), Image.LANCZOS).save(
        REPO / "variants" / name / "assets" / "gtr-4" / "images" / "preview.png")
# three across, the rest centred underneath
sheet_of(faces).save(REPO / "docs" / "faces.png")
make_gifs()
print("drew", ", ".join(NAMES), "docs/faces.png and the theme GIFs")
