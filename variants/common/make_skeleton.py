#!/usr/bin/env python3
"""Make the Skeleton face's artwork, layout and app file.

The dial and hands are pictures, in art/skeleton/: a blank dial with its own clock, and the two
hands and the gauge's needle on black. This cuts them to size, colours the lume and metal for each
theme, and shares its lettering with make_radar.py.
Run: python3 variants/common/make_skeleton.py
"""
import json
import math
import shutil
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

import make_art as ma
from make_art import S, W, arrows, number
from make_radar import P, circle, layer, letters, polar, shrink

NAME = "skeleton"
ART = Path(__file__).resolve().parent / "art" / "skeleton"
# The watch's edge in dial.jpg, moved by under half a pixel so that the clock's centre is a whole one.
RADIUS = 471.2
K = 233 / RADIUS
CLOCK = (163, 166)
LEFT, TOP = 371.3 - CLOCK[0] / K, 377.7 - CLOCK[1] / K
GLASS = (336, 222)     # the glucose dial's centre; its glass has a radius of 65
GAUGE = (302, 120)
SWING = 54             # degrees the gauge's needles turn either side of upright
PALE, SOFT, OLD = (222, 246, 230), (190, 200, 196), (128, 138, 134)
# box in hands.jpg, then the pivot, the distance from it to the tip and the hub's radius there
HOUR = ((185, 298, 325, 860), (255, 791), 488, 65)
MINUTE = ((447, 131, 577, 858), (512, 791), 655, 61)
NEEDLE = ((725, 511, 815, 842), (769.5, 797), 281, 41)
STEEL, BRONZE = (1, 1, 1), (1.2, 0.98, 0.72)
# Each theme: the clock's lume; the chart line and glucose value; the metal.
# None is orange or red, which mean high and low.
THEMES = [
    ((172, 242, 204), (92, 240, 164), STEEL), ((172, 220, 255), (112, 192, 255), STEEL),
    ((240, 244, 246), (222, 232, 238), STEEL), ((176, 230, 255), (128, 214, 250), BRONZE),
    ((208, 190, 255), (184, 156, 255), STEEL), ((158, 242, 232), (78, 224, 212), BRONZE),
]
CHART = dict(x=136, y=347, w=194, h=54, clip=182)  # clip keeps it off the window's cut corners

LAYOUT = dict(
    title="PR Skeleton", appId=1145381,
    time=None, date=[124, 331, 90, 27, "left"], dateAccent=False, longDate=False, dayOnly=True, weather=None, temperature=None,
    bg=dict(x=GLASS[0], centre=GLASS[1] - 20), wordSize=36, noDataSize=24,
    arrow=[GLASS[0] - 30, GLASS[1] + 18], arrowSize=28, moodArrows=True, themedValue=True,
    delta=[GLASS[0] + 18, GLASS[1] + 18, 70, 29], age=[GLASS[0], GLASS[1] + 43, 80, 26], shortAge=True, ageAccent=False,
    chart=CHART, chartStyle=2, chartHours=False, iob=None, iobLine=[202, 331, 88, 27],
    watchArc=None, phoneArc=None, tirArc=None, stepRing=None, heartRing=None, steps=None, heart=None,
    watchText=None, phoneText=None, tirText=[344, 331, 100, 27, "right"], tirPrefix="TIR ", tirAccent=False, secondHand=None,
    letters=dict(date=["pale", 6], iob=["pale", 9], tir=["pale", 8], age=["soft", 9], delta=["delta0", 6], bg=["bg0", 5],
                 aodDelta=["aodDelta", 6], aodAge=["aodSoft", 9]),
    # The outer edge comes first, so that it lies beneath the others.
    zones=ma.EDGE + ma.chart_halves(118, 304, 230, 96),
    slots=ma.slots(timer=[86, 88, 156, 142], battery=[246, 60, 104, 88], compass=[266, 154, 140, 142],
                   cycling=[74, 234, 186, 66]),
)
LAYOUT["choices"] = ma.CHOICES


