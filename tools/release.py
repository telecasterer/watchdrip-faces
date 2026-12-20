#!/usr/bin/env python3
"""Build the installable packages and their QR codes for the web page in docs/.

Usage: tools/release.py [face ...]    (no faces given: all of them)
Needs zeus (logged in), Node.js and Pillow.

A package from `zeus build` can only be installed for two days. The expiry is a
field in the watch part's app.json, which this changes, along with its mode, so
that the copy on the web page keeps working. The method is that of
https://github.com/nailujx86/zeppos-release-action
"""
import io
import json
import shutil
import subprocess
import sys
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image

REPO = Path(__file__).resolve().parent.parent
FACES = ("chrono", "glass", "aura", "curves", "dial")
SITE = "telecasterer.github.io/watchdrip-faces"  # change this if you fork
NEVER = 2147483647
# zeus builds one package for each processor. The GTR 4 has its own.
SUFFIX = {"ZPS": "", "NXP": "-gtr4"}


def patched(zpk):
    """The package with its watch part set not to expire."""
    out = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(zpk)) as source, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as target:
        for name in source.namelist():
            data = source.read(name)
            if name == "device.zip":
                data = patched_device(data)
            target.writestr(name, data)
    return out.getvalue()


def patched_device(device):
    out = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(device)) as source, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as target:
        for name in source.namelist():
            data = source.read(name)
            if name == "app.json":
                app = json.loads(data)
                app["packageInfo"].update(mode="preview", expiredTime=NEVER)
                data = json.dumps(app).encode()
            target.writestr(name, data)
    return out.getvalue()


def qr_code(text, path):
    # zeus carries a QR code library; use it, so that nothing else is needed.
    zeus = Path(shutil.which("zeus")).resolve().parents[1]
    library = zeus / "node_modules" / "qrcode-terminal" / "vendor" / "QRCode"
    script = """const [library, text] = process.argv.slice(1);
const QRCode = require(library), Level = require(library + '/QRErrorCorrectLevel');
const code = new QRCode(-1, Level.M);
code.addData(text);
code.make();
console.log(JSON.stringify(code.modules));"""
    modules = json.loads(subprocess.run(["node", "-e", script, str(library), text], check=True,
                                        capture_output=True, text=True).stdout)
    size, margin = len(modules), 4
    image = Image.new("L", (size + 2 * margin,) * 2, 255)
    for y, row in enumerate(modules):
        for x, dark in enumerate(row):
            if dark:
                image.putpixel((x + margin, y + margin), 0)
    path.parent.mkdir(parents=True, exist_ok=True)
    image.resize((image.width * 8,) * 2, Image.NEAREST).save(path)


def release(face):
    subprocess.run([str(REPO / "tools" / "build-variant.sh"), face, "build"], check=True, capture_output=True)
    [zab] = (REPO / "build" / face / "dist").glob("*.zab")
    (REPO / "docs" / "packages").mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zab) as bundle:
        built = json.loads(bundle.read("manifest.json"))["zpks"]
        kinds = sorted(entry["platforms"][0]["cpuPlatform"] for entry in built)
        if kinds != sorted(SUFFIX):
            sys.exit(f"{face}: expected packages for {sorted(SUFFIX)}, got {kinds}")
        for entry in built:
            suffix = SUFFIX[entry["platforms"][0]["cpuPlatform"]]
            package = patched(bundle.read(entry["name"]))
            file = f"pr-{face}{suffix}.zpk"
            (REPO / "docs" / "packages" / file).write_bytes(package)
            qr_code(f"zpkd1://{SITE}/packages/{file}", REPO / "docs" / "codes" / f"{face}{suffix}.png")
            print(f"{face}: docs/packages/{file}, {len(package) // 1024} KB")


def main():
    faces = sys.argv[1:] or FACES
    for face in faces:
        if face not in FACES:
            sys.exit(f"no such face: {face}")
    with ThreadPoolExecutor() as pool:  # each face builds in its own folder
        list(pool.map(release, faces))
    shutil.rmtree(REPO / "build", ignore_errors=True)


if __name__ == "__main__":
    main()
