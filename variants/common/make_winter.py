#!/usr/bin/env python3
"""Make the Winter face: artwork, layout and app files.

Winter is a ski and winter-holidays face. The sky follows the time of day (five skies), the
trend arrow is a skier, the chart is a snowy slope with a string of lights along its ridge, and
the batteries are a campfire (watch) and a mug of cocoa (phone).

It reuses the lettering and app-file code of make_art.py. Needs Pillow, numpy and the Ubuntu font.
Run: python3 variants/common/make_winter.py
"""
import json
import math
import random
import shutil
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_art as ma  # noqa: E402
from make_art import Canvas, S, W, blend, glyphs, colon, number, font  # noqa: E402

NAME = "winter"
WHITE = (255, 255, 255)
NAVY = (22, 40, 92)
RED, GOLD, SKIN, TROUSERS = (214, 40, 57), (246, 196, 74), (241, 201, 165), (127, 166, 255)

# The sky changes with the hour: [hour it starts, theme number]. Before the first, theme 0.
SKY = [[5, 1], [8, 2], [16, 3], [19, 4], [21, 0]]

PHASES = [  # night, dawn, day, golden hour, evening
    dict(sky=[(0, (6, 12, 36)), (.5, (24, 30, 80)), (.7, (46, 52, 110)), (1, (30, 34, 76))],
         orb=(394, 112, 13, (244, 238, 212)), stars=60, hz=(56, 62, 120), snow=(196, 208, 236),
         sub=(204, 212, 246), ink=WHITE, ink_ui=(46, 62, 120)),
    dict(sky=[(0, (40, 52, 112)), (.35, (92, 82, 140)), (.57, (146, 98, 140)), (.7, (236, 160, 150)), (1, (170, 150, 190))],
         orb=(96, 300, 20, (255, 214, 150)), stars=8, hz=(236, 164, 150), snow=(250, 230, 236),
         sub=(255, 228, 226), ink=WHITE, ink_ui=(78, 40, 80)),
    # a deeper blue than the mock-up, so that white lettering reads all the way down
    dict(sky=[(0, (28, 84, 168)), (.4, (44, 104, 180)), (.56, (52, 112, 188)), (.66, (140, 190, 236)), (1, (200, 224, 248))],
         orb=(394, 112, 14, (255, 226, 120)), stars=0, hz=(176, 210, 244), snow=(246, 250, 255),
         sub=(236, 246, 255), ink=NAVY, ink_ui=(24, 52, 110)),
    dict(sky=[(0, (54, 74, 156)), (.35, (100, 84, 156)), (.56, (146, 84, 124)), (.68, (240, 150, 110)), (1, (252, 206, 140))],
         orb=(340, 278, 20, (255, 170, 90)), stars=0, hz=(246, 176, 124), snow=(255, 238, 222),
         sub=(255, 232, 214), ink=WHITE, ink_ui=(76, 28, 32)),
    dict(sky=[(0, (16, 20, 62)), (.5, (64, 42, 110)), (.72, (172, 96, 126)), (1, (60, 50, 100))],
         orb=(84, 176, 12, (248, 236, 212)), stars=26, hz=(150, 90, 126), snow=(224, 214, 240),
         sub=(226, 214, 248), ink=WHITE, ink_ui=(60, 34, 90)),
]

CHART = dict(x=40, y=290, w=386, h=72, clip=232)
SNOW_TOP = CHART["y"] + CHART["h"]  # the chart's snow ends here, the picture's own snow begins
FRAMES = 10
ARROW = 140  # the skier's picture, in pixels

LAYOUT = dict(
    title="PR Winter", appId=1142901,
    fonts=dict(time=(84, "Light"), bg=70, small=28, pct=26), timeFaded=False,
    time=dict(centre=112, themed=False), date=[180, 50, 180, 28], dateAccent=True, longDate=False,
    weather=[270, 33], temperature=[336, 50, 66], weatherSize=32,
    bg=dict(x=176, centre=196), arrow=[344, 218], arrowSize=ARROW,
    delta=[118, 246, 84, 31], age=[212, 247, 110, 29], ageAccent=True,
    chart=CHART, watchArc=None, phoneArc=None, tirArc=None,
    watchText=[204, 404, 84], phoneText=[350, 404, 84, 26], phoneInk=True,
    tirText=None, tirPrefix="", tirAccent=False, secondHand=None,
    sky=SKY, lights=True, limits=False,
    batteryArt=dict(watch=[90, 354], phone=[240, 366], frames=FRAMES),
    zones=ma.zones(chart=[40, 268, 386, 88]),
    slots=ma.slots(alarm=[113, 60, 120, 90], timer=[233, 60, 120, 90], weather=[268, 152, 130, 114],
                   battery=[78, 356, 172, 88]),
)


