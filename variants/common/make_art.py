#!/usr/bin/env python3
"""Make the Chronograph, Glass, Aura, Curves and Dial faces' artwork, layouts and app files.

Each design's positions are set out once, here, and written to
variants/<name>/watchface/<name>/layout.js for the face code.
Needs Pillow and the Ubuntu font. Run: python3 variants/common/make_art.py
"""
import json
import math
import shutil
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

VARIANTS = Path(__file__).resolve().parent.parent
REPO = VARIANTS.parent
ICONS = REPO / "variants" / "common" / "weather"
FONT = "/usr/share/fonts/truetype/ubuntu/Ubuntu[wdth,wght].ttf"
S = 3
W = 466 * S
WHITE, GREY, DIM = (246, 250, 250), (140, 160, 164), (40, 56, 60)
HIGH, LOW, HR, PHONE = (240, 184, 100), (240, 108, 122), (244, 120, 136), (130, 185, 250)
TRENDS = {"Flat": 0, "FortyFiveUp": -45, "FortyFiveDown": 45, "SingleUp": -90, "SingleDown": 90,
          "DoubleUp": -90, "DoubleDown": 90, "None": None}


def blend(a, b, t):
    return tuple(int(x + (y - x) * t) for x, y in zip(a, b))


def number(c):
    return (c[0] << 16) | (c[1] << 8) | c[2]


def theme(accent, mid, deep, inner, card_top, card_bottom, edge):
    return dict(accent=accent, mid=mid, deep=deep, inner=inner, top=card_top, bottom=card_bottom, edge=edge)


# The colour tap goes through these in order; the first is the default.
THEMES = [
    theme((159, 232, 219), (38, 180, 168), (16, 82, 84), (18, 62, 68), (30, 80, 86), (13, 44, 50), (66, 130, 132)),
    theme((188, 217, 245), (90, 140, 200), (30, 60, 100), (22, 44, 74), (34, 62, 100), (16, 32, 56), (74, 110, 160)),
    theme((236, 240, 242), (150, 162, 170), (62, 70, 78), (40, 46, 54), (60, 68, 76), (30, 34, 40), (108, 118, 128)),
    theme((201, 220, 184), (122, 170, 120), (44, 76, 48), (32, 56, 38), (46, 76, 54), (22, 40, 28), (88, 128, 92)),
    theme((242, 196, 188), (200, 116, 116), (96, 46, 54), (64, 32, 42), (90, 46, 58), (46, 22, 30), (146, 86, 96)),
    theme((240, 200, 144), (206, 142, 68), (96, 62, 24), (60, 42, 20), (84, 60, 30), (42, 28, 12), (142, 104, 56)),
]


WATCHES = {  # the 466x466 round models, as numbered by Zepp OS
    "GTR 4": (7930112, 7930113, 7864577),
    "Active 2 (round)": (8913152, 8913153, 8913155, 8913159, 10092800, 10092801, 10092803, 10092807),
    "T-Rex 3 Pro 44mm": (10682625, 10682627, 10682624),
    "Cheetah 2 Pro": (11010307, 11010305, 11010304),
    "Active 3 Premium": (10948867, 10944771, 10944769, 10944768),
}


def zones(**rects):
    actions = {
        "alarm": {"type": "ALARM_CLOCK"}, "countdown": {"type": "COUNT_DOWN"},
        "calendar": {"screen": "ScheduleCalScreen"}, "weather": {"type": "WEATHER_CURRENT"},
        "bike": {"type": "OUTDOOR_CYCLING"}, "sunrise": {"type": "SUN_CURRENT"},
        "music": {"screen": "LocalMusicScreen"}, "chart": {"run": "nextChartStyle"},
        "colour": {"run": "nextTheme"}, "steps": {"type": "STEP"}, "heart": {"type": "HEART"},
        "battery": {"type": "BATTERY"},
    }
    return [{"rect": rect, "action": actions[name]} for name, rect in rects.items()]


