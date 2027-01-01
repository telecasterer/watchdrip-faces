#!/usr/bin/env python3
"""Measure the faces against DESIGN.md: tap areas, text size, contrast and always-on light.

Usage: python3 tools/check_faces.py [face ...]    (no faces given: all of them)
MUST lines break a rule and make it exit with 1; "aim" lines could be better.
Needs Node.js and Pillow. It draws the faces as tools/draw-faces.sh does, and changes nothing.
"""
import json
import math
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageStat

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "tools" / "draw"))
import render  # noqa: E402

FACES = ("chrono", "glass", "aura", "curves", "dial", "winter", "radar", "skeleton")
TAP_MUST, TAP_AIM, TAPS_MOST = 64, 88, 8   # pixels, pixels, areas besides the edge
TEXT_LEAST, FIGURE_LEAST = 22, 15          # font size; height of a drawn figure
CONTRAST_MUST, CONTRAST_AIM = 3, 4.5
AOD_MOST = 10                              # per cent of the screen lit
EDGE = "toggleSeconds"


SIZES = {466: (466, 466), 390: (390, 450), 432: (390, 464)}  # the round layout and the rectangular ones, in layout pixels
FILES = {466: "layout.js", 390: "layout-square.js", 432: "layout-tall.js"}


def layout(name, screen=466):
    text = (REPO / "variants" / name / "watchface" / name / FILES[screen]).read_text()
    return json.loads(re.search(r"LAYOUT = (.*);", text, re.S)[1])


def luminance(rgb):
    parts = [c / 255 / 12.92 if c / 255 <= 0.04045 else ((c / 255 + 0.055) / 1.055) ** 2.4 for c in rgb[:3]]
    return 0.2126 * parts[0] + 0.7152 * parts[1] + 0.0722 * parts[2]


def contrast(a, b):
    a, b = sorted((luminance(a), luminance(b)), reverse=True)
    return (a + 0.05) / (b + 0.05)


def taps(L):
    areas = [(next(iter(z["action"].values())), z["rect"]) for z in L["zones"]]
    main = [a for a in areas if a[0] != EDGE] + [(f"slot {s['start']}", s["rect"]) for s in L.get("slots", [])]
    if len(main) > TAPS_MOST:
        yield "aim", f"{len(main)} tap areas; {TAPS_MOST} or fewer leaves room to make them bigger"
    for name, (x, y, w, h) in main:
        if min(w, h) < TAP_AIM:
            yield ("MUST" if min(w, h) < TAP_MUST else "aim"), f"tap {name} is {w}x{h}"
    for i, (a, p) in enumerate(main):
        for b, q in main[:i]:
            if p[0] < q[0] + q[2] and q[0] < p[0] + p[2] and p[1] < q[1] + q[3] and q[1] < p[1] + p[3]:
                yield "MUST", f"taps {a} and {b} overlap"


def widgets(name, theme, screen):
    root = REPO / "build" / name
    out = subprocess.run(["node", str(REPO / "tools" / "draw" / "run.mjs"), str(root), name, str(theme)],
                         capture_output=True, text=True, check=True, timeout=60,
                         env={**os.environ, "SCREEN": str(screen)}).stdout
    return json.loads(out), root / "assets" / render.TARGETS[screen]


def text(name, theme, screen):
    """The colour, box and size of each piece of text, against the background drawn under it."""
    shown, assets = widgets(name, theme, screen)
    wide, high = SIZES[screen]
    under = Image.new("RGBA", (wide, high), (0, 0, 0, 255))
    for w in shown:
        if w["type"] == "IMG" and str(w.get("src", "")).endswith(("background.png", "front.png")):
            under.alpha_composite(Image.open(assets / w["src"]).convert("RGBA"), (int(w["x"]), int(w["y"])))
    for w in shown:
        if w["type"] == "TEXT" and w.get("text"):
            colour, size, what = tuple(w["color"] >> s & 255 for s in (16, 8, 0)), (w["text_size"], TEXT_LEAST), w["text"]
        elif w["type"] == "TEXT_IMG" or "/letters/" in str(w.get("src", "")):
            source = w["src"] if "src" in w else w["font_array"][8]
            image = Image.open(assets / source).convert("RGBA")
            solid = image.getchannel("A").point(lambda a: 255 if a > 200 else 0)
            if not solid.getbbox():
                continue
            colour = tuple(ImageStat.Stat(image.convert("RGB"), solid).median)
            letter = chr(int(Path(source).stem)) if "src" in w else "8"
            top, bottom = solid.getbbox()[1], solid.getbbox()[3]
            size = (bottom - top if letter.isdigit() else 99, FIGURE_LEAST)
            what = "/".join(Path(source).parts[1:-1])
            w = {**w, "h": w.get("h", image.height)}
        else:
            continue
        x, y = max(0, int(w["x"])), max(0, int(w["y"]))
        box = (x, y, min(wide, x + max(1, int(w["w"]))), min(high, y + max(1, int(w["h"]))))
        back = ImageStat.Stat(under.convert("RGB").crop(box)).median
        yield what, size, contrast(colour, back)


def readable(name, themes, screen):
    sizes, ratios = {}, {}
    for theme in range(themes):
        for what, size, ratio in text(name, theme, screen):
            what = re.sub(r"^t\d/", "", what)
            sizes[what] = min(size, sizes.get(what, size))
            ratios[what] = min((ratio, theme), ratios.get(what, (99, 0)))
    for what, (size, least) in sizes.items():
        if size < least:
            yield "aim", f"text '{what}' is {size} px; {least} is the least"
    for what, (ratio, theme) in ratios.items():
        if ratio < CONTRAST_AIM:
            yield ("MUST" if ratio < CONTRAST_MUST else "aim"), f"text '{what}' has contrast {ratio:.1f} in theme {theme}"


def always_on(name, screen):
    face = render.draw(name, aod=True, screen=screen).convert("L")
    area = math.pi * 233 ** 2 if screen == 466 else face.width * face.height
    lit = sum(face.histogram()[25:]) / area * 100
    if lit > AOD_MOST:
        yield "MUST", f"always-on display lights {lit:.0f}% of the screen; {AOD_MOST}% is the most"


def check(name):
    subprocess.run([str(REPO / "tools" / "build-variant.sh"), name, "assemble"], check=True)
    found = []
    for screen in SIZES:
        L = layout(name, screen)
        where = {466: "", 390: "rectangular: ", 432: "Bip Max: "}[screen]
        found += [(kind, where + line) for kind, line in
                  [*taps(L), *readable(name, len(L["themes"]), screen), *always_on(name, screen)]]
    return found


if __name__ == "__main__":
    names = sys.argv[1:] or FACES
    broken = 0
    with ThreadPoolExecutor(min(4, os.cpu_count() or 1)) as pool:
        for name, found in zip(names, pool.map(check, names)):
            must = [line for kind, line in found if kind == "MUST"]
            aim = [line for kind, line in found if kind == "aim"]
            broken += len(must)
            print(f"\n{name}: {len(must)} to fix, {len(aim)} could be better")
            for line in must:
                print(f"  MUST  {line}")
            for line in aim:
                print(f"  aim   {line}")
    sys.exit(1 if broken else 0)
