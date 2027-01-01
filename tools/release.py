#!/usr/bin/env python3
"""Build the installable packages and their QR codes for the web page in docs/.

Usage: tools/release.py [face ...]    (no faces given: all of them)
Needs zeus (logged in), Node.js and Pillow.

Each code is a watchface:// link to a small JSON file in docs/install/, which
names the package, the devices it suits and the picture the Zepp app shows for
it. The package is the watch part of what zeus builds, as a zip. zeus gives it
two days to be installed; that is a field in its app.json, which this changes,
along with its mode, so that the copy on the web page keeps working (the method
is that of https://github.com/nailujx86/zeppos-release-action).
"""
import io
import json
import shutil
import subprocess
import sys
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image

REPO = Path(__file__).resolve().parent.parent
FACES = ("chrono", "glass", "aura", "curves", "dial", "radar", "skeleton", "winter")
SITE = "telecasterer.github.io/watchdrip-faces"  # change this if you fork
NEVER = 2147483647
# zeus builds one package for each kind of screen and processor. The GTR 4 has its own.
SUFFIX = {("466x466", "ZPS"): "", ("466x466", "NXP"): "-gtr4"}


def suffix(entry):
    platform = entry["platforms"][0]
    screen, processor = platform["screenResolution"], platform["cpuPlatform"]
    if screen != "466x466":
        width = screen.split("x")[0]
        return f"-{width}" if processor == "ZPS" else f"-{width}-{processor.lower()}"
    return SUFFIX[screen, processor]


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
    assets = REPO / "variants" / face / "assets"
    app = json.loads((REPO / "variants" / face / "app.json").read_text())["app"]
    docs = REPO / "docs"
    for folder in ("packages", "install"):
        (docs / folder).mkdir(parents=True, exist_ok=True)
    shutil.copy(assets / "gtr-4" / "images" / "preview.png", docs / "install" / f"{face}.png")
    for target, shape in (("gts-4", "square"), ("bip-max", "tall")):  # the rectangular designs have their own pictures
        shutil.copy(assets / target / "images" / "preview.png", docs / "install" / f"{face}-{shape}.png")
    with zipfile.ZipFile(zab) as bundle:
        built = json.loads(bundle.read("manifest.json"))["zpks"]
        kinds = sorted(suffix(entry) for entry in built)
        if len(set(kinds)) < len(kinds) or not set(SUFFIX.values()) <= set(kinds):
            sys.exit(f"{face}: expected one package for each of {sorted(SUFFIX.values())}, got {kinds}")
        for entry in built:
            name = face + suffix(entry)
            with zipfile.ZipFile(io.BytesIO(bundle.read(entry["name"]))) as zpk:
                package = patched_device(zpk.read("device.zip"))
            picture = face + ("-square" if "-390" in name else "-tall" if "-432" in name else "")
            (docs / "packages" / f"pr-{name}.zip").write_bytes(package)
            with zipfile.ZipFile(io.BytesIO(package)) as watch_part:
                sources = [p["deviceSource"] for p in json.loads(watch_part.read("app.json"))["platforms"]]
            reply = {"appid": app["appId"], "name": app["appName"], "updated_at": int(time.time()),
                     "url": f"https://{SITE}/packages/pr-{name}.zip",
                     "preview": f"https://{SITE}/install/{picture}.png", "devicesources": sources}
            (docs / "install" / f"{name}.json").write_text(json.dumps(reply, indent=2) + "\n")
            qr_code(f"watchface://{SITE}/install/{name}.json", docs / "codes" / f"{name}.png")
            print(f"{face}: docs/packages/pr-{name}.zip, {len(package) // 1024} KB")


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