def dial():
    im = Image.open(ART / "dial.jpg").convert("RGB")
    im = im.transform((W, W), Image.AFFINE, (1 / K / S, 0, LEFT, 0, 1 / K / S, TOP), Image.BICUBIC)
    # The rim counts seconds, so its marks are grey and not lume like the clock's.
    ring = Image.new("L", (W, W), 0)
    d = ImageDraw.Draw(ring)
    d.ellipse((0, 0, W, W), fill=255), d.ellipse(circle(197), fill=0)
    im.paste(ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(0.12)).enhance(0.72), (0, 0), ring)
    im = ImageEnhance.Brightness(im).enhance(0.86)
    # Shade over the clock's gears, so that the hands stand out, and over those behind the glucose.
    for centre, r, strength, colour, soft in ((CLOCK, 66, 105, (5, 7, 8), 2), (GLASS, 63.5, 125, (7, 10, 12), 1)):
        shade = Image.new("L", (W, W), 0)
        ImageDraw.Draw(shade).ellipse(circle(r, *centre), fill=strength)
        im.paste(colour, (0, 0), shade.filter(ImageFilter.GaussianBlur(soft * S)))
    outside = Image.new("L", (W, W), 255)
    ImageDraw.Draw(outside).ellipse(circle(232.5), fill=0)
    im.paste((0, 0, 0), (0, 0), outside)
    return im


def coloured(im, lume, metal):
    """The dial with the clock's lume and the metal in a theme's colours."""
    a = np.asarray(im).astype(np.float32)
    y, x = np.mgrid[0:W, 0:W].astype(np.float32) / S
    r = np.hypot(x - CLOCK[0], y - CLOCK[1])
    green = np.clip((a[..., 1] - a[..., 0] - 8) / 30, 0, 1) * ((r > 62) & (r < 90))
    painted = a.max(axis=2, keepdims=True) / 242 * np.array(lume, np.float32)
    out = a * np.array(metal, np.float32) * (1 - green[..., None]) + painted * green[..., None]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def cut(part, length, wide=1.0, light=1.0, tint=None, shadow=2.5):
    """One hand pointing straight up, with a soft shadow round it: its picture, and its pivot there.

    wide thickens the blade; the hub stays round."""
    box, (px, py), reach, hub = part
    source = Image.open(ART / "hands.jpg").convert("RGB").crop(box)
    a = np.asarray(source).astype(np.float32)
    solid = np.clip((a.max(axis=2) - 14) * 9, 0, 255)  # black, outside and in the open slot, is clear
    if tint:
        a = a.max(axis=2, keepdims=True) / 255 * np.array(tint, np.float32)
    im = Image.fromarray(np.dstack([np.clip(a * light, 0, 255), solid]).astype(np.uint8), "RGBA")
    scale, m = length / reach, math.ceil(shadow * 2) + 1
    left = math.ceil((px - box[0]) * scale * wide) + m
    up = math.ceil(length) + m
    w, h = 2 * left + 1, up + math.ceil((box[3] - py) * scale) + m
    # Pixel centres: the pivot falls on the middle of its pixel.
    def placed(widen):
        across, along = 1 / (scale * widen * S), 1 / (scale * S)
        return im.transform((w * S, h * S), Image.AFFINE,
                            (across, 0, px - box[0] - (left + .5) * S * across, 0, along, py - box[1] - (up + .5) * S * along), Image.BICUBIC)

    big, middle = placed(wide), ((left + .5) * S, (up + .5) * S)
    big.paste((0, 0, 0, 0), (0, round(middle[1] - hub * scale * S * .6), w * S, h * S))
    disc = Image.new("L", big.size, 0)
    r = hub * scale * S
    ImageDraw.Draw(disc).ellipse((middle[0] - r, middle[1] - r, middle[0] + r, middle[1] + r), fill=255)
    big.paste(placed(1), (0, 0), disc)
    dark = Image.new("RGBA", big.size, (0, 0, 0, 0))
    dark.putalpha(big.getchannel("A").filter(ImageFilter.GaussianBlur(shadow * S / 1.6)).point(lambda v: min(255, int(v * 1.1))))
    dark.alpha_composite(big)
    return dark.resize((w, h), Image.LANCZOS), [left, up]


