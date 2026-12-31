#!/usr/bin/env python3
"""Make the Radar face's artwork, layout and app file.

It shares make_art.py's tools but has its own lettering (Rajdhani, in fonts/) and a
background in three layers: the bezel, rings and side panel, the beam, and the glucose dial in front.
Run: python3 variants/common/make_radar.py
"""
import colorsys
import json
import math
import shutil
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import make_art as ma
from make_art import S, W, Canvas, arrows, colon, glyphs, number

NAME = "radar"
FONTS = Path(__file__).resolve().parent / "fonts" / "rajdhani"
GREEN, SOFT, CYAN, WHITE = (52, 226, 132), (142, 178, 182), (62, 208, 236), ma.WHITE
CX, CY, R = 131, 228, 75           # the glucose dial
PANEL = (184, 284, 64)             # top, bottom, and the radius its left side follows
FRONT = (40, 88, 400, 230)         # the part of the screen the front layer covers: x, y, w, h
HUB = 27                           # radius of the disc that holds the seconds
BEAM = dict(w=218, h=214, x=202, y=204)
CHART = dict(x=112, y=307, w=219, h=83, clip=199)
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789%+-.,:/ "


LAYOUT = dict(
    title="PR Radar", appId=1145322,
    time=dict(centre=121), date=[233, 72, 190, 27], dateAccent=False, longDate=False, weather=None, temperature=None,
    bg=dict(x=CX, centre=CY - 9), wordSize=36, noDataSize=24, arrow=[CX, CY + 36], arrowSize=30, moodArrows=True,
    delta=[309, 218, 100, 36, "left"], age=[309, 253, 112, 25, "left"], ageAccent=False,
    panel=dict(x=309, two=[218, 253], three=[205, 235, 265]),
    chart=CHART, plainChart=True, chartStyle=2,
    scaleText=[dict(spec=[336, y, 40, 19, "left"]) for y in (330, 390)],  # the limits; each moves to its own line
    watchArc=None, phoneArc=None, tirArc=None, stepRing=None, heartRing=None, steps=None, heart=None,
    watchText=[98, 137, 70], phoneText=[370, 137, 60, 24], tirText=[361, 166, 110, 24], tirPrefix="TIR ", tirAccent=False,
    figures=["tir", "reservoir"],  # insulin on board is always in the side panel
    secondHand=None, beam=BEAM, front=FRONT[:2], secondsHub=[233, 233, HUB],
    # which font each line uses, and the most characters it can hold
    letters=dict(date=["soft", 10], age=["soft", 9], phone=["soft", 4], tir=["soft", 8], delta=["white", 6],
                 iob=["cyan", 10], scale=["scale", 4], aodDelta=["aodWhite", 6], aodAge=["aodSoft", 9], bg=["bg", 5], seconds=["seconds", 2]),
    zones=ma.zones(colour=[104, 306, 113, 88], chart=[217, 306, 145, 88], figure=[318, 96, 88, 84]),
    slots=ma.slots(timer=[142, 54, 176, 100], cycling=[54, 156, 148, 150], compass=[202, 158, 88, 148],
                   barometer=[290, 180, 136, 126]),
)
LAYOUT["choices"] = ma.CHOICES
# The outer ring switches the sweep: tap areas all the way round, reaching in as far as the
# other areas allow.
for rect in ([0, 0, 142, 90], [142, 0, 176, 54], [318, 0, 148, 96], [406, 96, 60, 84], [426, 180, 40, 126],
             [362, 306, 104, 160], [104, 394, 258, 72], [0, 306, 104, 160], [0, 154, 54, 152], [0, 90, 78, 64]):
    LAYOUT["zones"] += ma.zones(seconds=rect)

# Each theme turns the teal of the first by some degrees and scales its strength.
THEMES = [(0, 1), (38, 1), (0, 0.12), (-48, 0.75), (172, 0.75), (-140, 0.85)]


def rajdhani(size, weight="SemiBold"):
    return ImageFont.truetype(str(FONTS / f"Rajdhani-{'Bold' if weight == 'Bold' else 'SemiBold'}.ttf"), int(size * S))


ma.font = rajdhani  # for glyphs() and colon()


