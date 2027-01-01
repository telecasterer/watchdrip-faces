#!/bin/sh
# Draw the still pictures for the watchdrip.org listings: both designs, and the colours to choose from.
# Needs what draw-faces.sh needs, and numpy. Usage: tools/draw-listing-pictures.sh FOLDER [FACE...]
set -eu
repo=$(cd "$(dirname "$0")/.." && pwd)
folder=$1; shift
[ $# -gt 0 ] || set -- chrono glass aura curves dial radar skeleton winter
mkdir -p "$folder"
for name in "$@"; do "$repo/tools/build-variant.sh" "$name" assemble; done
printf '%s\n' "$@" | xargs -P 4 -I NAME python3 "$repo/tools/draw/render.py" listing "$folder" NAME
rm -rf "$repo/build"
