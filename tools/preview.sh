#!/bin/sh
# Make fresh preview QR codes, saved as qr/<face>.png.
# Usage: tools/preview.sh [face ...]    (no faces given: all of them)
set -u
tools=$(cd "$(dirname "$0")" && pwd)
[ $# -gt 0 ] || set -- chrono glass aura curves dial radar skeleton winter
failed=""
for face in "$@"; do
    echo "== $face"
    "$tools/build-variant.sh" "$face" preview || failed="$failed $face"
done
echo
ls -l "$tools/../qr"/*.png 2>/dev/null
[ -z "$failed" ] || { echo "Failed:$failed" >&2; exit 1; }