def tinter(turn, strength):
    def tint(*rgb):
        h, s, v = colorsys.rgb_to_hsv(*(c / 255 for c in rgb))
        return tuple(round(c * 255) for c in colorsys.hsv_to_rgb((h + turn / 360) % 1, s * strength, v))
    return tint


def polar(r, a, x=233, y=233):
    return x + r * math.sin(math.radians(a)), y - r * math.cos(math.radians(a))


def P(*v):
    return [c * S for c in v]


def circle(r, x=233, y=233):
    return P(x - r, y - r, x + r, y + r)


def layer():
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def spoke(d, a, r0, r1, colour, width, x=233, y=233):
    d.line(P(*polar(r0, a, x, y), *polar(r1, a, x, y)), fill=colour + (255,), width=round(width * S))


def halo(im, draw, colour, blur, strength):
    m = Image.new("L", im.size, 0)
    draw(ImageDraw.Draw(m))
    m = m.filter(ImageFilter.GaussianBlur(blur * S)).point(lambda v: min(255, int(v * strength)))
    glow = Image.new("RGBA", im.size, colour + (0,))
    glow.putalpha(m)
    im.alpha_composite(glow)


def shrink(im, box=(0, 0, 466, 466)):
    x, y, w, h = box
    return im.crop(P(x, y, x + w, y + h)).resize((w, h), Image.LANCZOS)


def background(c, path):
    im, d = layer()
    im.paste((0, 0, 0, 255), (0, 0, W, W))
    d.ellipse(circle(232), fill=c(6, 22, 31)), d.ellipse(circle(200), fill=c(3, 14, 22))
    for r in (48, 84, 120, 158):  # range rings
        d.arc(circle(r), 0, 360, fill=c(28, 58, 66), width=round(1.2 * S))
    # The bezel: ticks between two circles, more inside, a target at each quarter.
    tick, edge = c(66, 102, 112), c(78, 116, 126)
    d.ellipse(circle(232), outline=c(58, 90, 100), width=round(2.2 * S))
    d.ellipse(circle(201), outline=edge, width=2 * S)
    for a in range(0, 360, 6):
        if a % 90 == 0:
            x, y = polar(216, a)
            d.ellipse(circle(5.8, x, y), outline=tick, width=round(1.3 * S))
            for b in range(0, 360, 90):
                spoke(d, b, 2.5, 9.5, tick, 1.3, x, y)
        elif a % 30 == 0:
            spoke(d, a, 208, 224, c(104, 146, 156), 3.6)
        else:
            spoke(d, a, 208, 219, tick, 1.5)
    for a in range(0, 360, 15):
        spoke(d, a, *((187, 200, edge, 2) if a % 30 == 0 else (189, 194, tick, 1.4)))
    im.alpha_composite(panel(c))
    shrink(im).convert("RGB").save(path)


def beam(c, path):
    """The beam pointing straight up, with its tail fading out behind."""
    y, x = np.mgrid[0:W, 0:W].astype(np.float32) / S - 233
    behind = (-np.degrees(np.arctan2(x, -y))) % 360
    a = np.clip(1 - behind / 78, 0, 1) ** 1.6 * 0.62 * (np.hypot(x, y) < 199)
    pixels = np.zeros((W, W, 4), np.uint8)
    pixels[..., :3], pixels[..., 3] = c(40, 160, 150), a * 255
    im = Image.fromarray(pixels)
    halo(im, lambda d: d.line(P(233, 233, 233, 34), fill=255, width=3 * S), c(92, 206, 196), 4, 0.7)
    ImageDraw.Draw(im).line(P(233, 233, 233, 33), fill=c(120, 226, 214) + (255,), width=round(2.2 * S))
    shrink(im, (233 - BEAM["x"], 233 - BEAM["y"], BEAM["w"], BEAM["h"])).save(path)