# The rectangular design, in pixels of a 390x450 screen: a bigger glucose value and skier, and a slope from edge to edge.
SQUARE = {**LAYOUT, **dict(
    bgSize=82, time=dict(x=170, centre=94, themed=False), date=[142, 39, 178, 28], weather=[230, 23], temperature=[298, 39, 66],
    bg=dict(x=108, centre=170), arrow=[288, 202], arrowSize=160, delta=[62, 222, 76, 31], age=[150, 223, 104, 27],
    chart=dict(x=0, y=258, w=374, h=80, screen=390, label=14),
    watchText=[170, 406, 66], phoneText=[324, 406, 66, 25],
    batteryArt=dict(watch=[50, 350], phone=[212, 362], frames=FRAMES),
    zones=ma.zones(chart=[0, 250, 390, 92]),
    slots=ma.slots(ma.in_square, 195, alarm=[20, 54, 150, 82], timer=[170, 54, 150, 82], weather=[214, 142, 152, 104],
                   battery=[40, 346, 310, 92]),
)}
# Where the Bip Max's extra height goes, mostly in the chart: see SPREAD in make_art.py.
SPREAD = [(1, 2), (130, 3), (300, 6)]
# where each phase has its sun or moon there
SQUARE_ORBS = [(338, 104, 13), (52, 262, 18), (338, 104, 14), (326, 250, 18), (338, 104, 12)]
DROP = 28  # how much higher the ground is than on the round face


def mix(a, b, t):
    return blend(a, b, t)


def vgradient(stops):
    ys = np.linspace(0, 1, W)
    out = np.zeros((W, 3), np.float32)
    for c in range(3):
        out[:, c] = np.interp(ys, [s[0] for s in stops], [s[1][c] for s in stops])
    return Image.fromarray(np.repeat(out[:, None, :], W, 1).astype(np.uint8)).convert("RGBA")


def ridge(seed, base, amp, rough=.05, step=16):
    rnd = random.Random(seed)
    return [(x, base - amp * (.55 * math.sin(x / 61 + seed) + .3 * math.sin(x / 23 + seed * 2)
                              + rough * rnd.uniform(-.5, .5) + .5)) for x in range(-16, 484, step)]


def polygon(c, points, fill):
    layer = c.layer()
    ImageDraw.Draw(layer).polygon([(x * S, y * S) for x, y in points], fill=fill + (255,))
    c.add(layer)


def pine(c, x, y, h, colour, snow):
    w = h * .42
    for i in range(3):
        top = y - h + i * h * .28
        wide = w * (.55 + .25 * i)
        bottom = top + h * .42
        polygon(c, [(x, top), (x + wide, bottom), (x - wide, bottom)], colour)
        polygon(c, [(x, top), (x + wide * .55, top + (bottom - top) * .55), (x - wide * .55, top + (bottom - top) * .55)], snow)
    layer = c.layer()
    ImageDraw.Draw(layer).rectangle([(x - 2.5) * S, y * S, (x + 2.5) * S, (y + 8) * S], fill=(70, 46, 30, 255))
    c.add(layer)