# Positions are screen pixels. Text entries are [centre x, centre y, width, size];
# arcs are [centre x, centre y, radius, start, end, width], 0 degrees at 12 o'clock.
LAYOUTS = {
    "chrono": dict(
        title="PR Chrono", appId=1142888,
        fonts=dict(time=(88, "Regular"), bg=92, small=24, pct=24), timeFaded=False,
        time=dict(centre=74, themed=True), date=[178, 129, 170, 26], dateAccent=False, longDate=False,
        weather=[263, 112], weatherSize=34, temperature=[329, 129, 72],
        bg=dict(x=228, centre=190), arrow=[350, 190], arrowSize=40,
        delta=[105, 177, 90, 34], age=[105, 210, 96, 24], ageAccent=False,
        chart=dict(x=92, y=238, w=282, h=79, clip=212), iob=dict(x=138, y=278, chartX=182, chartW=192),
        watchArc=[233, 233, 214, 238, 302, 7], phoneArc=[233, 233, 214, 122, 58, 7],
        tirArc=[233, 386, 45, 0, 360, 5], stepRing=[127, 365, 41, 0, 360, 5], heartRing=[339, 365, 41, 0, 360, 5],
        steps=[127, 378, 80], heart=[339, 378, 60], watchText=[56, 252, 72], phoneText=[410, 252, 72, 24],
        tirText=[233, 381, 90, 30], tirPrefix="", tirAccent=False, secondHand=234,
        zones=zones(alarm=[113, 44, 108, 66], countdown=[243, 44, 110, 66], calendar=[124, 114, 128, 32],
                    weather=[256, 112, 96, 36], bike=[152, 156, 154, 70], sunrise=[76, 160, 74, 64],
                    music=[312, 159, 62, 62], chart=[84, 232, 298, 92], steps=[90, 330, 76, 74],
                    colour=[188, 342, 90, 90], heart=[300, 330, 76, 74], battery=[28, 196, 56, 80]),
    ),
    "glass": dict(
        title="PR Glass", appId=1142887,
        fonts=dict(time=(80, "Bold"), bg=88, small=28, pct=26), timeFaded=True,
        time=dict(centre=90, themed=True), date=[188, 137, 170, 24], dateAccent=False, longDate=False,
        weather=[281, 119], weatherSize=34, temperature=[346, 137, 64],
        bg=dict(x=233, centre=197), arrow=[364, 197], arrowSize=40,
        delta=[100, 180, 92, 34], age=[100, 215, 96, 24], ageAccent=True,
        chart=dict(x=50, y=254, w=366, h=84, clip=232), iob=dict(x=96, y=296, chartX=144, chartW=272),
        watchArc=[233, 233, 225, 286, 324, 7], phoneArc=[233, 233, 225, 74, 36, 7],
        tirArc=[233, 394, 38, 0, 360, 6], stepRing=None, heartRing=None,
        steps=[133, 375, 90], heart=[378, 375, 56], watchText=[188, 42, 76], phoneText=[310, 42, 72, 26],
        tirText=[233, 388, 72, 27], tirPrefix="", tirAccent=False, secondHand=226,
        zones=zones(alarm=[120, 60, 108, 62], countdown=[238, 60, 108, 62], calendar=[96, 124, 184, 28],
                    weather=[282, 123, 86, 30], sunrise=[56, 158, 88, 78], bike=[150, 158, 160, 78],
                    music=[332, 165, 62, 64], chart=[50, 247, 366, 98], steps=[60, 352, 108, 46],
                    heart=[298, 352, 108, 46], colour=[190, 350, 86, 88], battery=[130, 22, 92, 36]),
    ),
    "aura": dict(
        title="PR Aura", appId=1142865,
        fonts=dict(time=(80, "Regular"), bg=112, small=28, pct=25), timeFaded=False,
        time=dict(centre=88, themed=True), date=[180, 143, 170, 26], dateAccent=False, longDate=False,
        weather=[258, 125], weatherSize=34, temperature=[328, 143, 72],
        bg=dict(x=224, centre=204), arrow=[385, 196], arrowSize=64,
        delta=[78, 183, 92, 37], age=[78, 221, 96, 26], ageAccent=False,
        chart=dict(x=42, y=251, w=378, h=94, clip=212), iob=dict(x=88, y=297, chartX=134, chartW=286),
        watchArc=None, phoneArc=None,
        tirArc=[233, 233, 225, 0, 360, 9], stepRing=None, heartRing=None,
        steps=[167, 370, 96], heart=[338, 370, 64], watchText=[190, 405, 84], phoneText=[307, 405, 84, 25],
        tirText=[233, 35, 180, 25], tirPrefix="TIR ", tirAccent=True, secondHand=225,
        zones=zones(colour=[170, 14, 126, 46], alarm=[130, 62, 96, 64], countdown=[240, 62, 96, 64],
                    calendar=[100, 130, 134, 30], weather=[252, 128, 96, 32], sunrise=[38, 162, 72, 78],
                    bike=[116, 162, 218, 80], music=[350, 160, 72, 74], chart=[60, 244, 346, 106],
                    steps=[84, 354, 130, 32], heart=[280, 354, 108, 32], battery=[136, 389, 196, 36]),
    ),
    "curves": dict(
        title="PR Curves", appId=1142897,
        fonts=dict(time=(80, "Light"), bg=88, small=28, pct=23), timeFaded=False,
        time=dict(centre=66, themed=False), date=[188, 118, 170, 24], dateAccent=False, longDate=False,
        weather=[265, 99], weatherSize=32, temperature=[330, 118, 64],
        bg=dict(x=236, centre=205), arrow=[374, 208], arrowSize=48,
        delta=[96, 190, 90, 36], age=[96, 221, 96, 23], ageAccent=False,
        chart=dict(x=62, y=246, w=342, h=64, clip=230), iob=dict(x=100, y=281, chartX=146, chartW=258),
        watchArc=None, phoneArc=None,
        tirArc=[233, 392, 44, 0, 360, 4], stepRing=None, heartRing=None,
        steps=[134, 368, 90], heart=[378, 368, 56], watchText=[154, 409, 72], phoneText=[349, 409, 72, 23],
        tirText=[233, 386, 80, 28], tirPrefix="", tirAccent=False, secondHand=229,
        zones=zones(alarm=[120, 32, 108, 64], countdown=[238, 32, 108, 64], calendar=[110, 104, 140, 30],
                    weather=[260, 100, 90, 34], sunrise=[52, 170, 90, 74], bike=[146, 168, 182, 76],
                    music=[340, 172, 68, 72], chart=[58, 244, 350, 80], steps=[66, 346, 108, 42],
                    heart=[298, 346, 108, 42], colour=[186, 346, 94, 92], battery=[92, 390, 92, 38]),
    ),
    "dial": dict(
        title="PR Dial", appId=1142898,
        fonts=dict(time=(66, "Light"), bg=86, small=24, pct=23), timeFaded=False,
        time=dict(centre=414, themed=False), date=[186, 52, 160, 24], dateAccent=False, longDate=False,
        weather=[262, 35], weatherSize=32, temperature=[326, 52, 60],
        bg=dict(x=233, centre=121), arrow=[233, 286], arrowSize=46,
        delta=[160, 286, 90, 38], age=[310, 286, 96, 24], ageAccent=False,
        chart=dict(x=110, y=170, w=246, h=74, clip=200), iob=dict(x=136, y=208, chartX=180, chartW=176),
        watchArc=[233, 222, 176, 286, 318, 5], phoneArc=[233, 222, 176, 74, 42, 5],
        tirArc=[233, 222, 150, 232, 128, 4], stepRing=None, heartRing=None,
        steps=[61, 304, 80], heart=[414, 304, 56], watchText=[48, 196, 66], phoneText=[418, 196, 66, 23],
        tirText=[233, 338, 170, 25], tirPrefix="TIR ", tirAccent=True, secondHand=229,
        zones=zones(alarm=[137, 386, 96, 58], countdown=[233, 386, 96, 58], calendar=[108, 30, 148, 46],
                    weather=[258, 30, 100, 46], bike=[148, 82, 170, 76], sunrise=[120, 260, 76, 54],
                    music=[204, 258, 58, 58], chart=[104, 166, 258, 84], steps=[28, 254, 72, 68],
                    heart=[380, 254, 68, 68], colour=[168, 322, 130, 44], battery=[20, 144, 62, 70]),
    ),
}


