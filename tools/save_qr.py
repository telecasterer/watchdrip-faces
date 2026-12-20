#!/usr/bin/env python3
"""Save the QR code in the output of `zeus preview` as qr/<face>.png.

Usage: tools/save_qr.py <log file> <face>   (needs Pillow)
"""
import re
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/ubuntu/Ubuntu[wdth,wght].ttf"
# Each character is two squares, one above the other: (top is white, bottom is white)
BLOCKS = {"█": (1, 1), "▀": (1, 0), "▄": (0, 1), " ": (0, 0)}
SCALE = 8


def read(text):
    """The rows of the last QR code in the text, and its expiry time."""
    text = re.sub(r"\x1b\[[0-9;?]*[A-Za-z]", "", text).replace("\r", "")
    codes, rows = [], []
    for line in text.split("\n") + [""]:
        if len(line) >= 21 and set(line) <= set(BLOCKS):
            rows.append(line)
        else:
            if len(rows) >= 11:
                codes.append(rows)
            rows = []
    expiry = re.findall(r"expire on (\d{4}-\d\d-\d\d \d\d:\d\d)", text)
    return (codes[-1] if codes else None), (expiry[-1] if expiry else "unknown")


def save(rows, expiry, face, path):
    width = max(len(row) for row in rows)
    squares = Image.new("L", (width, 2 * len(rows)), 255)
    for y, row in enumerate(rows):
        for x, char in enumerate(row):
            for half, white in enumerate(BLOCKS[char]):
                squares.putpixel((x, 2 * y + half), 255 if white else 0)
    # The terminal's first half row is its dark background, not part of the code.
    if squares.crop((0, 0, width, 1)).getextrema() == (0, 0):
        squares = squares.crop((0, 1, width, squares.height))
    code = squares.resize((width * SCALE, squares.height * SCALE), Image.NEAREST)
    margin = 4 * SCALE
    image = Image.new("L", (code.width + 2 * margin, code.height + 2 * margin + 40), 255)
    image.paste(code, (margin, margin))
    try:
        font = ImageFont.truetype(FONT, 20)
    except OSError:
        font = ImageFont.load_default()
    ImageDraw.Draw(image).text((image.width // 2, image.height - 30), f"{face}: scan before {expiry}",
                               font=font, fill=0, anchor="mm")
    path.parent.mkdir(exist_ok=True)
    image.save(path)


def main():
    log, face = sys.argv[1], sys.argv[2]
    rows, expiry = read(Path(log).read_text(encoding="utf-8", errors="replace"))
    if not rows:
        sys.exit("No QR code found, so none was saved.")
    path = Path(__file__).resolve().parent.parent / "qr" / f"{face}.png"
    save(rows, expiry, face, path)
    print(f"QR code saved to {path}")


if __name__ == "__main__":
    main()
