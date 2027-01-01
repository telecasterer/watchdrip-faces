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
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter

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
    chart=CHART, chartStyle=2, chartHours=False, iobLine=[202, 331, 88, 27],
    watchArc=None, phoneArc=None, tirArc=None,
    watchText=None, phoneText=None, tirText=[344, 331, 100, 27, "right"], tirPrefix="TIR ", tirAccent=False, secondHand=None,
    letters=dict(date=["pale", 6], iob=["pale", 9], tir=["pale", 8], age=["soft", 9], delta=["delta0", 6], bg=["bg0", 5],
                 aodDelta=["aodDelta", 6], aodAge=["aodSoft", 9]),
    # The outer edge comes first, so that it lies beneath the others.
    zones=ma.EDGE + ma.chart_halves(118, 304, 230, 96),
    slots=ma.slots(timer=[86, 88, 156, 142], battery=[246, 60, 104, 88], compass=[266, 154, 140, 142],
                   cycling=[74, 234, 186, 66]),
)
LAYOUT["choices"] = ma.CHOICES


# The rectangular design, in pixels of a 390x450 screen: the dials of the round one set afresh over the movement, with
# a wider chart. The seconds are a thin hand on the clock, as no pointer can ride a rectangular rim.
SQUARE_CLOCK, SQUARE_SIZE_OF_CLOCK = (128, 140), 0.96
SQUARE_GLASS, SQUARE_GAUGE, SQUARE_GAUGE_SIZE = (279, 206), (289, 117), 1.25
SQUARE_WINDOW = (195, 343, 326, 150)  # its middle and its size
SQUARE_BEAM = dict(w=9, h=100, x=4, y=82, centre=SQUARE_CLOCK)
SQUARE = {**LAYOUT, **dict(
    date=[79, 311, 90, 27, "left"], iobLine=[154, 311, 88, 27], tirText=[305, 311, 100, 27, "right"],
    bg=dict(x=SQUARE_GLASS[0], centre=SQUARE_GLASS[1] - 20), arrow=[SQUARE_GLASS[0] - 28, SQUARE_GLASS[1] + 17],
    delta=[SQUARE_GLASS[0] + 18, SQUARE_GLASS[1] + 17, 70, 29], age=[SQUARE_GLASS[0], SQUARE_GLASS[1] + 42, 80, 26],
    chart=dict(x=97, y=327, w=196, h=58),
    zones=ma.SQUARE_EDGE + ma.chart_halves(62, 296, 266, 108),
    slots=ma.slots(ma.in_square, 195, timer=[30, 44, 172, 174], battery=[222, 44, 128, 84], compass=[204, 130, 156, 156],
                   cycling=[30, 220, 172, 66]),
)}

# Where the Bip Max's extra height goes, mostly in the chart: see SPREAD in make_art.py.
SPREAD = [(1, 3), (262, 3), (350, 6)]


def lowered(point):
    return point[0], ma.lower(point[1])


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


def coloured(im, lume, metal, clock=CLOCK, size=1):
    """The dial with the clock's lume and the metal in a theme's colours."""
    a = np.asarray(im).astype(np.float32)
    y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32) / S
    r = np.hypot(x - clock[0], y - clock[1]) / size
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


def square_part(im, blank, middle, points, at, size, light=1.0):
    """Cut a part out of the round dial and set it on the rectangular one, resized and with a shadow beneath it.

    middle is the point of the round dial that goes to the point at. points outline the part there, or give a circle's radius."""
    (mx, my), (x, y) = middle, at
    mask = Image.new("L", blank.size, 0)
    d = ImageDraw.Draw(mask)
    if isinstance(points, (int, float)):
        d.ellipse(circle(points, mx, my), fill=255)
    else:
        d.polygon([v * S for point in points for v in point], fill=255)
    wide, high = size if isinstance(size, tuple) else (size, size)
    # from a pixel of the new dial to one of the round one
    turn = (1 / wide, 0, (mx - x / wide) * S, 0, 1 / high, (my - y / high) * S)
    placed = [v.transform(im.size, Image.AFFINE, turn, Image.BICUBIC) for v in (ImageEnhance.Brightness(blank).enhance(light), mask)]
    shadow = ImageChops.offset(placed[1], 0, 5 * S).filter(ImageFilter.GaussianBlur(6 * S)).point(lambda v: int(v * .85))
    im.paste((0, 0, 0), (0, 0), shadow)
    im.paste(placed[0], (0, 0), placed[1])


def on_dial(*points):
    """Points of dial.jpg, as points of the round dial."""
    return [((x - LEFT) * K, (y - TOP) * K) for x, y in points]