def font(size, weight="Medium"):
    f = ImageFont.truetype(FONT, int(size * S))
    f.set_variation_by_name(weight)
    return f


class Canvas:
    def __init__(self, w=466, h=466, colour=(0, 0, 0, 0)):
        self.im = Image.new("RGBA", (w * S, h * S), colour)

    def layer(self):
        return Image.new("RGBA", self.im.size, (0, 0, 0, 0))

    def add(self, layer, glow=0):
        if glow:
            self.im.alpha_composite(layer.filter(ImageFilter.GaussianBlur(glow * S)))
        self.im.alpha_composite(layer)

    def radial(self, inner, outer):
        d = ImageDraw.Draw(self.im)
        for i in range(120, 0, -1):
            r = 233 * S * i / 120 * 1.05
            d.ellipse([W / 2 - r, W / 2 - r, W / 2 + r, W / 2 + r], fill=blend(inner, outer, (i / 120) ** 1.3) + (255,))

    def text(self, x, y, s, size, fill):
        l = self.layer()
        ImageDraw.Draw(l).text((x * S, y * S), s, font=font(size), fill=fill + (255,), anchor="mm")
        self.add(l)

    def arc(self, cx, cy, r, a0, a1, width, colour):
        l = self.layer()
        d = ImageDraw.Draw(l)
        box = [(cx - r - width / 2) * S, (cy - r - width / 2) * S, (cx + r + width / 2) * S, (cy + r + width / 2) * S]
        d.arc(box, min(a0, a1) - 90, max(a0, a1) - 90, fill=colour + (255,), width=int(width * S))
        self.add(l)

    def dot(self, x, y, r, fill):
        l = self.layer()
        ImageDraw.Draw(l).ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=fill + (255,))
        self.add(l)

    def card(self, x0, y0, x1, y1, radius, top, bottom, edge):
        mask = Image.new("L", self.im.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius * S, fill=255)
        g = Image.new("RGBA", self.im.size)
        d = ImageDraw.Draw(g)
        for y in range(int(y0 * S), int(y1 * S) + 1):
            d.line([(x0 * S, y), (x1 * S, y)], fill=blend(top, bottom, (y - y0 * S) / ((y1 - y0) * S)) + (255,))
        g.putalpha(mask)
        self.im.alpha_composite(g)
        ImageDraw.Draw(self.im).rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius * S,
                                                  outline=edge + (255,), width=int(1.2 * S))

    def icon(self, kind, x, y, size, fill):
        l = self.layer()
        d = ImageDraw.Draw(l)
        u = size / 20
        P = lambda px, py: ((x + (px - 10) * u) * S, (y + (py - 10) * u) * S)
        c = fill + (255,)
        if kind == "heart":
            pts = []
            for i in range(120):
                t = i / 120 * 2 * math.pi
                hx = 16 * math.sin(t) ** 3
                hy = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
                pts.append(P(10 + hx * 0.6, 9.5 - hy * 0.6))
            d.polygon(pts, fill=c)
        elif kind == "steps":
            for ox, oy in ((2.5, 0), (10.5, 4)):
                d.ellipse([*P(ox, oy + 1), *P(ox + 7, oy + 11)], fill=c)
                d.ellipse([*P(ox + 1, oy + 12.5), *P(ox + 6, oy + 16.5)], fill=c)
        elif kind == "watch":
            d.rounded_rectangle([*P(5, 5), *P(15, 15)], 2.5 * u * S, outline=c, width=int(1.8 * u * S))
            for y0, y1 in ((0.5, 4), (16, 19.5)):
                d.rectangle([*P(7, y0), *P(13, y1)], fill=c)
        else:  # phone
            d.rounded_rectangle([*P(5, 1), *P(15, 19)], 2.5 * u * S, outline=c, width=int(1.8 * u * S))
            d.rectangle([*P(8, 15), *P(12, 16.4)], fill=c)
        self.add(l)

    def save(self, path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.im.resize((self.im.width // S, self.im.height // S), Image.LANCZOS).save(path)


# Curves: softly raised and sunken shapes, cut from circles.
def shape(draw):
    m = Image.new("L", (W, W), 0)
    draw(ImageDraw.Draw(m))
    return m


def circle(cx, cy, r):
    return shape(lambda d: d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=255))


def soften(m, r):
    """Round every corner of a shape."""
    return m.filter(ImageFilter.GaussianBlur(r * S / 2)).point(lambda v: max(0, min(255, (v - 128) * 8 + 128)))


def shifted(m, dy):
    out = Image.new("L", m.size, 0)
    out.paste(m, (0, int(dy * S)))
    return out


def tint(im, colour, m, strength):
    im.paste(colour + (255,), (0, 0), m.point(lambda v: int(v * strength)))


def gradient(im, top, bottom, m):
    box = m.getbbox()
    ramp = Image.linear_gradient("L").resize((W, box[3] - box[1]))
    g = Image.new("L", (W, W), 0)
    g.paste(ramp, (0, box[1]))
    im.paste(Image.composite(Image.new("RGBA", (W, W), bottom + (255,)), Image.new("RGBA", (W, W), top + (255,)), g),
             (0, 0), m)


def raised(im, m, top, bottom):
    tint(im, (0, 0, 0), shifted(m, 4).filter(ImageFilter.GaussianBlur(6 * S)), 0.6)
    gradient(im, top, bottom, m)
    tint(im, (190, 215, 225), ImageChops.subtract(m, shifted(m, 1.2)), 0.34)
    tint(im, (0, 0, 0), ImageChops.subtract(m, shifted(m, -1.2)), 0.5)


def sunken(im, m, top, bottom):
    gradient(im, top, bottom, m)
    inner = ImageChops.subtract(m, shifted(m, 7)).filter(ImageFilter.GaussianBlur(4 * S))
    tint(im, (0, 0, 0), ImageChops.multiply(m, inner), 0.9)
    tint(im, (170, 205, 215), ImageChops.subtract(shifted(m, 1.2), m), 0.28)


def well_colours(t):
    return blend((5, 10, 13), t["inner"], 0.15), blend((12, 22, 26), t["inner"], 0.3)


def curves_background(c, t):
    c.im.paste((7, 10, 13, 255), (0, 0, W, W))
    outer = circle(233, 233, 228)
    panel = blend((36, 45, 53), t["top"], 0.22), blend((19, 25, 31), t["bottom"], 0.3)
    for cap in (circle(233, -330, 475), circle(233, 797, 475)):
        raised(c.im, soften(ImageChops.multiply(outer, cap), 12), *panel)
    middle = ImageChops.subtract(ImageChops.subtract(outer, circle(233, -330, 483)), circle(233, 797, 483))
    sunken(c.im, soften(middle, 12), *well_colours(t))
    sunken(c.im, circle(233, 392, 50), *well_colours(t))
    c.arc(233, 392, 44, 0, 360, 4, DIM)
    c.text(233, 413, "TIR", 16, t["accent"])
    for x, y, kind, size, colour in ((84, 366, "steps", 20, t["accent"]), (344, 366, "heart", 20, HR),
                                     (117, 408, "watch", 20, t["accent"]), (311, 408, "phone", 20, PHONE)):
        c.icon(kind, x, y, size, colour)


def dial_background(c, t):
    c.im.paste((7, 10, 13, 255), (0, 0, W, W))
    ring = ImageChops.subtract(circle(233, 233, 228), circle(233, 222, 164))
    plain = blend((36, 45, 53), t["top"], 0.22), blend((19, 25, 31), t["bottom"], 0.3)
    for box, colours in (((0, 0, 466, 80), (blend((42, 52, 61), t["top"], 0.3), plain[1])),
                         ((0, 88, 229, 366), plain), ((237, 88, 466, 366), plain), ((0, 374, 466, 466), plain)):
        part = shape(lambda d: d.rectangle([v * S for v in box], fill=255))
        raised(c.im, soften(ImageChops.multiply(ring, part), 7), *colours)
    sunken(c.im, circle(233, 222, 157), *well_colours(t))
    c.arc(233, 222, 176, 286, 318, 5, DIM)
    c.arc(233, 222, 176, 42, 74, 5, DIM)
    c.arc(233, 222, 150, 128, 232, 4, DIM)
    for x, y, kind, size, colour in ((46, 164, "watch", 22, t["accent"]), (420, 164, "phone", 22, PHONE),
                                     (60, 272, "steps", 20, t["accent"]), (414, 271, "heart", 20, HR)):
        c.icon(kind, x, y, size, colour)


def background(name, t, path):
    c = Canvas(colour=(0, 0, 0, 255))
    if name == "curves":
        curves_background(c, t)
    elif name == "dial":
        dial_background(c, t)
    elif name == "chrono":
        c.radial(blend(t["inner"], (0, 0, 0), 0.5), (0, 0, 0))
        for i in range(60):
            a, long = i * 6, i % 5 == 0
            c.arc(233, 233, 228 if long else 229.5, a - 0.35, a + 0.35, 9 if long else 5, GREY if long else DIM)
        c.arc(233, 233, 214, 238, 302, 7, DIM)
        c.arc(233, 233, 214, 58, 122, 7, DIM)
        for cx, cy, r in ((127, 365, 41), (233, 386, 45), (339, 365, 41)):
            c.dot(cx, cy, r + 3, (6, 16, 18))
            c.arc(cx, cy, r, 0, 360, 5, DIM)
        c.icon("watch", 54, 221, 26, t["accent"])
        c.icon("phone", 412, 221, 26, PHONE)
        c.icon("steps", 127, 353, 18, t["mid"])
        c.icon("heart", 339, 353, 18, HR)
        c.text(233, 408, "TIR", 19, t["accent"])
        c.arc(350, 190, 30, 0, 360, 2.5, t["deep"])
    elif name == "glass":
        c.radial(t["inner"], blend(t["inner"], (0, 0, 0), 0.82))
        c.arc(233, 233, 225, 286, 324, 7, DIM)
        c.arc(233, 233, 225, 36, 74, 7, DIM)
        c.icon("watch", 137, 41, 23, t["accent"])
        c.icon("phone", 269, 41, 23, PHONE)
        c.card(42, 156, 424, 238, 30, t["top"], t["bottom"], t["edge"])
        c.dot(364, 197, 29, blend(t["bottom"], (0, 0, 0), 0.3))
        c.card(34, 245, 432, 347, 26, chart_backdrop(t), chart_backdrop(t), blend(t["edge"], (0, 0, 0), 0.4))
        for x0, x1, kind in ((56, 182, "steps"), (300, 404, "heart")):
            c.card(x0, 353, x1, 397, 22, t["top"], t["bottom"], t["edge"])
            c.icon(kind, x0 + 24, 375, 20, HR if kind == "heart" else t["accent"])
        c.dot(233, 394, 44, blend(t["bottom"], (0, 0, 0), 0.5))
        c.arc(233, 394, 38, 0, 360, 6, DIM)
        c.text(233, 413, "TIR", 17, t["accent"])
    else:
        c.radial(t["inner"], (0, 0, 0))
        c.arc(233, 233, 225, 0, 360, 9, DIM)
        for x, y, kind, size, colour in ((108, 370, "steps", 20, t["accent"]), (295, 370, "heart", 20, HR),
                                         (136, 405, "watch", 20, t["accent"]), (259, 405, "phone", 20, PHONE)):
            c.icon(kind, x, y, size, colour)
    c.save(path)


def chart_backdrop(t):
    return blend(t["bottom"], (0, 0, 0), 0.5)


def glyphs(folder, size, top, bottom=None, weight="Medium", chars="0123456789", names=None):
    """Equal-sized images on one baseline; returns (digit width, height)."""
    f = font(size, weight)
    boxes = [f.getbbox(c, anchor="ls") for c in "0123456789"]
    up, down = -min(b[1] for b in boxes), max(b[3] for b in boxes)
    digit = max(f.getlength(c) for c in "0123456789")
    width, height = math.ceil(digit / S) + 1, math.ceil((up + down) / S) + 2
    folder.mkdir(parents=True, exist_ok=True)
    for i, c in enumerate(chars):
        w = width if c.isdigit() else math.ceil(f.getlength(c) / S) + 2
        mask = Image.new("L", (w * S, height * S), 0)
        ImageDraw.Draw(mask).text((w * S / 2, S + up), c, font=f, fill=255, anchor="ms")
        fill = Image.new("RGB", mask.size, top)
        if bottom:
            draw = ImageDraw.Draw(fill)
            for y in range(mask.height):
                draw.line([(0, y), (mask.width, y)], fill=blend(top, bottom, y / mask.height))
        fill = fill.convert("RGBA")
        fill.putalpha(mask)
        fill.resize((w, height), Image.LANCZOS).save(folder / f"{names[i] if names else c}.png")
    return width, height


def colon(folder, size, colour, weight):
    f = font(size, weight)
    w, _ = glyphs(folder, size, colour, weight=weight, chars=":", names=["colon"])
    return Image.open(folder / "colon.png").width


def arrows(folder, size, colour):
    folder.mkdir(parents=True, exist_ok=True)
    for name, angle in TRENDS.items():
        c = Canvas(size, size)
        if angle is not None:
            a, mid, h = math.radians(angle), size / 2, size * 0.38
            l = c.layer()
            d = ImageDraw.Draw(l)

            def P(dx, dy):
                return ((mid + dx * math.cos(a) - dy * math.sin(a)) * S, (mid + dx * math.sin(a) + dy * math.cos(a)) * S)

            width = size * 0.12 * S
            heads = (-h * 0.45, h * 0.25) if name.startswith("Double") else (0,)
            strokes = [[P(-h, 0), P(h, 0)]]
            strokes += [[P(h * 0.1 + o, -h * 0.75), P(h + o, 0), P(h * 0.1 + o, h * 0.75)] for o in heads]
            for points in strokes:
                d.line(points, fill=colour + (255,), width=int(width), joint="curve")
                for x, y in (points[0], points[-1]):
                    d.ellipse([x - width / 2, y - width / 2, x + width / 2, y + width / 2], fill=colour + (255,))
            c.add(l)
        c.save(folder / f"{name}.png")


def weather_icons(folder, size):
    """The WD-Color set without its black backing."""
    folder.mkdir(parents=True, exist_ok=True)
    for i in range(29):
        icon = Image.open(ICONS / f"{i}.png").convert("RGBA")
        icon = icon.resize((round(icon.width * size / icon.height), size), Image.LANCZOS)
        solid = icon.convert("RGB").point(lambda v: min(255, v * 4)).convert("L")
        icon.putalpha(ImageChops.darker(solid, icon.getchannel("A")))
        icon.save(folder / f"{i}.png")


def build(name, L):
    root = VARIANTS / name
    images = root / "assets" / "gtr-4" / "images"
    thumbnail = images / "preview.png"
    kept = thumbnail.read_bytes() if thumbnail.exists() else None
    shutil.rmtree(images, ignore_errors=True)
    images.mkdir(parents=True)
    if kept:
        thumbnail.write_bytes(kept)

    digits = [str(i) for i in range(10)]
    time_size, weight = L["fonts"]["time"]
    sizes = L["fonts"]
    for i, t in enumerate(THEMES):
        folder = images / f"t{i}"
        background(name, t, folder / "background.png")
        fade = t["mid"] if L["timeFaded"] else None
        top = WHITE if L["timeFaded"] else t["accent"]
        time_w, time_h = glyphs(folder / "time", time_size, top, blend(t["accent"], t["mid"], 0.4) if fade else None, weight)
        colon_w = colon(folder, time_size, t["accent"] if L["time"]["themed"] else WHITE, weight)
        _, pct_h = glyphs(folder / "pct", sizes["pct"], t["accent"], chars=digits + ["%"], names=digits + ["percent"])
        arrows(folder / "arrow", L["arrowSize"], t["accent"])
    glyphs(images / "white" / "time", time_size, WHITE, weight=weight)
    colon(images / "white", time_size, WHITE, weight)
    glyphs(images / "aod" / "time", time_size, (160, 160, 160), weight=weight)
    colon(images / "aod", time_size, (160, 160, 160), weight)
    arrows(images / "aod" / "arrow", L["arrowSize"], (150, 150, 150))
    for folder, colour in (("bg", WHITE), ("bg_low", LOW), ("bg_high", HIGH), ("bg_aod", (170, 170, 170)),
                          ("bg_old", (116, 128, 132)), ("bg_aod_old", (88, 88, 88))):
        _, bg_h = glyphs(images / folder, sizes["bg"], colour, weight="Bold", chars=digits + ["."], names=digits + ["dot"])
    _, small_h = glyphs(images / "small", sizes["small"], WHITE, chars=digits + ["°", "-"], names=digits + ["degree", "minus"])
    weather_icons(images / "weather", L["weatherSize"])
    if L["secondHand"]:
        hand = Canvas(12, L["secondHand"] + 6)
        if name != "chrono":  # crosses themed arcs and rings, so white with a dark edge
            hand.dot(6, 6, 6, (0, 0, 0))
            hand.dot(6, 6, 4.5, WHITE)
        else:
            hand.dot(6, 6, 5.5, THEMES[0]["accent"])
        hand.save(images / "second.png")

    layout = {k: v for k, v in L.items() if k not in ("title", "appId", "fonts", "timeFaded", "weatherSize")}
    layout["time"] = dict(y=round(L["time"]["centre"] - time_h / 2), w=time_w, colon=colon_w, themed=L["time"]["themed"])
    layout["bg"] = dict(x=L["bg"]["x"], y=round(L["bg"]["centre"] - bg_h / 2), height=bg_h)
    layout["smallHeight"], layout["pctHeight"] = small_h, pct_h
    layout["themes"] = [dict(accent=number(t["accent"]), mid=number(t["mid"]),
                             # Aura's ring goes all the way round, so it is deeper than the accent
                             ring=number(blend(t["mid"], (0, 0, 0), 0.3) if name == "aura" else t["accent"]),
                             line=number(blend(t["accent"], t["mid"], 0.25)),
                             backdrop=number(well_colours(t)[1] if name in ("curves", "dial") else chart_backdrop(t) if name == "glass" else blend(t["inner"], (0, 0, 0), 0.7)))
                        for t in THEMES]
    code = root / "watchface" / name
    code.mkdir(parents=True, exist_ok=True)
    (code / "layout.js").write_text(
        "// Written by ../../../common/make_art.py: change the layout there.\n"
        f"export const LAYOUT = {json.dumps(layout, indent=4)};\n")
    (code / "index.js").write_text(
        'import {startFace} from "../common/face";\n'
        'import {LAYOUT} from "./layout";\n\n'
        "startFace(LAYOUT);\n")

    app = {
        "configVersion": "v2",
        "app": {"appId": 0, "appName": "", "appType": "watchface", "version": {"code": 1, "name": "2.0.1"},
                "vender": "paulr", "description": "", "icon": "", "cover": []},
        "permissions": [],
        "runtime": {"apiVersion": {"compatible": "1.0.0", "target": "1.0.0", "minVersion": "1.0.0"}},
        "targets": {},
        "i18n": {},
        "defaultLanguage": "en-US",
        "debug": False,
    }
    platforms = [{"name": f"{watch} {i}", "deviceSource": source}
                 for watch, sources in WATCHES.items() for i, source in enumerate(sources, 1)]
    app["app"].update(appId=L["appId"], appName=L["title"], description=L["title"],
                      icon="images/preview.png", cover=["images/preview.png"])
    app["targets"] = {"gtr-4": {
        "module": {"watchface": {"path": f"watchface/{name}/index", "main": 1, "editable": 0, "lockscreen": 1},
                   "app-side": {"path": "app-side/index"}},
        "platforms": platforms, "designWidth": 466}}
    app["i18n"] = {"en-US": {"name": L["title"]}}
    (root / "app.json").write_text(json.dumps(app, indent=2) + "\n")
    if not thumbnail.exists():
        Image.open(images / "t0" / "background.png").resize((314, 314), Image.LANCZOS).save(thumbnail)
    print(name, "done")


if __name__ == "__main__":
    import sys
    for name in sys.argv[1:] or LAYOUTS:
        build(name, LAYOUTS[name])
