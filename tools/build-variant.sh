#!/bin/sh
# Assemble a face with the shared code and run zeus on it.
# Usage: tools/build-variant.sh chrono|glass|aura|curves|dial [build|preview|assemble]
# preview also saves its QR code as qr/<face>.png; assemble only gathers the
# files in build/<face>, for tools/draw-faces.sh.
set -eu
repo=$(cd "$(dirname "$0")/.." && pwd)
name=${1:?face name: chrono, glass, aura, curves or dial}
command=${2:-build}
[ -d "$repo/variants/$name" ] || { echo "no such variant: $name" >&2; exit 1; }
out="$repo/build/$name"
rm -rf "$out"
mkdir -p "$out/watchface"
cp -r "$repo/app.js" "$repo/package.json" "$repo/app-side" "$repo/shared" "$repo/utils" "$out/"
cp -r "$repo/variants/$name/app.json" "$repo/variants/$name/assets" "$out/"
cp -r "$repo/variants/$name/watchface/." "$out/watchface/"
# code shared by the faces
cp -r "$repo/variants/common/watchface/." "$out/watchface/"
[ "$command" != assemble ] || exit 0
cd "$out"
[ "$command" = preview ] || exec zeus "$command" -t gtr-4
# script(1) keeps zeus writing to a terminal while its output is also recorded.
script -q -e -c "zeus preview -t gtr-4" "$out/preview.log"
python3 "$repo/tools/save_qr.py" "$out/preview.log" "$name"
