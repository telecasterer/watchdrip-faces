#!/bin/sh
# Assemble a face with the shared code and run zeus on it.
# Usage: tools/build-variant.sh chrono|glass|aura|curves|dial|winter|radar|skeleton [build|preview|assemble] [466|480|480-older|390|390-older|390-active|432]
# preview also saves its QR code as qr/<face>.png. It is for 466x466 watches unless another screen is given: 480, or
# 480-older for the Balance, Cheetah Pro and GTR 3 Pro; 390 for the rectangular Active 2 and
# Bip 6, 390-older for the GTS 3, GTS 4 and rectangular Cheetah, 390-active for the Active, or 432 for the Bip Max. Those are saved as qr/<face>-<screen>.png. assemble only gathers
# the files in build/<face>, for tools/draw-faces.sh.
set -eu
repo=$(cd "$(dirname "$0")/.." && pwd)
name=${1:?face name: chrono, glass, aura, curves, dial, winter, radar or skeleton}
command=${2:-build}
screen=${3:-466}
case "$screen" in
    466) target=gtr-4; code=$name ;;
    480|480-older) target=gtr-3-pro; code=$name-$screen ;;
    390|390-older|390-active) target=gts-4; code=$name-$screen ;;
    432) target=bip-max; code=$name-$screen ;;
    *) echo "no such screen: $screen" >&2; exit 1 ;;
esac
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
# A preview is one code, for one kind of processor, so it leaves out the watches with the other kind.
if [ "$command" = preview ]; then
    python3 - "$out/app.json" "$target" "$screen" <<'PY'
import json, sys
path, name, screen = sys.argv[1:]
OLDER = {"GTR 4", "GTR 3 Pro", "Cheetah Pro", "Cheetah Pro Kelvin Kiptum", "GTR 4 new", "Balance", "GTS 3", "GTS 4", "Cheetah (square)"}  # the watches with an NXP processor
kind = lambda watch: "older" if watch in OLDER else "active" if watch == "Active" else ""
app = json.load(open(path))
if name not in app["targets"]:
    sys.exit(f"this face is not made for {screen} watches")
target = app["targets"][name]
target["platforms"] = [p for p in target["platforms"]
                       if kind(p["name"].rsplit(" ", 1)[0]) == screen.partition("-")[2]]
json.dump(app, open(path, "w"), indent=2)
PY
fi
cd "$out"
if [ "$command" != preview ]; then
    # every screen the face has goes into the one file
    targets=$(python3 -c 'import json, sys; print(",".join(json.load(open(sys.argv[1]))["targets"]))' "$out/app.json")
    exec zeus "$command" -t "$targets"
fi
# script(1) keeps zeus writing to a terminal while its output is also recorded.
script -q -e -c "zeus preview -t $target" "$out/preview.log"
python3 "$repo/tools/save_qr.py" "$out/preview.log" "$code"