def sky_background(i, p, path):
    c = Canvas(colour=(0, 0, 0, 255))
    c.im = vgradient(p["sky"])
    ox, oy, r, colour = p["orb"]
    # a soft halo, then the sun or moon
    halo = c.layer()
    d = ImageDraw.Draw(halo)
    for k, a in ((3.2, 26), (2.3, 44), (1.6, 70)):
        d.ellipse([(ox - r * k) * S, (oy - r * k) * S, (ox + r * k) * S, (oy + r * k) * S], fill=colour + (a,))
    c.add(halo)
    c.dot(ox, oy, r, colour)
    rnd = random.Random(2)
    for _ in range(p["stars"]):
        x, y = rnd.uniform(40, 426), rnd.uniform(18, 190)
        if (x - 233) ** 2 + (y - 233) ** 2 < 222 ** 2 and (x - ox) ** 2 + (y - oy) ** 2 > 900:
            c.dot(x, y, 1.2, WHITE)
    # distant hills: hardly darker than the horizon, so the chart's ridge is the only ridge to read
    far, near = mix(p["hz"], (70, 80, 130), .10), mix(p["hz"], (60, 70, 120), .16)
    for seed, base, amp, colour in ((3, 318, 16, far), (7, 332, 11, near)):
        points = ridge(seed, base, amp)
        polygon(c, points + [(484, 480), (-16, 480)], colour)
    # the picture's own snow: the ground under the chart, and a bank at each side
    snow = p["snow"]
    ground = vgradient([(0, snow), (SNOW_TOP / 466, snow), (1, mix(snow, (40, 50, 110), .16))])
    mask = Image.new("L", (W, W), 0)
    md = ImageDraw.Draw(mask)
    md.rectangle([0, SNOW_TOP * S, W, W], fill=255)
    for sign in (1, -1):
        x = lambda v: (233 + sign * (233 - v)) * S
        md.polygon([(x(0), 316 * S), (x(34), 326 * S), (x(78), 346 * S), (x(118), (SNOW_TOP + 1) * S), (x(0), (SNOW_TOP + 1) * S)], fill=255)
    c.im.paste(ground, (0, 0), mask)
    for x, y, h in ((92, 392, 28), (392, 392, 27)):  # wholly below SNOW_TOP, or the chart's snow cuts them
        pine(c, x, y, h, mix((18, 60, 54), p["hz"], .12), snow)
    ink = p["ink_ui"]
    c.icon("watch", 164, 404, 20, ink)
    c.icon("phone", 308, 404, 20, ink)
    c.save(path)


def square_sky(i, p, path):
    """The same scene on a rectangular screen."""
    w, h = ma.SQUARE_SIZE
    c = Canvas(w, h, colour=(0, 0, 0, 255))
    sky = vgradient(p["sky"])
    c.im = sky.crop((0, DROP * S, w * S, W)).resize((w * S, h * S))
    ox, oy, r = SQUARE_ORBS[i]
    oy = ma.lower(oy)
    halo = c.layer()
    for k, a in ((3.2, 26), (2.3, 44), (1.6, 70)):
        ImageDraw.Draw(halo).ellipse([(ox - r * k) * S, (oy - r * k) * S, (ox + r * k) * S, (oy + r * k) * S], fill=p["orb"][3] + (a,))
    c.add(halo)
    c.dot(ox, oy, r, p["orb"][3])
    rnd = random.Random(2)
    for _ in range(p["stars"]):
        x, y = rnd.uniform(14, 376), rnd.uniform(14, 190)
        if ma.in_square(x, y) and (x - ox) ** 2 + (y - oy) ** 2 > 900:
            c.dot(x, y, 1.2, WHITE)
    far, near = mix(p["hz"], (70, 80, 130), .10), mix(p["hz"], (60, 70, 120), .16)
    for seed, base, amp, colour in ((3, 318, 16, far), (7, 332, 11, near)):
        polygon(c, ridge(seed, base - DROP + ma.lower(SQUARE["chart"]["y"]) - SQUARE["chart"]["y"], amp) + [(484, 480), (-16, 480)], colour)
    top = ma.lower(SQUARE["chart"]["y"] + SQUARE["chart"]["h"])
    snow = p["snow"]
    ground = vgradient([(0, snow), (top / 466, snow), (1, mix(snow, (40, 50, 110), .16))]).crop((0, 0, w * S, h * S))
    c.im.paste(ground.crop((0, top * S, w * S, h * S)), (0, top * S))
    for x in (28, 364):
        pine(c, x, ma.lower(384), 36, mix((18, 60, 54), p["hz"], .12), snow)
    c.icon("watch", 126, ma.lower(406), 20, p["ink_ui"])
    c.icon("phone", 282, ma.lower(406), 20, p["ink_ui"])
    c.save(path)


