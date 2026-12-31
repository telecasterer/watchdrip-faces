#!/bin/sh
# Assemble a face with the shared code and run zeus on it.
# Usage: tools/build-variant.sh chrono|glass|aura|curves|dial|winter|radar|skeleton [build|preview|assemble] [466|480|480-older]
# preview also saves its QR code as qr/<face>.png. It is for 466x466 watches unless 480 is given (saved as
# qr/<face>-480.png), or 480-older for the Balance, Cheetah Pro and GTR 3 Pro; assemble only gathers the
# files in build/<face>, for tools/draw-faces.sh.
set -eu
repo=$(cd "$(dirname "$0")/.." && pwd)
name=${1:?face name: chrono, glass, aura, curves, dial, winter, radar or skeleton}
command=${2:-build}
screen=${3:-466}
case "$screen" in
    466) target=gtr-4; code=$name ;;
    480|480-older) target=gtr-3-pro; code=$name-$screen ;;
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
OLDER = {"GTR 4", "GTR 3 Pro", "Cheetah Pro", "Balance"}  # the watches with an NXP processor
app = json.load(open(path))
if name not in app["targets"]:
    sys.exit(f"this face is not made for {screen} watches")
target = app["targets"][name]
target["platforms"] = [p for p in target["platforms"]
                       if (p["name"].rsplit(" ", 1)[0] in OLDER) == screen.endswith("older")]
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