def lance(length, colour):
    """A needle with a broad arrowhead, in one bright colour."""
    left, up, down = 9, length + 3, 7
    x, at = (left + .5) * S, (up + .5) * S
    q = [(x + b * S, at - r * S) for r, b in ((length, 0), (length - 13, 5.5), (length - 13, 1.6), (0, 2), (0, -2), (length - 13, -1.6), (length - 13, -5.5))]
    im = Image.new("RGBA", ((2 * left + 1) * S, (up + 1 + down) * S), (0, 0, 0, 0))
    ImageDraw.Draw(im).polygon(q, fill=(0, 0, 0, 255), outline=(0, 0, 0, 255), width=2 * S)
    im = im.filter(ImageFilter.GaussianBlur(S))
    ImageDraw.Draw(im).polygon(q, fill=colour + (255,))
    return im.resize((2 * left + 1, up + 1 + down), Image.LANCZOS), [left, up]


def solid(length, half):
    """A hand for the always-on display: plain and pale, with a black edge where it crosses the other."""
    left, up, down = math.ceil(half) + 2, length + 2, 2
    im = Image.new("RGBA", ((2 * left + 1) * S, (up + down) * S), (0, 0, 0, 0))
    x = (left + .5) * S
    q = [(x + b * S, (up - r) * S) for r, b in ((7, half), (length - 8, half), (length, 0), (length - 8, -half), (7, -half))]
    d = ImageDraw.Draw(im)
    d.line(q + q[:2], fill=(0, 0, 0, 255), width=3 * S, joint="curve"), d.polygon(q, fill=(206, 214, 210, 255))
    return im.resize((2 * left + 1, up + down), Image.LANCZOS), [left, up]


def always_on(path):
    im, d = layer()
    im.paste((0, 0, 0, 255), (0, 0, W, W))
    for a in range(0, 360, 30):
        d.line(P(*polar(70 if a % 90 == 0 else 74, a, *CLOCK), *polar(86, a, *CLOCK)), fill=(150, 164, 157, 255), width=(5 if a % 90 == 0 else 4) * S)
    shrink(im, (CLOCK[0] - 90, CLOCK[1] - 90, 181, 181)).convert("RGB").save(path)


BEAM = dict(w=19, h=42, x=9, y=232)  # the seconds pointer, which rides on the rim


def pointer(colour, path):
    im = Image.new("RGBA", (BEAM["w"] * S, BEAM["h"] * S), (0, 0, 0, 0))
    at = lambda r, b: ((BEAM["x"] + .5 + b) * S, (BEAM["y"] - r) * S)
    d = ImageDraw.Draw(im)
    outer = [at(195, 0), at(205, 5), at(229, 5), at(229, -5), at(205, -5)]
    d.polygon(outer, fill=(0, 0, 0, 230))
    im = im.filter(ImageFilter.GaussianBlur(1.6 * S))
    d = ImageDraw.Draw(im)
    d.polygon(outer, fill=(150, 154, 154, 255)), d.polygon([at(195, 0), at(205, 5), at(229, 5), at(229, 0)], fill=(96, 100, 101, 255))
    d.polygon([at(199, 0), at(206, 3), at(226, 3), at(226, -3), at(206, -3)], fill=colour + (255,))
    im.resize((BEAM["w"], BEAM["h"]), Image.LANCZOS).save(path)


