"""Draw the faces' thumbnails and the pictures in docs/ from the watchface code.

Run by tools/draw-faces.sh after it has assembled each face in build/.
"""
import functools, json, math, os, re, subprocess, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parents[2]
NAMES = ("chrono", "glass", "aura", "curves", "dial", "radar", "skeleton", "winter")
THEMES = {"winter": 5}  # skies; the others have six colours
SAMPLE = {"data.STEP": "6214", "data.HEART": "68", "data.BATTERY": "72", "data.WEATHER_CURRENT": "16", "data.CAL": "431",
          "data.DISTANCE": "4.35", "data.STRESS": "32", "data.SPO2": "97", "data.PAI_WEEKLY": "84"}
F = "/usr/share/fonts/truetype/ubuntu/Ubuntu[wdth,wght].ttf"
S = 3  # drawn three times over, then reduced
GAP = 10
TARGETS = {466: "gtr-4", 480: "gtr-3-pro", 390: "gts-4", 432: "bip-max"}  # the folder of pictures for each screen
SQUARES = {390: (450, 86, (263, 303)), 432: (514, 106, (294, 350))}  # the rectangular ones: height, corners, thumbnail


@functools.lru_cache(maxsize=None)  # the pictures share many of their frames
def draw(name, theme=0, trend=None, aod=False, graph=None, second=None, screen=466):
    A = REPO / "build" / name / "assets" / TARGETS[screen]
    shown = subprocess.run(["node", str(REPO / "tools" / "draw" / "run.mjs"), str(A.parents[1]), name, str(theme)],
                           capture_output=True, text=True, check=True, timeout=60,
                           env={**os.environ, **({"TREND": trend} if trend else {}), **({"AOD": "1"} if aod else {}), **({"GRAPH": str(graph)} if graph is not None else {}),
                                "SCREEN": str(screen), **({"SECOND": str(second)} if second is not None else {})}).stdout
    widgets = json.loads(shown)

    def img(p):
        return Image.open(A / p).convert("RGBA")

    def hexc(c):
        return "#%06x" % c

    size = (screen, SQUARES[screen][0]) if screen in SQUARES else (screen, screen)
    im = Image.new("RGBA", (size[0] * S, size[1] * S), (0, 0, 0, 255)); d = ImageDraw.Draw(im)
    def put(src, x, y):
        im.alpha_composite(src.resize((src.width * S, src.height * S), Image.LANCZOS), (int(x) * S, int(y) * S))
    def row(chars, x, y, space=0):
        for c in chars:
            g = img(c); put(g, x, y); x += g.width + space
    def turn(src, cx, cy, px_, py_, angle):  # a hand turned about the point (px_, py_) in its picture
        hand = Image.new("RGBA", im.size); g = img(src)
        hand.alpha_composite(g.resize((g.width * S, g.height * S)), ((cx - px_) * S, (cy - py_) * S))
        im.alpha_composite(hand.rotate(-angle, center=((cx + .5) * S, (cy + .5) * S) if (g.width % 2) else (cx * S, cy * S), resample=Image.BICUBIC))
    for w in widgets:
        t = w["type"]; x, y = w.get("x", 0), w.get("y", 0)
        if t == "IMG" and "angle" in w:  # turned about a point, as the radar beam is
            turned = Image.new("RGBA", im.size); src = img(w["src"])
            turned.alpha_composite(src.resize((src.width * S, src.height * S), Image.LANCZOS), (int(w["pos_x"]) * S, int(w["pos_y"]) * S))
            im.alpha_composite(turned.rotate(-w["angle"], center=(w["center_x"] * S, w["center_y"] * S), resample=Image.BICUBIC))
        elif t == "IMG" and "src" in w: put(img(w["src"]), x, y)
        elif t == "FILL_RECT":
            r = min(w.get("radius", 0), min(w["w"], w["h"]) // 2)
            d.rounded_rectangle([x * S, y * S, (x + w["w"]) * S - 1, (y + w["h"]) * S - 1], r * S, fill=hexc(w["color"]))
        elif t == "TEXT" and w.get("text"):
            f = ImageFont.truetype(F, w["text_size"] * S); f.set_variation_by_name("Medium")
            left = w.get("align_h") == "align.LEFT"
            d.text(((x + (0 if left else w["w"] / 2)) * S, (y + w["h"] / 2) * S), w["text"], font=f, fill=hexc(w["color"]), anchor="lm" if left else "mm")
        elif t == "ARC_PROGRESS":
            level = w.get("level", {"data.BATTERY": 72, "data.STEP": 62, "data.HEART": 45, "data.CAL": 54}.get(w.get("data"), 0))
            a0, a1 = w["start_angle"], w["start_angle"] + (w["end_angle"] - w["start_angle"]) * level / 100
            if level <= 0: continue
            r, lw, cx, cy = w["radius"], w["line_width"], w["center_x"], w["center_y"]
            d.arc([(cx - r - lw / 2) * S, (cy - r - lw / 2) * S, (cx + r + lw / 2) * S, (cy + r + lw / 2) * S], min(a0, a1) - 90, max(a0, a1) - 90, fill=hexc(w["color"]), width=int(lw * S))
            for a in (a0, a1):
                px_, py = cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a))
                d.ellipse([(px_ - lw / 2) * S, (py - lw / 2) * S, (px_ + lw / 2) * S, (py + lw / 2) * S], fill=hexc(w["color"]))
        elif t == "TEXT_IMG":
            text = str(w["text"]) if "text" in w else SAMPLE[w["data"]]
            if not text and "invalid_image" in w:  # the watch has no figure
                none = img(w["invalid_image"])
                put(none, x + (w["w"] - none.width) // 2, y)
                continue
            chars = [w["negative_image"] if c == "-" else w["dot_image"] if c == "." else w["font_array"][int(c)] for c in text]
            if "unit_en" in w: chars.append(w["unit_en"])
            width = sum(img(c).width for c in chars)
            row(chars, x + (w["w"] - width) // 2, y)
        elif t == "IMG_TIME" and "second_array" in w:  # seconds in figures
            row([w["second_array"][c] for c in (0, 8)], w["second_startX"], w["second_startY"])
        elif t == "IMG_TIME":
            row([w["hour_array"][c] for c in (1, 5)], w["hour_startX"], w["hour_startY"])
            row([w["minute_array"][c] for c in (3, 9)], w["minute_startX"], w["minute_startY"])
        elif t == "IMG_LEVEL":
            frames = w["image_array"]  # a battery picture shows the sample level; the weather icon, the second
            put(img(frames[min(len(frames) - 1, int(int(SAMPLE["data.BATTERY"]) * len(frames) / 100))] if w.get("data") == "data.BATTERY" else frames[1]), x, y)
        elif t == "TIME_POINTER":  # the same time as the figures on the other faces, 15:39
            for part, angle in (("hour", 109.5), ("minute", 234), ("second", 128)):
                if part + "_path" in w:
                    turn(w[part + "_path"], w[part + "_centerX"], w[part + "_centerY"], w[part + "_posX"], w[part + "_posY"], angle)
        elif t == "IMG_POINTER":
            level = int(SAMPLE[w["data"]]) / 100
            turn(w["src"], w["center_x"], w["center_y"], w["x"], w["y"], w["start_angle"] + (w["end_angle"] - w["start_angle"]) * level)
    mask = Image.new("L", im.size, 0)
    edge = [0, 0, im.width - 1, im.height - 1]
    if screen in SQUARES: ImageDraw.Draw(mask).rounded_rectangle(edge, SQUARES[screen][1] * S, fill=255)
    else: ImageDraw.Draw(mask).ellipse(edge, fill=255)
    face = im.resize(size, Image.LANCZOS)
    face.putalpha(mask.resize(size, Image.LANCZOS))
    return face


# Where a tap changes the colour theme: the middle of the chart's left half.
TAP = {"chrono": (158, 278), "glass": (141, 296), "aura": (142, 297), "curves": (145, 288), "dial": (168, 210), "radar": (168, 350), "skeleton": (175, 352)}
CHART_MIDDLE = (233, 312)  # Winter's whole chart is one tap
ARROW = ((96, 190, 255), (70, 138, 186))  # the blue of Skeleton's phone needle
SECONDS = ("radar", "skeleton")  # drawn with their seconds pointers on
START = {"radar": 2, "skeleton": 2}  # the chart style a face starts with, if not the first
# The theme each face has on watchdrip.org, chosen so that neighbours on its home page differ. Winter's is its daytime sky.
LISTING_THEMES = {"chrono": 2, "glass": 0, "aura": 4, "curves": 5, "dial": 1, "radar": 0, "skeleton": 0, "winter": 2}
_hand = None


def with_hand(face, at, size=50):
    """A copy of the face with a pointing hand and a tap ring at a point."""
    global _hand
    if _hand is None:
        emoji = Image.new("RGBA", (136, 128), (0, 0, 0, 0))
        ImageDraw.Draw(emoji).text((0, 0), "\U0001F446", font=ImageFont.truetype(
            "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109), embedded_color=True)
        _hand = emoji.crop(emoji.getbbox())
    x, y = at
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


def draw_edit(name):
    """The watch's edit screen: each area that can be changed, with what it opens to start with."""
    root = REPO / "variants" / name
    layout = json.loads(re.search(r"LAYOUT = (.*);", (root / "watchface" / name / "layout.js").read_text(), re.S)[1])
    pictures = root / "assets" / "gtr-4" / "images" / "edit"
    titles = {choice["name"]: choice["title"] for choice in layout["choices"] + layout.get("spotChoices", [])}
    im = Image.open(pictures / "background.png").convert("RGBA").resize((466 * S, 466 * S), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(F, 18 * S); f.set_variation_by_name("Medium")
    for i, slot in enumerate(layout["slots"]):
        x, y, w, h = slot["rect"]
        for picture in ("off" if i else "on", slot["start"]):  # the first is the one selected
            part = Image.open(pictures / str(slot["id"]) / f"{picture}.png").convert("RGBA")
            im.alpha_composite(part.resize((w * S, h * S), Image.LANCZOS), (x * S, y * S))
        d.text(((x + w / 2 + slot["shift"]) * S, (y + h - 17) * S), titles[slot["start"]], font=f, fill="white", anchor="mm")
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).ellipse([0, 0, im.width - 1, im.height - 1], fill=255)
    im = im.resize((466, 466), Image.LANCZOS)
    im.putalpha(mask.resize((466, 466), Image.LANCZOS))
    return im


def sheet_of(faces):
    ACROSS, CELL, TALL = 4, faces[0].width + GAP, faces[0].height + GAP
    rows = [faces[i:i + ACROSS] for i in range(0, len(faces), ACROSS)]
    sheet = Image.new("RGBA", (ACROSS * CELL + GAP, len(rows) * TALL + GAP), (62, 62, 66, 255))
    for y, row in enumerate(rows):
        left = GAP + (ACROSS - len(row)) * CELL // 2
        for x, face in enumerate(row):
            sheet.alpha_composite(face, (left + x * CELL, GAP + y * TALL))
    return sheet.convert("RGB")


def save_gif(path, fr, ms, reserve=()):
    """ms is how long each frame lasts: one number, or one for each. reserve lists colours too small to be kept otherwise."""
    # flatten on black and share nothing between frames; pixels outside the round face
    # (alpha under half) become the one transparent colour, so the corners show the page
    out = []
    for im in fr:
        bg = Image.new("RGB", im.size, (0, 0, 0)); bg.paste(im, mask=im.getchannel("A"))
        # small bright patches, such as the red heart, count for more when the colours are chosen
        vivid = bg.convert("HSV").split(); keep = ImageChops.multiply(vivid[1], vivid[2]).point(lambda v: 255 if v > 110 else 0)
        patches = Image.new("RGB", (bg.width, bg.height * 4)); patches.paste(bg, (0, 0))
        for i in range(1, 4): patches.paste(bg, (0, i * bg.height), keep)
        palette = patches.quantize(255 - len(reserve), dither=Image.Dither.NONE)
        palette.putpalette(palette.getpalette()[:3 * (255 - len(reserve))] + [v for c in reserve for v in c])
        q = bg.quantize(palette=palette, dither=Image.Dither.NONE)
        outside = im.getchannel("A").point(lambda a: 255 if a < 128 else 0)
        pal = q.getpalette()[:765]; q.putpalette(pal + [0] * (768 - len(pal)))
        q.paste(255, mask=outside)
        out.append(q)
    out[0].save(path, save_all=True, append_images=out[1:], duration=ms, loop=0,
                transparency=255, disposal=2, optimize=False)


def second_at(name, frame):
    """The seconds to draw on a frame: they move on by one with each, on the faces drawn with them."""
    return 5 + frame if name in SECONDS else None


def tap_place(name, side):
    """Where a tap on the left or right half of the chart goes; Winter's whole chart is one tap."""
    x, y = TAP.get(name, CHART_MIDDLE)
    return (466 - x if side == "right" and name in TAP else x), y


def colour_shot(name, theme):
    """A tap on the left half of the chart; Winter's sky follows the time instead."""
    face = draw(name, theme % THEMES.get(name, 6), second=second_at(name, theme))
    return with_hand(face, tap_place(name, "left")) if name in TAP else face


def chart_shot(name, step):
    """A tap on the right half of the chart: the style the face starts with, then the next two."""
    face = draw(name, 0 if name in TAP else 2, graph=(START.get(name, 0) + step) % 3, second=second_at(name, 6 + step))
    return with_hand(face, tap_place(name, "right"))


def seconds_shots(name):
    """Radar or Skeleton in real time, a second a frame: a tap on the outer ring starts the seconds, which move on
    through the taps for the colours and charts, until another tap on the ring stops them."""
    steps = [({}, None), ({}, "ring")] + [({}, None)] * 2 + [(dict(theme=t % 6), "left") for t in range(1, 7)]
    steps += [(dict(graph=g), "right") for g in (0, 1, 2)] + [({}, None), ({}, "ring")]
    shots = []
    for i, (look, tap) in enumerate(steps):
        face = draw(name, second="off" if i < 2 else 3 + i, **look)
        shots.append(with_hand(face, (45, 330) if tap == "ring" else tap_place(name, tap)) if tap else face)
    return shots


def face_shots(name):
    """The frames of a face's GIF, how long each lasts and the colours to reserve."""
    if name in SECONDS:  # the orange is that of high readings
        return seconds_shots(name), 1000, (*ARROW, (240, 184, 100)) if name == "skeleton" else ()
    shots = [colour_shot(name, t) for t in range(THEMES.get(name, 6))]
    if name == "winter":  # then the skier's poses, in the daytime sky
        shots += [draw(name, 2, trend) for trend in ("Flat", "FortyFiveUp", "DoubleUp", "FortyFiveDown", "DoubleDown", "None")]
    return shots + [chart_shot(name, step) for step in range(3)], 1500, ()


def make_gifs(size=480):
    """One GIF per face cycling through the colour themes, then the chart styles, plus one of all of them together."""
    for n in NAMES:
        shots, ms, reserve = face_shots(n)
        save_gif(REPO / "docs" / "img" / f"{n}-themes.gif", [f.resize((size, size), Image.LANCZOS) for f in shots], ms, reserve)
    sheets = [sheet_of([colour_shot(n, t) for n in NAMES]) for t in range(6)]
    sheets += [sheet_of([chart_shot(n, step) for n in NAMES]) for step in range(3)]
    sheets = [s.resize((1200, int(1200 * s.height / s.width)), Image.LANCZOS) for s in sheets]
    sheets = [s.convert("RGBA") for s in sheets]
    for s in sheets: s.putalpha(255)
    save_gif(REPO / "docs" / "faces-themes.gif", sheets, 1000, ARROW)


def theme_colours(name):
    """The colours a wearer can choose, from the scripts that make the artwork. Winter has none."""
    if name == "winter":
        return []
    sys.path.insert(0, str(REPO / "variants" / "common"))
    import make_art, make_radar, make_skeleton
    if name == "radar":
        return [make_radar.tinter(*change)(40, 200, 185) for change in make_radar.THEMES]
    if name == "skeleton":
        return [colour for _, colour, _ in make_skeleton.THEMES]
    return [tuple(round(a * .55 + m * .45) for a, m in zip(t["accent"], t["mid"])) for t in make_art.THEMES]


def colour_label(colours, chosen):
    """A dark label with a dot for each colour, a ring round the one shown, and "6 colours"."""
    w, h, k = 212, 104, 4
    label = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0)); d = ImageDraw.Draw(label)
    d.rounded_rectangle([0, 0, w * k - 1, h * k - 1], 26 * k, fill=(24, 27, 32), outline=(92, 98, 106), width=2 * k)
    for i, colour in enumerate(colours):
        x, y = (28 + i * 31.2) * k, 32 * k
        if i == chosen:
            d.ellipse([x - 15 * k, y - 15 * k, x + 15 * k, y + 15 * k], outline="white", width=3 * k)
        d.ellipse([x - 10 * k, y - 10 * k, x + 10 * k, y + 10 * k], fill=tuple(colour[:3]))
    f = ImageFont.truetype(F, 35 * k); f.set_variation_by_name("Medium")
    d.text((w * k / 2, 73 * k), f"{len(colours)} colours", font=f, fill="white", anchor="mm")
    return label.resize((w, h), Image.LANCZOS)


def outlined(face, size, colour):
    """A face made smaller, with a thin edge in a colour, if there is one."""
    face = face.resize(size, Image.LANCZOS)
    if colour:
        inner = Image.new("L", size, 0)
        inner.paste(face.getchannel("A").resize((size[0] - 4, size[1] - 4), Image.LANCZOS), (2, 2))
        rim = Image.new("RGBA", size, colour)
        rim.putalpha(ImageChops.subtract(face.getchannel("A"), inner))
        face.alpha_composite(rim)
    return face


def make_listing_picture(name, folder):
    """The picture for a face's listing on watchdrip.org: the round design behind the rectangular one, and the colours.
    It is a still, as the site's home page shows all the faces together, where GIFs were too flashy."""
    theme, second = LISTING_THEMES[name], 8 if name in SECONDS else None
    edge = (150, 162, 172, 255) if name == "winter" else None  # its snow would vanish into a white page
    back, front = (draw(name, theme, second=second, screen=screen) for screen in (466, 390))
    picture = Image.new("RGBA", (480, 480), (0, 0, 0, 0))
    picture.alpha_composite(outlined(back, (330, 330), edge))
    front = outlined(front, (243, 280), edge)
    gap = Image.new("L", picture.size, 0)  # a clear gap round the front one, so that it suits any page colour
    gap.paste(front.getchannel("A").resize((255, 292), Image.LANCZOS), (225, 188))
    picture.putalpha(ImageChops.subtract(picture.getchannel("A"), gap))
    picture.alpha_composite(front, (231, 194))
    if colours := theme_colours(name):
        picture.alpha_composite(colour_label(colours, theme), (2, 372))
    picture.save(Path(folder) / f"pr-{name}-colours.png", optimize=True)


if __name__ == "__main__" and sys.argv[1:2] == ["listing"]:  # listing FOLDER FACE...
    for name in sys.argv[3:]:
        make_listing_picture(name, sys.argv[2])
elif __name__ == "__main__":
    faces = [draw(n, 2 if n == "winter" else 0) for n in NAMES]  # Winter: the daytime sky
    (REPO / "docs" / "img").mkdir(exist_ok=True)
    for name, face in zip(NAMES, faces):
        face.save(REPO / "docs" / "img" / f"{name}.png")
    for name, face in zip(NAMES, faces):
        for target, size in (("gtr-4", 314), ("gtr-3-pro", 324)):
            images = REPO / "variants" / name / "assets" / target / "images"
            if images.exists():
                face.resize((size, size), Image.LANCZOS).save(images / "preview.png")
        for screen, (_, _, size) in SQUARES.items():
            square = draw(name, 2 if name == "winter" else 0, screen=screen)
            if screen == 390:
                square.save(REPO / "docs" / "img" / f"{name}-square.png")  # for the web page
            square.resize(size, Image.LANCZOS).save(REPO / "variants" / name / "assets" / TARGETS[screen] / "images" / "preview.png")
    # four across, the rest centred underneath
    sheet_of(faces).save(REPO / "docs" / "faces.png")
    sheet_of([draw(n, 2 if n == "winter" else 0, screen=390) for n in NAMES]).save(REPO / "docs" / "faces-square.png")
    edits = [draw_edit(n) for n in NAMES]
    for name, edit in zip(NAMES, edits):
        edit.save(REPO / "docs" / "img" / f"{name}-edit.png")
    sheet_of(edits).save(REPO / "docs" / "edit-zones.png")
    make_gifs()
    print("drew", ", ".join(NAMES), "docs/faces.png, docs/faces-square.png and the theme GIFs")