def panel(c):
    """The side panel. The beam passes over it, beneath its text, so that it hides none of the sweep."""
    im, d = layer()
    top, bottom, r = PANEL
    m = Image.new("L", (W, W), 0)
    g = ImageDraw.Draw(m)
    g.ellipse(circle(199), fill=235), g.ellipse(circle(r), fill=0)
    g.rectangle(P(0, 0, 466, top), fill=0), g.rectangle(P(0, bottom, 466, 466), fill=0), g.rectangle(P(0, 0, 250, 466), fill=0)
    im.paste(c(16, 42, 49), (0, 0), m)
    im.putalpha(m)
    d = ImageDraw.Draw(im)
    for y in (top, bottom):
        across = lambda radius: 233 + math.sqrt(radius ** 2 - (y - 233) ** 2)
        d.line(P(across(r), y, across(200), y), fill=c(52, 94, 102) + (255,), width=round(1.4 * S))
    side = math.degrees(math.asin((bottom - 233) / r))
    d.arc(circle(r), -side, side, fill=c(36, 70, 78) + (255,), width=S)
    return im


def front(c, path):
    """What the beam passes behind: the glucose dial and the battery icons."""
    im, d = layer()
    line = c(92, 188, 184)
    d.ellipse(circle(R, CX, CY), fill=c(4, 24, 30) + (255,))
    halo(im, lambda g: g.ellipse(circle(R, CX, CY), outline=255, width=5 * S), c(92, 206, 196), 6, 0.75)
    d.ellipse(circle(59, CX, CY), outline=c(38, 84, 90) + (255,), width=round(1.3 * S))
    d.ellipse(circle(R, CX, CY), outline=line + (255,), width=round(2.4 * S))
    for a in range(0, 360, 45):
        spoke(d, a, *((55, 86, line, 2) if a % 90 == 0 else (50, 74, c(52, 112, 116), 1.4)), CX, CY)

    icons = Canvas()
    icons.icon("watch", 98, 109, 23, SOFT), icons.icon("phone", 380, 111, 22, SOFT)
    im.alpha_composite(icons.im)
    shrink(im, FRONT).save(path)


def hub(c, path):
    """The disc over the start of the beam, which holds the seconds in figures."""
    im, d = layer()
    d.ellipse(circle(HUB - 1), fill=c(4, 24, 30) + (255,), outline=c(92, 188, 184) + (255,), width=round(1.8 * S))
    shrink(im, (233 - HUB, 233 - HUB, 2 * HUB, 2 * HUB)).save(path)


def letters(folder, size, colour, chars=LETTERS, weight="SemiBold", glow=0):
    """Pictures of letters, all one size with the letter at the left, for lettering.js."""
    f, pad = rajdhani(size, weight), glow * 2
    ascent, descent = f.getmetrics()
    _, top, _, base = f.getbbox("0", anchor="ls")
    width = math.ceil(max(f.getlength(ch) for ch in chars) / S) + 2 + 2 * pad
    height = math.ceil((ascent + descent) / S) + 2 * pad
    folder.mkdir(parents=True, exist_ok=True)
    for ch in chars:
        mask = Image.new("L", (width * S, height * S), 0)
        ImageDraw.Draw(mask).text((pad * S, ascent + pad * S), ch, font=f, fill=255, anchor="ls")
        im = Image.new("RGBA", mask.size, colour + (0,))
        if glow:
            im.putalpha(mask.filter(ImageFilter.GaussianBlur(glow * S)).point(lambda v: int(v * 0.5)))
        solid = Image.new("RGBA", mask.size, colour + (0,))
        solid.putalpha(mask)
        im.alpha_composite(solid)
        im.resize((width, height), Image.LANCZOS).save(folder / f"{ord(ch)}.png")
    return dict(folder=f"letters/{folder.name}", width=width, height=height, pad=pad,
                middle=round((ascent + (top + base) / 2) / S + pad, 1),
                widths={ch: round(f.getlength(ch) / S, 1) for ch in chars})