def trend_pose(name):
    return {"Flat": ("flat", 0), "FortyFiveUp": ("up", 15), "SingleUp": ("up2", 25), "DoubleUp": ("up3", 35),
            "FortyFiveDown": ("down", -15), "SingleDown": ("down", -25), "DoubleDown": ("down2", -35),
            "None": ("idle", 0)}[name]


# Poses in the slope's own frame: u along the slope (forward), v up from the snow, in picture pixels.
# ankle, knee, hip, shoulder, head, elbow, hand, pole tip; "sweat" drops and "streaks" of speed
POSES = {
    "flat": dict(ankle=(0, 3), knee=(2, 14), hip=(-1, 25), shoulder=(1, 39), head=(3, 47), elbow=(7, 31), hand=(13, 24),
                 tip=(2, 0), sweat=0, streaks=0, spray=0),
    # three climbs, each with a longer stride, a deeper lean and a harder push on the pole
    "up": dict(back=((-9, 3), (-4, 14)), ankle=(4, 3), knee=(8, 14), hip=(-1, 25), shoulder=(4, 38), head=(8, 46),
               elbow=(9, 30), hand=(16, 25), tip=(11, 0), sweat=0, streaks=0, spray=0),
    "up2": dict(back=((-12, 3), (-6, 13)), ankle=(5, 3), knee=(10, 13), hip=(-2, 22), shoulder=(9, 33), head=(15, 41),
                elbow=(14, 25), hand=(21, 22), tip=(14, 0), sweat=0, streaks=0, spray=0),
    "up3": dict(back=((-16, 3), (-9, 11)), ankle=(7, 3), knee=(13, 11), hip=(-3, 18), shoulder=(12, 27), head=(20, 32),
                elbow=(18, 19), hand=(27, 16), tip=(19, 0), sweat=0, streaks=0, spray=0),
    # no reading: side-on like the others, relaxed, head dropped, leaning on both poles
    "idle": dict(ankle=(0, 3), knee=(1, 14), hip=(-2, 25), shoulder=(1, 38), head=(5, 44), elbow=(6, 30), hand=(11, 23),
                 tip=(11, 0), sweat=0, streaks=0, spray=0),
    "down": dict(ankle=(0, 3), knee=(7, 12), hip=(-4, 20), shoulder=(8, 32), head=(14, 39), elbow=(13, 23), hand=(21, 23),
                 tip=(-14, 2), sweat=0, streaks=3, spray=3),
    "down2": dict(ankle=(0, 3), knee=(10, 9), hip=(-8, 14), shoulder=(11, 21), head=(19, 25), elbow=(15, 13), hand=(24, 15),
                  tip=(-18, 3), sweat=0, streaks=5, spray=6),
}


