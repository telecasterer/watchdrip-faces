#!/bin/sh
# Draw the GIFs for the watchdrip.org listings, which change between the round and rectangular designs. Needs what draw-faces.sh needs.
# Usage: tools/draw-listing-gifs.sh FOLDER FACE...
set -eu
repo=$(cd "$(dirname "$0")/.." && pwd)
folder=$1; shift
mkdir -p "$folder"
for name in "$@"; do "$repo/tools/build-variant.sh" "$name" assemble; done
printf '%s\n' "$@" | xargs -P 4 -I NAME python3 "$repo/tools/draw/render.py" listing "$folder" NAME
rm -rf "$repo/build"