def build():
    root = ma.VARIANTS / NAME
    images = root / "assets" / "gtr-4" / "images"
    thumbnail = images / "preview.png"
    kept = thumbnail.read_bytes() if thumbnail.exists() else None
    shutil.rmtree(images, ignore_errors=True)
    images.mkdir(parents=True)
    if kept:
        thumbnail.write_bytes(kept)

    figures = "0123456789+-.,?/ "
    fonts = {
        "pale": letters(images / "letters" / "pale", 27, PALE), "soft": letters(images / "letters" / "soft", 26, SOFT),
        "warn": letters(images / "letters" / "warn", 26, ma.LOW), "aodSoft": letters(images / "letters" / "aodSoft", 26, (138, 138, 138)),
    }
    fonts["aodDelta"] = letters(images / "letters" / "aodDelta", 29, (138, 138, 138), figures)

    def value(name, colour, glow=4, delta=True):
        fonts[f"bg{name}"] = letters(images / "letters" / f"bg{name}", 60, colour, "0123456789.", "Bold", glow)
        if delta:
            fonts[f"delta{name}"] = letters(images / "letters" / f"delta{name}", 29, colour, figures)

    blank = dial()
    for i, (lume, colour, metal) in enumerate(THEMES):
        folder = images / f"t{i}"
        folder.mkdir()
        shrink(coloured(blank, lume, metal)).save(folder / "background.png")
        pointer(lume, folder / "beam.png")
        arrows(folder / "arrow", LAYOUT["arrowSize"], colour)
        value(i, colour)
    for i, (name, colour) in enumerate((("_low", ma.LOW), ("_high", ma.HIGH), ("_old", OLD)), 1):
        arrows(images / f"mood{i}" / "arrow", LAYOUT["arrowSize"], colour)
        value(name, colour, 0 if name == "_old" else 4)
    value("_aod", (170, 170, 170), 0, delta=False), value("_aod_old", (88, 88, 88), 0, delta=False)
    arrows(images / "aod" / "arrow", LAYOUT["arrowSize"], (150, 150, 150))
    ma.edit_pictures(images / "edit", Image.open(images / "t0" / "background.png"), LAYOUT, THEMES[0][1], SOFT)

    layout = {k: v for k, v in LAYOUT.items() if k not in ("title", "appId", "time")}
    hands, pivots = images / "hands", {}
    hands.mkdir()
    # The phone's needle lies beneath, with its head beyond the tip of the watch's, so that both always show.
    for name, (picture, pivot) in dict(
            hour=cut(HOUR, 57, 1.75, 1.45), minute=cut(MINUTE, 82, 1.6, 1.45),
            watch=cut(NEEDLE, 35, 1.2, 1.2, shadow=1.5), phone=lance(47, (96, 190, 255)),
            aodHour=solid(55, 5), aodMinute=solid(82, 3.4)).items():
        picture.save(hands / f"{name}.png")
        pivots[name] = pivot
    always_on(images / "aod" / "clock.png")
    layout["analog"] = dict(centre=CLOCK, hour=pivots["hour"], minute=pivots["minute"], aodHour=pivots["aodHour"],
                            aodMinute=pivots["aodMinute"], aodDial=[CLOCK[0] - 90, CLOCK[1] - 90])
    layout["gauge"] = dict(centre=GAUGE, swing=SWING, watch=pivots["watch"], phone=pivots["phone"])
    layout["beam"] = BEAM
    layout["bg"] = dict(x=GLASS[0], y=LAYOUT["bg"]["centre"] - 22, height=44)
    layout.update(fonts=fonts, smallHeight=20)
    layout["themes"] = [dict(accent=number(lume), mid=number(colour), ring=number(colour), line=number(colour), backdrop=number((12, 17, 20)))
                        for lume, colour, _ in THEMES]
    code = root / "watchface" / NAME
    code.mkdir(parents=True, exist_ok=True)
    (code / "layout.js").write_text(
        "// Written by ../../../common/make_skeleton.py: change the layout there.\n"
        f"export const LAYOUT = {json.dumps(layout, indent=4)};\n")
    (code / "index.js").write_text(
        'import {startFace} from "../common/face";\n'
        'import {LAYOUT} from "./layout";\n\n'
        "startFace(LAYOUT);\n")

    app = json.loads((ma.VARIANTS / "aura" / "app.json").read_text())
    app["app"].update(appId=LAYOUT["appId"], appName=LAYOUT["title"], description=LAYOUT["title"])
    app["targets"]["gtr-4"]["module"]["watchface"]["path"] = f"watchface/{NAME}/index"
    app["targets"]["gtr-4"]["module"]["watchface"]["editable"] = 1
    app["i18n"] = {"en-US": {"name": LAYOUT["title"]}}
    (root / "app.json").write_text(json.dumps(app, indent=2) + "\n")
    if not thumbnail.exists():
        Image.open(images / "t0" / "background.png").resize((314, 314), Image.LANCZOS).save(thumbnail)
    print(NAME, "done")


if __name__ == "__main__":
    build()