def skier_image(name, snow, ink, size=ARROW, aod=False):
    c = Canvas(size, size)
    kind, ang = trend_pose(name)
    gx, gy = size * .46, size * (.70 if kind == "up3" else .76)
    a = math.radians(ang)
    ca, sa = math.cos(a), math.sin(a)
    t = math.tan(a)
    P = lambda *v: [q * S for q in v]
    colours = dict(jacket=RED, trousers=TROUSERS, boot=(40, 48, 84), ski=GOLD, skin=SKIN, pole=ink, hat=RED, goggle=(40, 48, 84))
    if aod:
        colours = {k: (150, 150, 150) for k in colours}
        colours.update(trousers=(110, 110, 110), boot=(90, 90, 90), ski=(130, 130, 130))
        snow = (90, 90, 90)
    # no platform: the skis alone show the slope
    d = ImageDraw.Draw(c.im)

    K = 1.3 * size / 104  # how large the skier is drawn

    def W(u, v):  # slope frame to picture, scaled
        u, v = u * K, v * K
        return gx + u * ca - v * sa, gy - u * sa - v * ca

    def limb(p, q, width, colour):
        (x0, y0), (x1, y1) = W(*p), W(*q)
        width *= K
        d.line(P(x0, y0, x1, y1), fill=colour + (255,), width=int(width * S))
        for x, y in ((x0, y0), (x1, y1)):
            d.ellipse(P(x - width / 2, y - width / 2, x + width / 2, y + width / 2), fill=colour + (255,))

    def disc(p, r, colour):
        x, y = W(*p)
        r *= K
        d.ellipse(P(x - r, y - r, x + r, y + r), fill=colour + (255,))

    def ski(u0, u1, colour):
        # a long thin ski with an upturned tip
        pts = [(u0, -.6), (u1 - 4, -.6), (u1 - 1, .6), (u1 + 1.5, 3.4), (u1 + .5, 4.2), (u1 - 2, 3), (u1 - 5, 3), (u0, 3)]
        # a thick ski with a dark edge, so it stands out from sky and snow alike
        d.polygon(P(*[q for u, v in pts for q in W(u, v)]), fill=colour + (255,), outline=colours["boot"] + (255,), width=int(1.1 * S))

    pose = POSES[kind]
    # speed: tapered streaks fading out behind the skier, and snow thrown up by the skis
    fade = (200, 200, 200) if aod else WHITE
    for i in range(pose["streaks"]):
        length = (30, 22, 36, 18, 26)[i % 5]
        v = 8 + i * 5.5 - (i % 2) * 2
        u_end = -14 - (i * 5) % 11
        layer = c.layer()
        ld = ImageDraw.Draw(layer)
        steps = 8
        for k in range(steps):
            f0, f1 = k / steps, (k + 1) / steps
            # the streak is thickest at the skier's end and fades to a point
            w0, w1 = 1.8 * K * f0 ** .8, 1.8 * K * f1 ** .8
            x0, y0 = W(u_end - length * (1 - f0), v)
            x1, y1 = W(u_end - length * (1 - f1), v)
            ld.polygon(P(x0, y0 - w0, x1, y1 - w1, x1, y1 + w1, x0, y0 + w0), fill=fade + (int(40 + 190 * f1),))
        c.add(layer)
    spray = c.layer()
    sd = ImageDraw.Draw(spray)
    rnd = random.Random(5)
    for i in range(pose["spray"]):
        u = -12 - i * 4 - rnd.uniform(0, 3)
        v = 2 + (i * 1.7) % 7 + rnd.uniform(0, 2)
        r = max(.8, 2.4 - i * .25) * K
        x, y = W(u, v)
        sd.ellipse(P(x - r, y - r, x + r, y + r), fill=mix(snow, WHITE, .6) + (int(240 - i * 22),))
    c.add(spray)
    d = ImageDraw.Draw(c.im)

    ankle, knee, hip, sh = pose["ankle"], pose["knee"], pose["hip"], pose["shoulder"]
    # the far arm and pole first, then the skis, legs, body, near arm
    limb(pose["hand"], pose["tip"], 1.5, colours["pole"])
    if "back" in pose:  # climbing: a stride, one leg and ski forward and the other pushing off behind
        (bax, bay), bknee = pose["back"]
        ski(bax - 19, bax + 19, colours["ski"])
        edge = colours["boot"]  # a thin dark edge, so the back leg stands out from the sky and the snow
        limb(bknee, hip, 7.6, edge)
        limb((bax, bay), bknee, 6.8, edge)
        limb((bax - 1, 1), (bax, bay), 5.2, edge)
        limb((bax - 1, 1), (bax, bay), 4.6, colours["boot"])
        limb((bax, bay), bknee, 5.2, colours["trousers"])
        limb(bknee, hip, 6, colours["trousers"])
        ski(ankle[0] - 19, ankle[0] + 19, colours["ski"])
    else:
        ski(-19, 19, colours["ski"])
    limb((ankle[0] - 1, 1), ankle, 4.6, colours["boot"])
    limb(ankle, knee, 5.2, colours["trousers"])
    limb(knee, hip, 6, colours["trousers"])
    # a torso that is wider at the shoulders than at the hips
    (hx, hy), (sx, sy) = W(*hip), W(*sh)
    nx, ny = sy - hy, hx - sx
    n = math.hypot(nx, ny) or 1
    nx, ny = nx / n, ny / n
    torso = [(hx + nx * 3.4 * K, hy + ny * 3.4 * K), (sx + nx * 4.6 * K, sy + ny * 4.6 * K), (sx - nx * 4.6 * K, sy - ny * 4.6 * K), (hx - nx * 3.4 * K, hy - ny * 3.4 * K)]
    d.polygon(P(*[q for pt in torso for q in pt]), fill=colours["jacket"] + (255,))
    disc(hip, 3.4, colours["jacket"])
    disc(sh, 4.6, colours["jacket"])
    limb(sh, pose["elbow"], 3.8, colours["jacket"])
    limb(pose["elbow"], pose["hand"], 3.4, colours["jacket"])
    disc(pose["hand"], 2.4, colours["boot"])
    # head with hat and goggles
    head = (pose["head"][0], pose["head"][1])
    hx2, hy2 = W(*head)
    disc(head, 4.8, colours["skin"])
    d.pieslice(P(hx2 - 5.4 * K, hy2 - 5.8 * K, hx2 + 5.4 * K, hy2 + 3.4 * K), 180, 360, fill=colours["hat"] + (255,))
    gxx, gyy = W(head[0] + 3.2, head[1] + .2)
    d.ellipse(P(gxx - 1.9 * K, gyy - 1.5 * K, gxx + 1.9 * K, gyy + 1.5 * K), fill=colours["goggle"] + (255,))
    d.ellipse(P(hx2 - 2.4 * K, hy2 - 8.6 * K, hx2 + 2.4 * K, hy2 - 3.8 * K), fill=WHITE + (255,))
    for i in range(pose["sweat"]):
        x, y = W(head[0] - 8 - i * 3, head[1] + 3 + i * 4)
        d.ellipse(P(x - 1.2, y - 1.8, x + 1.2, y + 1.4), fill=(127, 212, 255, 255))
    if kind == "idle":
        d.text(P(gx + 16, gy - 62), "z z", font=font(15 * size / 104, "Medium"), fill=colours["pole"] + (255,), anchor="lm")
    return c


