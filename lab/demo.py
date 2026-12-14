"""Run a local image through the compiled ZX-QAC C client."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from PIL import Image, ImageOps

root = Path(__file__).resolve().parent
exe = root / ("qac-lab.exe" if sys.platform == "win32" else "qac-lab")
p = argparse.ArgumentParser(description=__doc__)
p.add_argument("mode", choices=["flatten", "ocr", "aoi", "verify"])
p.add_argument("input", type=Path, nargs="?")
p.add_argument("output", type=Path, nargs="?")
a = p.parse_args()
if not exe.is_file():
    p.error("Build qac-lab beside demo.py first.")

def process(mode, path):
    with Image.open(path) as image:
        w, h = image.size
        if min(w, h) < 33 or max(w, h) > 8192 or w * h > 33554432:
            p.error("Use 33 to 8192 pixels per side, at most 32 Mi pixels.")
        gray = ImageOps.exif_transpose(image).convert("L")
    pixels = gray.tobytes()
    result = subprocess.run([str(exe), mode, *map(str, gray.size)],
                            input=pixels, stdout=subprocess.PIPE, check=True)
    if len(result.stdout) != len(pixels):
        sys.exit("Unexpected frame length")
    return sha256(pixels).hexdigest(), sha256(result.stdout).hexdigest(), Image.frombytes("L", gray.size, result.stdout)

if a.mode == "verify":
    if a.input or a.output:
        p.error("verify takes no other arguments")
    lines = (root / "vectors.txt").read_text(encoding="ascii").splitlines()[1:]
    if [row.split()[0] for row in lines] != ["flatten", "ocr", "aoi"]:
        sys.exit("Incomplete reference vectors")
    for line in lines:
        mode, source, target = line.split()
        path = root / ("surface.png" if mode == "aoi" else "sheet.png")
        before, after, output = process(mode, path)
        with Image.open(root / (mode + ".png")) as fixture:
            same = fixture.size == output.size and fixture.convert("L").tobytes() == output.tobytes()
        if (before, after) != (source, target) or not same:
            sys.exit(f"{mode} differs from the Apple Silicon reference. Input {before}, output {after}")
        print(mode, "pixel match", after)
else:
    if not a.input or not a.output or a.output.suffix.lower() != ".png":
        p.error("Supply an input image and a new .png output path.")
    _, digest, result = process(a.mode, a.input)
    with a.output.open("xb") as new:
        result.save(new, "PNG")
    print("Gray8 SHA-256", digest)