def build():
    root = ma.VARIANTS / NAME
    images = root / "assets" / "gtr-4" / "images"
    thumbnail = images / "preview.png"
    kept = thumbnail.read_bytes() if thumbnail.exists() else None
    shutil.rmtree(images, ignore_errors=True)
    images.mkdir(parents=True)
    if kept:
        thumbnail.write_bytes(kept)

    digits = [str(i) for i in range(10)]
    grey, old = (160, 160, 160), (116, 128, 132)
    for i, change in enumerate(THEMES):
        folder, c = images / f"t{i}", tinter(*change)
        folder.mkdir()
        background(c, folder / "background.png")
        beam(c, folder / "beam.png")
        front(c, folder / "front.png")
        hub(c, folder / "hub.png")
        _, pct_h = glyphs(folder / "pct", 28, SOFT, chars=digits + ["%"], names=digits + ["percent"])
    ma.edit_pictures(images / "edit", Image.open(images / "t0" / "background.png"), LAYOUT, GREEN, SOFT)
    for i, colour in enumerate((GREEN, ma.LOW, ma.HIGH, old)):
        arrows(images / f"mood{i}" / "arrow", LAYOUT["arrowSize"], colour)
    arrows(images / "aod" / "arrow", LAYOUT["arrowSize"], (150, 150, 150))
    for folder, colour in (("white", WHITE), ("aod", grey)):
        time_w, time_h = glyphs(images / folder / "time", 76, colour, weight="Bold")
        colon_w = colon(images / folder, 76, colour, "Bold")
    figures = "0123456789+-.,?/ "
    fonts = {
        "soft": letters(images / "letters" / "soft", 29, SOFT), "warn": letters(images / "letters" / "warn", 29, ma.LOW),
        "cyan": letters(images / "letters" / "cyan", 27, CYAN, "IOB0123456789.,-u "),
        "white": letters(images / "letters" / "white", 38, WHITE, figures),
        "seconds": letters(images / "letters" / "seconds", 38, WHITE, "0123456789", "Bold"),
        "scale": letters(images / "letters" / "scale", 24, (112, 146, 150), "0123456789."),
        "aodSoft": letters(images / "letters" / "aodSoft", 26, (138, 138, 138)),
        "aodWhite": letters(images / "letters" / "aodWhite", 38, (138, 138, 138), figures),
    }
    for name, colour, glow in (("bg", GREEN, 5), ("bg_low", ma.LOW, 5), ("bg_high", ma.HIGH, 5), ("bg_old", old, 0),
                               ("bg_aod", (170, 170, 170), 0), ("bg_aod_old", (88, 88, 88), 0)):
        fonts[name] = letters(images / "letters" / name, 70, colour, "0123456789.", "Bold", glow)

    layout = {k: v for k, v in LAYOUT.items() if k not in ("title", "appId")}
    layout["time"] = dict(y=round(121 - time_h / 2), w=time_w, colon=colon_w, themed=False)
    layout["bg"] = dict(x=CX, y=LAYOUT["bg"]["centre"] - 25, height=50)
    layout.update(fonts=fonts, smallHeight=20, pctHeight=pct_h)
    layout["themes"] = [dict(accent=number(c(92, 206, 196)), mid=number(c(40, 160, 150)), ring=number(c(92, 206, 196)),
                             line=number(GREEN), backdrop=number(c(3, 14, 22)))
                        for c in (tinter(*change) for change in THEMES)]
    code = root / "watchface" / NAME
    code.mkdir(parents=True, exist_ok=True)
    (code / "layout.js").write_text(
        "// Written by ../../../common/make_radar.py: change the layout there.\n"
        f"export const LAYOUT = {json.dumps(layout, indent=4)};\n")
    (code / "index.js").write_text(
        'import {startFace} from "../common/face";\n'
        'import {LAYOUT} from "./layout";\n\n'
        "startFace(LAYOUT);\n")

    app = json.loads((ma.VARIANTS / "aura" / "app.json").read_text())
    app["app"].update(appId=LAYOUT["appId"], appName=LAYOUT["title"], description=LAYOUT["title"])
    for target in app["targets"].values():
        target["module"]["watchface"]["path"] = f"watchface/{NAME}/index"
    app["i18n"] = {"en-US": {"name": LAYOUT["title"]}}
    (root / "app.json").write_text(json.dumps(app, indent=2) + "\n")
    if not thumbnail.exists():
        Image.open(images / "t0" / "background.png").resize((314, 314), Image.LANCZOS).save(thumbnail)
    ma.enlarge(NAME)
    print(NAME, "done")


if __name__ == "__main__":
    build()
