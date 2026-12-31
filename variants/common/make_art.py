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
# Layouts are in pixels of a 466x466 screen. Pictures are saved this many times bigger: pictures() sets it for each screen.
scale = 1
WHITE, GREY, DIM = (246, 250, 250), (140, 160, 164), (40, 56, 60)
HIGH, LOW, HR, PHONE = (240, 184, 100), (240, 108, 122), (244, 120, 136), (130, 185, 250)
TRENDS = {"Flat": 0, "FortyFiveUp": -45, "FortyFiveDown": 45, "SingleUp": -90, "SingleDown": 90,
          "DoubleUp": -90, "DoubleDown": 90, "None": None}


def sized(im, w, h):
    """A picture drawn S times over, reduced to w by h layout pixels on the screen being made."""
    return im.resize((round(w * scale), round(h * scale)), Image.LANCZOS)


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


WATCHES_480 = {  # the 480x480 round models
    "GTR 3 Pro": (229, 230, 242, 6095106),
    "Cheetah Pro": (8126720, 8126721),
    "Balance": (8519936, 8519937, 8519939),
    "Balance 2": (9568512, 9568513, 9568515, 10486016, 10486017, 10486019),
    "Balance 3": (11141376, 11141377, 11141379),
    "Balance Ultra": (11075840, 11075841, 11092224, 11092225),
    "T-Rex 3": (8716544, 8716545, 8716547),
    "T-Rex 3 Pro 48mm": (10551552, 10551553, 10551555),
    "T-Rex Ultra 2": (10879232, 10879233, 10879235),
    "Active Max": (10813697, 10813699),
    "Cheetah 2 Ultra": (9961728, 9961729, 9978112, 9978113),
}
# Each width of screen the faces are built for: its target in app.json, which is also its folder in assets/,
# the width of the thumbnail Zepp wants for it, and its watches.
SCREENS = {466: ("gtr-4", 314, WATCHES), 480: ("gtr-3-pro", 324, WATCHES_480)}


def zones(**rects):
    actions = {
        "alarm": {"type": "ALARM_CLOCK"}, "countdown": {"type": "COUNT_DOWN"},
        "calendar": {"screen": "ScheduleCalScreen"}, "weather": {"type": "WEATHER_CURRENT"},
        "bike": {"type": "OUTDOOR_CYCLING"}, "sunrise": {"type": "SUN_CURRENT"},
        "music": {"screen": "LocalMusicScreen"}, "chart": {"run": "nextChartStyle"},
        "colour": {"run": "nextTheme"}, "steps": {"type": "STEP"}, "heart": {"type": "HEART"},
        "battery": {"type": "BATTERY"}, "seconds": {"run": "toggleSeconds"}, "figure": {"run": "nextFigure"},
        "compass": {"screen": "CompassScreen"}, "barometer": {"type": "ALTIMETER"},
    }
    return [{"rect": rect, "action": actions[name]} for name, rect in rects.items()]


def chart_halves(x, y, w, h):
    """The two taps on a chart: its left half changes the colour, its right half the chart style."""
    half = w // 2
    return zones(colour=[x, y, half, h], chart=[x + half, y, w - half, h])


# What the wearer can have a slot do, in the order the edit screen shows it: name, title, and the action in zones().
# The ids are 100001 onwards: Zepp keeps those for a face's own choices. Add new ones at the end.
CHOICES = [
    dict(name=name, id=100001 + i, title=title, action=zones(**{action: []})[0]["action"] if action else None)
    for i, (name, title, action) in enumerate((
        ("compass", "Compass", "compass"), ("barometer", "Barometer", "barometer"), ("cycling", "Cycling", "bike"),
        ("timer", "Timer", "countdown"), ("alarm", "Alarm", "alarm"), ("calendar", "Calendar", "calendar"),
        ("weather", "Weather", "weather"), ("music", "Music", "music"), ("sunrise", "Sunrise", "sunrise"),
        ("steps", "Steps", "steps"), ("heart", "Heart", "heart"), ("battery", "Battery", "battery"),
        ("nothing", "Nothing", None)))]
# The watch has no button on its edit screen, so the face says how to leave it.
EDIT_HINT = ("Press a button on", "the right to save")