def skiers(folder, snow, ink, aod=False, size=ARROW):
    folder.mkdir(parents=True, exist_ok=True)
    for name in ma.TRENDS:
        skier_image(name, snow, ink, size, aod).save(folder / f"{name}.png")


def chaikin(points, n=3):
    for _ in range(n):
        out = []
        for i in range(len(points)):
            a, b = points[i], points[(i + 1) % len(points)]
            out += [(a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75)]
        points = out
    return points


def fire_image(q, path, size=(64, 72)):
    """A campfire whose flames grow with the charge q (0 to 1) and end as embers."""
    c = Canvas(*size)
    cx, cy = size[0] / 2, size[1] - 16
    d = ImageDraw.Draw(c.im)
    glow = c.layer()
    gd = ImageDraw.Draw(glow)
    if q > .05:
        for r, a in ((34, 22), (26, 36), (18, 56)):
            k = .5 + .5 * q
            gd.ellipse([(cx - r * k) * S, (cy - 8 - r * .6 * k) * S, (cx + r * k) * S, (cy - 8 + r * .8 * k) * S], fill=(255, 150, 60, a))
    c.add(glow)
    d = ImageDraw.Draw(c.im)

    def flame(x, h, w, colour, tilt=0):
        pts = [(0, -h), (w * .45, -h * .62), (w, -h * .22), (w * .7, 0), (-w * .7, 0), (-w, -h * .22), (-w * .45, -h * .62)]
        pts = [((x + px + tilt * (-py) / max(h, 1)) * S, (cy + 4 + py) * S) for px, py in chaikin(pts)]
        d.polygon(pts, fill=colour + (255,))

    # a faint outline of the full-size fire, as the mug's outline shows a full mug
    ghost = [(0, -50), (18 * .45, -50 * .62), (18, -50 * .22), (18 * .7, 0), (-18 * .7, 0), (-18, -50 * .22), (-18 * .45, -50 * .62)]
    ghost = [((cx + px) * S, (cy + 4 + py) * S) for px, py in chaikin(ghost)]
    d.line(ghost + [ghost[0]], fill=(110, 130, 185, 150), width=int(1.3 * S), joint="curve")
    if q > .08:
        h, w = 12 + 38 * q, 7 + 11 * q
        flame(cx - 5 * q, h * .8, w * .7, (240, 90, 40), -.12)
        flame(cx + 6 * q, h * .7, w * .65, (240, 90, 40), .15)
        flame(cx, h, w, (252, 150, 46))
        flame(cx, h * .62, w * .55, (255, 218, 110))
    for sx in (1, -1):
        d.line([(cx - 17 * sx) * S, (cy + 12) * S, (cx + 15 * sx) * S, (cy + 5) * S], fill=(92, 58, 38, 255), width=int(5 * S))
        d.ellipse([(cx + 15 * sx - 2.6) * S, (cy + 5 - 2.6) * S, (cx + 15 * sx + 2.6) * S, (cy + 5 + 2.6) * S], fill=(150, 104, 70, 255))
    if q < .5:
        for i in range(int(2 + 6 * (1 - q))):
            d.ellipse([(cx - 12 + i * 4) * S, (cy + 1 - (i % 2) * 2) * S, (cx - 9 + i * 4) * S, (cy + 3.6 - (i % 2) * 2) * S], fill=(255, 120, 60, 255))
    if q < .2:
        for i in range(3):
            d.arc([(cx - 4 + i * 3) * S, (cy - 30 + i * 9) * S, (cx + 4 + i * 3) * S, (cy - 18 + i * 9) * S], 90, 270,
                  fill=(150, 150, 165, 255), width=int(1.6 * S))
    c.save(path)