def square_dial(blank):
    """The rectangular dial: the movement, dimmed, then the case, the gauge, the clock, the glass and the window."""
    size, full = ma.SQUARE_SIZE, ma.SQUARE_MASK
    art = Image.open(ART / "dial.jpg").convert("RGB")
    k = 0.72 * S
    im = art.transform(full, Image.AFFINE, (1 / k, 0, 520 - full[0] / 2 / k, 0, 1 / k, 560 - full[1] / 2 / k), Image.BICUBIC)
    red, green, blue = im.split()  # the round dial's lume, which shows between the parts, becomes plain metal
    im = ImageEnhance.Brightness(Image.merge("RGB", (red, ImageChops.darker(green, red), ImageChops.darker(blue, red)))).enhance(0.45)
    rim = ImageChops.subtract(ma.square_edge(0), ma.square_edge(25))
    for mask, top, bottom in ((rim, (50, 52, 54), (24, 26, 28)),
                              (ImageChops.subtract(ma.square_edge(25), ma.square_edge(31)), (112, 112, 110), (58, 58, 57))):
        ramp = Image.linear_gradient("L").resize(full)
        im.paste(Image.composite(Image.new("RGB", full, bottom), Image.new("RGB", full, top), ramp), (0, 0), mask)
    inside = ma.square_edge(31)
    shade = ImageChops.subtract(inside, ma.square_edge(36).filter(ImageFilter.GaussianBlur(5 * S)))
    im.paste((0, 0, 0), (0, 0), shade.point(lambda v: int(v * .8)))
    for i in range(60):
        big = i % 5 == 0
        ma.edge_tick(im, i * 6, 5, 21 if big else 16, (176, 178, 176) if big else (108, 112, 111), 3.4 if big else 1.8)
    gauge = on_dial((556, 238), (590, 202), (628, 182), (672, 180), (716, 200), (748, 236), (676, 282), (670, 302), (650, 310), (632, 302), (626, 282))
    square_part(im, blank, GAUGE, gauge, lowered(SQUARE_GAUGE), SQUARE_GAUGE_SIZE, 1.25)
    square_part(im, blank, CLOCK, 101, lowered(SQUARE_CLOCK), SQUARE_SIZE_OF_CLOCK)
    square_part(im, blank, GLASS, 76, lowered(SQUARE_GLASS), 1)
    window = on_dial((256, 672), (278, 655), (375, 652), (408, 634), (440, 652), (590, 652), (618, 634), (650, 652), (744, 655),
                     (766, 672), (768, 748), (804, 772), (790, 796), (764, 800), (690, 876), (512, 888), (332, 876), (262, 800),
                     (232, 790), (218, 768), (256, 744))
    x, y, w, h = SQUARE_WINDOW
    top, bottom = ma.lower(y - h / 2), ma.lower(y + h / 2)
    y, h = (top + bottom) / 2, bottom - top
    square_part(im, blank, on_dial((512, 761))[0], window, (x, y), (w / (592 * K), h / (262 * K)), 1.15)
    im.paste((0, 0, 0), (0, 0), ma.square_edge(0).point(lambda v: 255 - v))
    return im


def second_hand(colour, path):
    """A thin hand for the clock, with a tail past the middle."""
    B = SQUARE_BEAM
    im = Image.new("RGBA", (B["w"] * S, B["h"] * S), (0, 0, 0, 0))
    x, y = (B["x"] + .5) * S, (B["y"] + .5) * S
    blade = [(x - .8 * S, y - 78 * S), (x + .8 * S, y - 78 * S), (x + 1.3 * S, y + 15 * S), (x - 1.3 * S, y + 15 * S)]
    ImageDraw.Draw(im).polygon(blade, fill=(0, 0, 0, 255), outline=(0, 0, 0, 255), width=2 * S)
    im = im.filter(ImageFilter.GaussianBlur(S))
    ImageDraw.Draw(im).polygon(blade, fill=colour + (255,))
    im.resize((B["w"], B["h"]), Image.LANCZOS).save(path)


def build_square(layout, blank):
    """The rectangular design. layout is the round one, whose lettering and colours it shares."""
    L, images, clock = ma.fit_square(SQUARE), ma.square_start(NAME), lowered(SQUARE_CLOCK)
    plain = square_dial(blank)
    for i, (lume, _, metal) in enumerate(THEMES):
        shrink(coloured(plain, lume, metal, clock, SQUARE_SIZE_OF_CLOCK), (0, 0, *ma.SQUARE_SIZE)).save(images / f"t{i}" / "background.png")
        second_hand(lume, images / f"t{i}" / "beam.png")
    ma.edit_pictures(images / "edit", Image.open(images / "t0" / "background.png"), L, THEMES[0][1], SOFT)
    ma.square_thumbnail(images)
    size, longer, pivots = SQUARE_SIZE_OF_CLOCK, SQUARE_GAUGE_SIZE, {}
    for name, (picture, pivot) in dict(
            hour=cut(HOUR, 57 * size, 1.75, 1.45), minute=cut(MINUTE, 82 * size, 1.6, 1.45),
            watch=cut(NEEDLE, 35 * longer, 1.2, 1.2, shadow=1.5), phone=lance(round(47 * longer), (96, 190, 255))).items():
        picture.save(images / "hands" / f"{name}.png")
        pivots[name] = pivot
    own = {k: v for k, v in L.items() if k not in ("title", "appId", "time", "bg")}
    own["analog"] = {**layout["analog"], "centre": clock, "hour": pivots["hour"], "minute": pivots["minute"],
                     "aodDial": [clock[0] - 90, clock[1] - 90]}
    own["gauge"] = dict(centre=lowered(SQUARE_GAUGE), swing=SWING, watch=pivots["watch"], phone=pivots["phone"])
    own["beam"] = {**SQUARE_BEAM, "centre": clock}
    own["bg"] = dict(x=SQUARE_GLASS[0], y=L["bg"]["centre"] - 22, height=44)
    ma.square_finish(images)
    ma.write_square(NAME, {**layout, **own, "size": ma.SQUARE_SIZE}, "make_skeleton.py")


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
    ma.write_face(NAME, layout, "index", "layout", "make_skeleton.py")
    ma.write_app(NAME, LAYOUT["title"], LAYOUT["appId"])
    if not thumbnail.exists():
        Image.open(images / "t0" / "background.png").resize((314, 314), Image.LANCZOS).save(thumbnail)
    ma.enlarge(NAME)
    for target in ma.SQUARES:
        ma.use_square(target, SPREAD)
        build_square(layout, blank)
    ma.use_square("gts-4")
    print(NAME, "done")


if __name__ == "__main__":
    build()