def slots(**rects):
    """Tap areas whose action the wearer can change, and what each starts as.

    They are numbered in order. The watch files the choices under those numbers, so add new ones at the end."""
    return [dict(id=101 + i, rect=rect, start=start, shift=inward(rect)) for i, (start, rect) in enumerate(rects.items())]


def inward(rect):
    """How far sideways a slot's picture and name must move for the name to clear the round edge."""
    x, y, w, h = rect
    middle, step = x + w / 2, 1 if x + w / 2 < 233 else -1
    for shift in range(0, max(1, (w - 88) // 2 + 1)):
        if math.hypot(233 - (middle + step * shift - step * 42), y + h - 8 - 233) <= 228:
            break
    return step * shift


# The outer edge switches the seconds dot. These go all the way round and are listed first,
# so that they lie beneath the face's other tap areas, which win wherever the two meet.
EDGE = [zone for rect in ([130, 0, 206, 50], [336, 0, 130, 110], [406, 110, 60, 246], [336, 356, 130, 110],
                          [130, 416, 206, 50], [0, 356, 130, 110], [0, 110, 60, 246], [0, 0, 130, 110])
        for zone in zones(seconds=rect)]


# What a tap on the place for time in range goes through. The badge, on a face with a ring there, is the
# disc that covers the ring while another figure is shown.
FIGURES = ["tir", "iob", "reservoir"]


# Positions are screen pixels. Text entries are [centre x, centre y, width, size];
# arcs are [centre x, centre y, radius, start, end, width], 0 degrees at 12 o'clock.
LAYOUTS = {
    "chrono": dict(
        title="PR Chrono", appId=1142888,
        fonts=dict(time=(88, "Regular"), bg=88, small=26, pct=26), timeFaded=False,
        time=dict(centre=74, themed=True), date=[174, 129, 180, 29], dateAccent=False, longDate=False,
        weather=[265, 112], weatherSize=34, temperature=[332, 129, 72],
        bg=dict(x=239, centre=192), arrow=[358, 192], arrowSize=40,
        delta=[102, 175, 90, 32], age=[104, 210, 110, 28], ageAccent=False,
        chart=dict(x=94, y=238, w=272, h=79, clip=212), figures=FIGURES, badge=dict(x=233, y=386, r=48),
        watchArc=[233, 233, 214, 238, 302, 7], phoneArc=[233, 233, 214, 122, 58, 7],
        tirArc=[233, 386, 45, 0, 360, 5], stepRing=[126, 367, 44, 0, 360, 5], heartRing=[340, 367, 44, 0, 360, 5],
        steps=[126, 380, 84], heart=[340, 380, 60], watchText=[57, 272, 76], phoneText=[411, 272, 76, 25],
        tirText=[233, 379, 90, 30], tirPrefix="", tirAccent=False, secondHand=234,
        zones=chart_halves(84, 232, 298, 92) + zones(figure=[184, 338, 98, 96]),
        slots=slots(timer=[113, 40, 240, 100], cycling=[84, 140, 298, 92], steps=[84, 324, 100, 90],
                    heart=[282, 324, 100, 90]),
    ),
    "glass": dict(
        title="PR Glass", appId=1142887,
        fonts=dict(time=(80, "Bold"), bg=88, small=29, pct=28), timeFaded=True,
        time=dict(centre=90, themed=True), date=[178, 137, 180, 28], dateAccent=False, longDate=False,
        weather=[268, 119], weatherSize=34, temperature=[336, 137, 70],
        bg=dict(x=243, centre=197), arrow=[372, 197], arrowSize=44,
        delta=[104, 178, 92, 34], age=[104, 214, 110, 28], ageAccent=True,
        chart=dict(x=50, y=254, w=366, h=84, clip=232),
        figures=FIGURES, badge=dict(x=233, y=394, r=45),
        watchArc=[233, 233, 225, 286, 324, 7], phoneArc=[233, 233, 225, 74, 36, 7],
        tirArc=[233, 394, 38, 0, 360, 6], stepRing=None, heartRing=None,
        steps=[133, 375, 90], heart=[378, 375, 56], watchText=[184, 40, 76], phoneText=[314, 40, 76, 28],
        tirText=[233, 385, 72, 27], tirPrefix="", tirAccent=False, secondHand=226,
        zones=chart_halves(50, 246, 366, 100) + zones(figure=[184, 346, 98, 88]),
        slots=slots(alarm=[110, 56, 123, 98], weather=[233, 56, 123, 98], timer=[50, 154, 366, 92],
                    steps=[60, 346, 124, 88], heart=[282, 346, 124, 88]),
    ),
    "aura": dict(
        title="PR Aura", appId=1142865,
        fonts=dict(time=(80, "Regular"), bg=112, small=30, pct=28), timeFaded=False,
        time=dict(centre=88, themed=True), date=[172, 143, 184, 29], dateAccent=False, longDate=False,
        weather=[264, 125], weatherSize=34, temperature=[334, 143, 72],
        bg=dict(x=238, centre=206), arrow=[388, 200], arrowSize=64,
        delta=[80, 184, 92, 34], age=[80, 222, 112, 29], ageAccent=False,
        chart=dict(x=42, y=251, w=378, h=94, clip=212), figures=FIGURES,
        watchArc=None, phoneArc=None,
        tirArc=[233, 233, 225, 0, 360, 9], stepRing=None, heartRing=None,
        steps=[165, 370, 100], heart=[338, 370, 64], watchText=[184, 406, 84], phoneText=[317, 406, 84, 28],
        tirText=[233, 36, 180, 28], tirPrefix="TIR ", tirAccent=True, secondHand=225,
        zones=chart_halves(52, 250, 362, 94) + zones(figure=[143, 0, 180, 68]),
        slots=slots(alarm=[113, 68, 120, 88], timer=[233, 68, 120, 88], steps=[96, 344, 137, 90],
                    heart=[233, 344, 137, 90]),
    ),
    "curves": dict(
        title="PR Curves", appId=1142897,
        fonts=dict(time=(80, "Light"), bg=88, small=29, pct=26), timeFaded=False,
        time=dict(centre=64, themed=False), date=[178, 118, 180, 28], dateAccent=False, longDate=False,
        weather=[268, 100], weatherSize=32, temperature=[334, 118, 70],
        bg=dict(x=242, centre=202), arrow=[374, 208], arrowSize=48,
        delta=[100, 184, 90, 36], age=[99, 220, 110, 28], ageAccent=False,
        chart=dict(x=62, y=246, w=342, h=64, clip=230), figures=FIGURES, badge=dict(x=233, y=392, r=48),
        watchArc=None, phoneArc=None,
        tirArc=[233, 392, 44, 0, 360, 4], stepRing=None, heartRing=None,
        steps=[134, 368, 90], heart=[378, 368, 56], watchText=[149, 409, 72], phoneText=[340, 409, 72, 25],
        tirText=[233, 384, 80, 28], tirPrefix="", tirAccent=False, secondHand=229,
        zones=chart_halves(58, 244, 350, 88) + zones(figure=[184, 338, 98, 92]),
        slots=slots(calendar=[113, 36, 120, 104], weather=[233, 36, 120, 104], alarm=[58, 144, 350, 100],
                    steps=[68, 334, 114, 88], heart=[284, 334, 114, 88]),
    ),
    "dial": dict(
        title="PR Dial", appId=1142898,
        fonts=dict(time=(66, "Light"), bg=86, small=24, pct=24), timeFaded=False,
        time=dict(centre=414, themed=False), date=[176, 52, 170, 28], dateAccent=False, longDate=False,
        weather=[264, 35], weatherSize=32, temperature=[326, 52, 60],
        bg=dict(x=233, centre=121), arrow=[233, 286], arrowSize=46,
        delta=[156, 286, 90, 38], age=[319, 286, 110, 28], ageAccent=False,
        chart=dict(x=110, y=170, w=246, h=74, clip=200), figures=FIGURES,
        watchArc=[233, 222, 176, 286, 318, 5], phoneArc=[233, 222, 176, 74, 42, 5],
        tirArc=[233, 222, 150, 232, 128, 4], stepRing=None, heartRing=None,
        steps=[61, 304, 80], heart=[414, 304, 56], watchText=[48, 196, 66], phoneText=[418, 196, 66, 24],
        tirText=[233, 336, 170, 29], tirPrefix="TIR ", tirAccent=True, secondHand=229,
        zones=chart_halves(104, 166, 258, 88) + zones(figure=[121, 256, 224, 92]),
        slots=slots(heart=[352, 254, 98, 88], steps=[16, 254, 98, 88], alarm=[121, 350, 112, 98],
                    timer=[233, 350, 112, 98]),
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
        sized(self.im, self.im.width // S, self.im.height // S).save(path)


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


def curves_background(c, t, ring):
    c.im.paste((7, 10, 13, 255), (0, 0, W, W))
    outer = circle(233, 233, 228)
    panel = blend((36, 45, 53), t["top"], 0.22), blend((19, 25, 31), t["bottom"], 0.3)
    for cap in (circle(233, -330, 475), circle(233, 797, 475)):
        raised(c.im, soften(ImageChops.multiply(outer, cap), 12), *panel)
    middle = ImageChops.subtract(ImageChops.subtract(outer, circle(233, -330, 483)), circle(233, 797, 483))
    sunken(c.im, soften(middle, 12), *well_colours(t))
    sunken(c.im, circle(233, 392, 50), *well_colours(t))
    c.arc(233, 392, 44, 0, 360, 4 if ring == "TIR" else 1.5, DIM)
    c.text(233, 413, ring, 22, t["accent"])
    for x, y, kind, size, colour in ((84, 366, "steps", 20, t["accent"]), (344, 366, "heart", 20, HR),
                                     (105, 407, "watch", 21, t["accent"]), (292, 407, "phone", 21, PHONE)):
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


def background(name, t, path, ring="TIR"):
    """ring names the figure in the ring. For any but time in range it is a plain circle, and only its disc is saved."""
    c = Canvas(colour=(0, 0, 0, 255))
    if name == "curves":
        curves_background(c, t, ring)
    elif name == "dial":
        dial_background(c, t)
    elif name == "chrono":
        c.radial(blend(t["inner"], (0, 0, 0), 0.5), (0, 0, 0))
        for i in range(60):
            a, long = i * 6, i % 5 == 0
            c.arc(233, 233, 228 if long else 229.5, a - 0.35, a + 0.35, 9 if long else 5, GREY if long else DIM)
        c.arc(233, 233, 214, 238, 302, 7, DIM)
        c.arc(233, 233, 214, 58, 122, 7, DIM)
        for cx, cy, r in ((126, 367, 44), (233, 386, 45), (340, 367, 44)):
            c.dot(cx, cy, r + 3, (6, 16, 18))
            c.arc(cx, cy, r, 0, 360, 1.5 if cx == 233 and ring != "TIR" else 5, DIM)
        c.icon("watch", 54, 242, 26, t["accent"])
        c.icon("phone", 412, 242, 26, PHONE)
        c.icon("steps", 126, 351, 20, t["mid"])
        c.icon("heart", 340, 351, 20, HR)
        c.text(233, 410, ring, 22, t["accent"])
        c.arc(358, 192, 30, 0, 360, 2.5, t["deep"])
    elif name == "glass":
        c.radial(t["inner"], blend(t["inner"], (0, 0, 0), 0.82))
        c.arc(233, 233, 225, 286, 324, 7, DIM)
        c.arc(233, 233, 225, 36, 74, 7, DIM)
        c.icon("watch", 134, 39, 24, t["accent"])
        c.icon("phone", 263, 39, 24, PHONE)
        c.card(42, 156, 424, 238, 30, t["top"], t["bottom"], t["edge"])
        c.dot(372, 197, 30, blend(t["bottom"], (0, 0, 0), 0.3))
        c.card(34, 245, 432, 347, 26, chart_backdrop(t), chart_backdrop(t), blend(t["edge"], (0, 0, 0), 0.4))
        for x0, x1, kind in ((56, 182, "steps"), (300, 404, "heart")):
            c.card(x0, 353, x1, 397, 22, t["top"], t["bottom"], t["edge"])
            c.icon(kind, x0 + 24, 375, 20, HR if kind == "heart" else t["accent"])
        c.dot(233, 394, 44, blend(t["bottom"], (0, 0, 0), 0.5))
        c.arc(233, 394, *((38, 0, 360, 6, DIM) if ring == "TIR" else (43, 0, 360, 1.5, t["edge"])))
        c.text(233, 412, ring, 22, t["accent"])
    else:
        c.radial(t["inner"], (0, 0, 0))
        c.arc(233, 233, 225, 0, 360, 9, DIM)
        for x, y, kind, size, colour in ((108, 370, "steps", 20, t["accent"]), (295, 370, "heart", 20, HR),
                                         (134, 406, "watch", 23, t["accent"]), (264, 406, "phone", 23, PHONE)):
            c.icon(kind, x, y, size, colour)
    if ring != "TIR":
        x, y, r = (LAYOUTS[name]["badge"][key] for key in "xyr")
        c.im.putalpha(circle(x, y, r))
        c.im = c.im.crop([v * S for v in (x - r, y - r, x + r, y + r)])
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
        sized(fill, w, height).save(folder / f"{names[i] if names else c}.png")
    return width, height


def colon(folder, size, colour, weight):
    f = font(size, weight)
    glyphs(folder, size, colour, weight=weight, chars=":", names=["colon"])
    return round(Image.open(folder / "colon.png").width / scale)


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
    size = round(size * scale)
    folder.mkdir(parents=True, exist_ok=True)
    for i in range(29):
        icon = Image.open(ICONS / f"{i}.png").convert("RGBA")
        icon = icon.resize((round(icon.width * size / icon.height), size), Image.LANCZOS)
        solid = icon.convert("RGB").point(lambda v: min(255, v * 4)).convert("L")
        icon.putalpha(ImageChops.darker(solid, icon.getchannel("A")))
        icon.save(folder / f"{i}.png")


def choice_icon(name, colour):
    """A 44 px line picture of a choice, for the edit screen."""
    c = Canvas(44, 44)
    if name in ("steps", "heart", "battery"):
        c.icon({"battery": "watch"}.get(name, name), 22, 22, 34, colour)
        return c.im
    d = ImageDraw.Draw(c.im)
    P = lambda *v: [x * S for x in v]
    disc = lambda r, x, y: P(x - r, y - r, x + r, y + r)
    polar = lambda r, a, x, y: (x + r * math.sin(math.radians(a)), y - r * math.cos(math.radians(a)))
    line = dict(fill=colour + (255,), width=round(2.6 * S))
    ring = lambda x, y, r: d.ellipse(disc(r, x, y), outline=colour + (255,), width=round(2.6 * S))
    dot = lambda x, y, r: d.ellipse(disc(r, x, y), fill=colour + (255,))
    if name == "compass":
        ring(22, 22, 18), d.polygon(P(29, 11, 25, 25, 15, 33, 19, 19), fill=colour + (255,))
    elif name == "barometer":
        d.arc(disc(18, 22, 24), 150, 390, **line), d.line(P(22, 24, 31, 14), **line), dot(22, 24, 3.4)
    elif name == "cycling":
        ring(11, 29, 8), ring(33, 29, 8)
        d.line(P(11, 29, 18, 16, 29, 16, 22, 29, 11, 29), joint="curve", **line), d.line(P(18, 16, 22, 29), **line)
        d.line(P(33, 29, 28, 11, 33, 11), joint="curve", **line)
    elif name == "timer":
        ring(22, 25, 15), d.line(P(22, 25, 22, 16), **line), d.line(P(17, 5, 27, 5), **line), d.line(P(22, 5, 22, 10), **line)
    elif name == "alarm":
        ring(22, 24, 14), d.line(P(22, 16, 22, 24, 28, 27), joint="curve", **line)
        d.line(P(5, 13, 13, 6), **line), d.line(P(39, 13, 31, 6), **line)
    elif name == "calendar":
        d.rounded_rectangle(P(5, 8, 39, 38), 4 * S, outline=colour + (255,), width=round(2.6 * S))
        d.line(P(5, 17, 39, 17), **line)
        for x in (14, 30):
            d.line(P(x, 4, x, 11), **line)
        for x, y in ((14, 24), (22, 24), (30, 24), (14, 31), (22, 31)):
            dot(x, y, 2)
    elif name == "weather":
        for x, y, r in ((15, 27, 8), (24, 21, 10), (32, 28, 7)):
            dot(x, y, r)
        d.rectangle(P(15, 26, 32, 35), fill=colour + (255,))
    elif name == "music":
        dot(13, 33, 5.5), dot(31, 29, 5.5)
        d.line(P(17, 33, 17, 11, 35, 7, 35, 29), joint="curve", **line)
    elif name == "sunrise":
        d.pieslice(disc(10, 22, 30), 180, 360, fill=colour + (255,)), d.line(P(4, 34, 40, 34), **line)
        for a in (-60, -30, 0, 30, 60):
            d.line(P(*polar(14, a, 22, 30), *polar(20, a, 22, 30)), **line)
    else:  # nothing
        ring(22, 22, 16), d.line(P(11, 33, 33, 11), **line)
    return c.im


def edit_pictures(folder, face, L, bright, soft):
    """The edit screen: a dim face with a hint, and for each slot its two frames and a picture of every choice.

    The pictures are as big as the slot, so that they sit the same whether the watch centres them or not.
    The hint goes where the chart is, which no slot covers and which the edit screen leaves empty."""
    folder.mkdir()
    c = Canvas()
    c.im = face.convert("RGB").point(lambda v: int(v * 0.45)).convert("RGBA").resize((W, W), Image.LANCZOS)
    for slot in L["slots"]:  # so that the face's own icons do not show through the choices
        x, y, w, h = slot["rect"]
        box = [round(v * S) for v in (x + 2, y + 2, x + w - 2, y + h - 2)]
        shade = Image.new("L", c.im.size, 0)
        ImageDraw.Draw(shade).rounded_rectangle(box, 13 * S, fill=235)
        c.im.paste((8, 14, 18, 255), (0, 0), shade)
    halves = [z["rect"] for z in L["zones"] if z["action"].get("run") in ("nextChartStyle", "nextTheme")]
    (x, y, _, h), w = halves[0], sum(rect[2] for rect in halves)
    for line, dy in zip(EDIT_HINT, (-14, 14)):
        c.text(x + w / 2, y + h / 2 + dy, line, 23, WHITE)
    c.save(folder / "background.png")
    Image.new("RGBA", (round(88 * scale), round(28 * scale)), (0, 0, 0, 0)).save(folder / "tip.png")
    pictures = {choice["name"]: sized(choice_icon(choice["name"], WHITE), 44, 44) for choice in CHOICES}
    for slot in L["slots"]:
        _, _, w, h = slot["rect"]
        out = folder / str(slot["id"])
        out.mkdir()
        for state, colour, width in (("on", bright, 3), ("off", soft, 1.5)):
            im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
            ImageDraw.Draw(im).rounded_rectangle([S, S, (w - 2) * S, (h - 2) * S], 14 * S, outline=colour + (255,), width=round(width * S))
            sized(im, w, h).save(out / f"{state}.png")
        for name, picture in pictures.items():
            im = Image.new("RGBA", (round(w * scale), round(h * scale)), (0, 0, 0, 0))
            im.alpha_composite(picture, (round(((w - 44) // 2 + slot["shift"]) * scale), round(((h - 44) // 2 - 12) * scale)))
            im.save(out / f"{name}.png")


def pictures(name, L, screen):
    """Draw a face's pictures for one screen. Returns the sizes, in layout pixels, that the layout needs."""
    global scale
    target, preview, _ = SCREENS[screen]
    scale = screen / 466
    images = VARIANTS / name / "assets" / target / "images"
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
        if L.get("badge"):
            background(name, t, folder / "iob.png", "IOB")
            background(name, t, folder / "reservoir.png", "RES")
    glyphs(images / "white" / "time", time_size, WHITE, weight=weight)
    colon(images / "white", time_size, WHITE, weight)
    glyphs(images / "aod" / "time", time_size, (160, 160, 160), weight=weight)
    colon(images / "aod", time_size, (160, 160, 160), weight)
    arrows(images / "aod" / "arrow", L["arrowSize"], (150, 150, 150))
    for folder, colour in (("bg", WHITE), ("bg_low", LOW), ("bg_high", HIGH), ("bg_aod", (170, 170, 170)),
                          ("bg_old", (116, 128, 132)), ("bg_aod_old", (88, 88, 88))):
        _, bg_h = glyphs(images / folder, sizes["bg"], colour, weight="Bold", chars=digits + ["."], names=digits + ["dot"])
    _, small_h = glyphs(images / "small", sizes["small"], WHITE, chars=digits + ["°", "-", "--"], names=digits + ["degree", "minus", "none"])
    weather_icons(images / "weather", L["weatherSize"])
    if L["secondHand"]:
        hand = Canvas(12, L["secondHand"] + 6)
        if name != "chrono":  # crosses themed arcs and rings, so white with a dark edge
            hand.dot(6, 6, 6, (0, 0, 0))
            hand.dot(6, 6, 4.5, WHITE)
        else:
            hand.dot(6, 6, 5.5, THEMES[0]["accent"])
        hand.save(images / "second.png")

    edit_pictures(images / "edit", Image.open(images / "t0" / "background.png"), L, THEMES[0]["accent"], GREY)
    if not thumbnail.exists():
        Image.open(images / "t0" / "background.png").resize((preview, preview), Image.LANCZOS).save(thumbnail)
    scale = 1
    return time_w, time_h, colon_w, bg_h, small_h, pct_h


def enlarge(name):
    """Make a face's 480x480 pictures from its finished 466x466 ones, for the faces that draw their own.

    The thumbnail is left out: tools/draw-faces.sh makes it for each screen."""
    (small, _, _), (large, preview, _) = SCREENS[466], SCREENS[480]
    source, out = (VARIANTS / name / "assets" / target / "images" for target in (small, large))
    thumbnail = out / "preview.png"
    kept = thumbnail.read_bytes() if thumbnail.exists() else None
    shutil.rmtree(out, ignore_errors=True)
    for path in sorted(source.rglob("*.png")):
        im = Image.open(path).convert("RGBA")
        to = out / path.relative_to(source)
        to.parent.mkdir(parents=True, exist_ok=True)
        im.resize((round(im.width * 480 / 466), round(im.height * 480 / 466)), Image.LANCZOS).save(to)
    if kept:
        thumbnail.write_bytes(kept)
    else:
        Image.open(source / "preview.png").resize((preview, preview), Image.LANCZOS).save(thumbnail)


def build(name, L):
    root = VARIANTS / name
    time_w, time_h, colon_w, bg_h, small_h, pct_h = [pictures(name, L, screen) for screen in SCREENS][0]

    layout = {k: v for k, v in L.items() if k not in ("title", "appId", "fonts", "timeFaded", "weatherSize")}
    layout["time"] = dict(y=round(L["time"]["centre"] - time_h / 2), w=time_w, colon=colon_w, themed=L["time"]["themed"])
    layout["bg"] = dict(x=L["bg"]["x"], y=round(L["bg"]["centre"] - bg_h / 2), height=bg_h)
    if "badge" in L:
        layout["badge"] = [L["badge"]["x"] - L["badge"]["r"], L["badge"]["y"] - L["badge"]["r"]]
    layout["smallHeight"], layout["pctHeight"] = small_h, pct_h
    layout["zones"] = EDGE + L["zones"]
    layout["choices"] = CHOICES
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
        "app": {"appId": 0, "appName": "", "appType": "watchface", "version": {"code": 5, "name": "2.3.0"},
                "vender": "paulr", "description": "", "icon": "", "cover": []},
        "permissions": [],
        "runtime": {"apiVersion": {"compatible": "1.0.0", "target": "1.0.0", "minVersion": "1.0.0"}},
        "targets": {},
        "i18n": {},
        "defaultLanguage": "en-US",
        "debug": False,
    }
    app["app"].update(appId=L["appId"], appName=L["title"], description=L["title"],
                      icon="images/preview.png", cover=["images/preview.png"])
    # designWidth is the layout's: px() in the code scales it to the screen.
    app["targets"] = {target: {
        "module": {"watchface": {"path": f"watchface/{name}/index", "main": 1, "editable": 1, "lockscreen": 1},
                   "app-side": {"path": "app-side/index"}},
        "platforms": [{"name": f"{watch} {i}", "deviceSource": source}
                      for watch, sources in watches.items() for i, source in enumerate(sources, 1)],
        "designWidth": 466} for target, _, watches in SCREENS.values()}
    app["i18n"] = {"en-US": {"name": L["title"]}}
    (root / "app.json").write_text(json.dumps(app, indent=2) + "\n")
    print(name, "done")


if __name__ == "__main__":
    import sys
    for name in sys.argv[1:] or LAYOUTS:
        build(name, LAYOUTS[name])
