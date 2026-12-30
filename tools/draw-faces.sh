#!/bin/sh
# Redraw the thumbnails and docs/faces.png. Needs Node.js, Python with Pillow and the Ubuntu font.
set -eu
repo=$(cd "$(dirname "$0")/.." && pwd)
for name in chrono glass aura curves dial radar skeleton winter; do "$repo/tools/build-variant.sh" "$name" assemble; done
python3 "$repo/tools/draw/render.py"
rm -rf "$repo/build"
