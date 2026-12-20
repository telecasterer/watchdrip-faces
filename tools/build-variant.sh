#!/bin/sh
# Assemble a face variant with the shared code and run zeus on it.
# Usage: tools/build-variant.sh ice-tir [build|preview]
set -eu
repo=$(cd "$(dirname "$0")/.." && pwd)
name=${1:?variant name}
command=${2:-build}
[ -d "$repo/variants/$name" ] || { echo "no such variant: $name" >&2; exit 1; }
out="$repo/build/$name"
rm -rf "$out"
mkdir -p "$out/watchface"
cp -r "$repo/app.js" "$repo/package.json" "$repo/app-side" "$repo/shared" "$repo/utils" "$out/"
cp -r "$repo/watchface/gtr-4" "$out/watchface/"
cp -r "$repo/variants/$name/app.json" "$repo/variants/$name/assets" "$out/"
cp -r "$repo/variants/$name/watchface/." "$out/watchface/"
# code shared between variants, for those that import it
[ -d "$repo/variants/common/watchface" ] && cp -r "$repo/variants/common/watchface/." "$out/watchface/"
cd "$out"
exec zeus "$command" -t gtr-4