def cocoa_image(q, path, size=(56, 60)):
    """A mug of cocoa that fills with the charge q (0 to 1), steaming above half."""
    c = Canvas(*size)
    d = ImageDraw.Draw(c.im)
    cx, top, bottom = 24, 22, 58
    x0, x1 = cx - 20, cx + 20
    level = bottom - (bottom - top - 5) * q
    d.rounded_rectangle([x0 * S, top * S, x1 * S, bottom * S], 6 * S, fill=(238, 240, 246, 255), outline=NAVY + (255,), width=int(1.8 * S))
    if q > .06:
        d.rounded_rectangle([(x0 + 3) * S, min(level, bottom - 6) * S, (x1 - 3) * S, (bottom - 3) * S], 3 * S, fill=(112, 62, 42, 255))
    d.arc([(x1 - 5) * S, (top + 6) * S, (x1 + 11) * S, (top + 22) * S], -90, 90, fill=NAVY + (255,), width=int(2.8 * S))
    if q > .6:
        for dx in (-8, 0, 8):
            d.ellipse([(cx + dx - 3.4) * S, (level - 3) * S, (cx + dx + 3.4) * S, (level + 3.4) * S], fill=WHITE + (255,))
    if q > .4:
        for dx in (-8, 2, 12):
            for off in (0, 9):
                d.arc([(cx + dx - 3) * S, (top - 20 + off) * S, (cx + dx + 3) * S, (top - 8 + off) * S], 90 + 180 * (off // 9), 270 + 180 * (off // 9),
                      fill=(160, 170, 190, 255), width=int(1.6 * S))
    c.save(path)


def tag_colour(background, p, x=CHART["x"], y=CHART["y"]):
    """White or the phase's ink for the chart's hours label, whichever shows up better on the sky."""
    sky = Image.open(background).convert("L").crop((x, y - 4, x + 40, y + 20)).resize((1, 1), Image.BOX).getpixel((0, 0))
    return WHITE if sky < 128 else p["ink_ui"]


def value_pictures(images, size):
    """The glucose value's digits. Returns their height."""
    digits = [str(i) for i in range(10)]
    for folder, colour in (("bg", WHITE), ("bg_low", ma.LOW), ("bg_high", ma.HIGH), ("bg_aod", (170, 170, 170)),
                           ("bg_old", (116, 128, 132)), ("bg_aod_old", (88, 88, 88))):
        _, height = glyphs(images / folder, size, colour, weight="Bold", chars=digits + ["."], names=digits + ["dot"])
    return height


def build_square(layout):
    """The rectangular design. layout is the round one, whose sizes and colours it shares."""
    L, images = ma.fit_square(SQUARE), ma.square_start(NAME)
    for i, p in enumerate(PHASES):
        square_sky(i, p, images / f"t{i}" / "background.png")
        skiers(images / f"t{i}" / "arrow", p["snow"], p["ink"], size=L["arrowSize"])
    skiers(images / "aod" / "arrow", (90, 90, 90), (150, 150, 150), aod=True, size=L["arrowSize"])
    bg_h = value_pictures(images, L["bgSize"])
    ma.edit_pictures(images / "edit", Image.open(images / "t0" / "background.png"), L, ma.THEMES[0]["accent"], ma.GREY)
    ma.square_thumbnail(images)
    own = {k: v for k, v in L.items() if k in layout and k not in ("time", "bg")}
    time_h = Image.open(images / "white" / "time" / "0.png").height
    own["time"] = {**layout["time"], "x": L["time"]["x"], "y": round(L["time"]["centre"] - time_h / 2)}
    own["bg"] = dict(x=L["bg"]["x"], y=round(L["bg"]["centre"] - bg_h / 2), height=bg_h)
    own["themes"] = [{**t, "tag": number(tag_colour(images / f"t{i}" / "background.png", p, L["chart"]["label"], L["chart"]["y"]))}
                     for i, (t, p) in enumerate(zip(layout["themes"], PHASES))]
    ma.square_finish(images)
    ma.write_square(NAME, {**layout, **own, "size": ma.SQUARE_SIZE}, "make_winter.py")


def build():
    root = ma.VARIANTS / NAME
    images = root / "assets" / "gtr-4" / "images"
    thumbnail = images / "preview.png"
    kept = thumbnail.read_bytes() if thumbnail.exists() else None
    shutil.rmtree(images, ignore_errors=True)
    images.mkdir(parents=True)
    if kept:
        thumbnail.write_bytes(kept)
    L = LAYOUT
    digits = [str(i) for i in range(10)]
    time_size, weight = L["fonts"]["time"]
    sizes = L["fonts"]
    for i, p in enumerate(PHASES):
        folder = images / f"t{i}"
        sky_background(i, p, folder / "background.png")
        skiers(folder / "arrow", p["snow"], p["ink"])
        glyphs(folder / "pct", sizes["pct"], p["ink_ui"], chars=digits + ["%"], names=digits + ["percent"])
    time_w, time_h = glyphs(images / "white" / "time", time_size, WHITE, weight=weight)
    colon_w = colon(images / "white", time_size, WHITE, weight)
    glyphs(images / "aod" / "time", time_size, (160, 160, 160), weight=weight)
    colon(images / "aod", time_size, (160, 160, 160), weight)
    skiers(images / "aod" / "arrow", (90, 90, 90), (150, 150, 150), aod=True)
    bg_h = value_pictures(images, sizes["bg"])
    _, small_h = glyphs(images / "small", sizes["small"], WHITE, chars=digits + ["°", "-", "--"], names=digits + ["degree", "minus", "none"])
    ma.weather_icons(images / "weather", L["weatherSize"])
    for i in range(FRAMES):
        q = (i + .5) / FRAMES
        fire_image(q, images / "battery" / "fire" / f"{i}.png")
        cocoa_image(q, images / "battery" / "cocoa" / f"{i}.png")

    ma.edit_pictures(images / "edit", Image.open(images / "t0" / "background.png"), L, ma.THEMES[0]["accent"], ma.GREY)

    layout = {k: v for k, v in L.items() if k not in ("title", "appId", "fonts", "timeFaded", "weatherSize")}
    layout["time"] = dict(y=round(L["time"]["centre"] - time_h / 2), w=time_w, colon=colon_w, themed=False)
    layout["bg"] = dict(x=L["bg"]["x"], y=round(L["bg"]["centre"] - bg_h / 2), height=bg_h)
    layout["smallHeight"], layout["pctHeight"] = small_h, 21
    layout["themes"] = [dict(accent=number(p["sub"]), mid=number(p["hz"]), ring=number(p["sub"]), line=number(mix(p["ink_ui"], (110, 140, 205), .4)),
                             backdrop=0, snow=number(p["snow"]), ink=number(p["ink_ui"]),
                             tag=number(tag_colour(images / f"t{i}" / "background.png", p)))
                        for i, p in enumerate(PHASES)]
    layout["choices"] = ma.CHOICES
    ma.write_face(NAME, layout, "index", "layout", "make_winter.py")
    ma.write_app(NAME, L["title"], L["appId"])
    if not thumbnail.exists():
        Image.open(images / "t2" / "background.png").resize((314, 314), Image.LANCZOS).save(thumbnail)
    ma.enlarge(NAME)
    for target in ma.SQUARES:
        ma.use_square(target, SPREAD)
        build_square(layout)
    ma.use_square("gts-4")
    print(NAME, "done")


if __name__ == "__main__":
    build()
