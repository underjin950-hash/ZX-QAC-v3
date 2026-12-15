"""Recalculate ZX-QAC 4.1.3 benchmark tables. Run with Python 3.8+."""
import csv
import hashlib
from pathlib import Path
from statistics import geometric_mean, median
from math import isfinite

folder = Path(__file__).resolve().parent
def load(name, digest=None):
    p = folder / name
    if digest and hashlib.sha256(p.read_bytes()).hexdigest() != digest:
        raise ValueError("Archived file changed: " + name)
    with p.open(newline="", encoding="ascii") as f:
        return list(csv.DictReader(f))

def check(condition, message):
    if not condition:
        raise ValueError(message)

for platform, name, digest in [
    ("Windows", "windows_x86_64_bench.csv", "a4500dec3f054622e2e4eb36f50eb149be53e569fa6a985b31aa8b65f65a7e1d"),
    ("Linux", "ubuntu_x86_64_bench.csv", "d83c5927675bde1bdab8618aad74fc87aea85f0a9248659bb0820439f67930ba"),
    ("Mac", "macos_arm64_bench.csv", "f30833c1b2b1689c85467d2ecdcfde8bcea985fe8d76d8d2fafb0b91633c184b"),
]:
    rows = load(name, digest)
    timed = [r for r in rows if r["axis"] != "Axis0_Pool"]
    check(len(rows) == 227 and len(timed) == 226, name)
    if platform == "Mac":
        check(all(float(r["cv_p50_ms"]) == 0 for r in timed), name)
        print("Mac archive: 226 standalone cases + 1 context comparison")
        continue
    # In these specific files, three BGR conversions and Bernsen lack parity checks.
    verified = [r for r in timed if r["format"] != "BGR888" and r["op"] != "adaptiveThresh_Bern"]
    check(len(verified) == 222 and all(int(r["mismatches"]) == 0 for r in verified), name)
    for label, subset in (("output-checked", verified), ("all timed", timed)):
        ratios = [float(r["cv_p50_ms"]) / float(r["zx_p50_ms"]) for r in subset]
        print(f"{platform} {label}: {sum(x > 1 for x in ratios)}/{len(subset)} faster, "
              f"geomean {geometric_mean(ratios):.2f}x, range {min(ratios):.2f} to {max(ratios):.2f}x")

for csv_name in ("v413_mac_samples.csv","v413_mac_replay.csv"):
    print(csv_name)
    samples = load(csv_name)
    check(len(samples) == 96, "Expected 96 pairs")
    for mode in ("single", "automatic"):
        for op in ("RGB888_dilate", "RGB888_gradient", "ARGBF32_dilate_keep_alpha"):
            pairs = [r for r in samples if r["mode"] == mode and r["operation"] == op]
            check([int(r["sample"]) for r in pairs] == list(range(1,17)), op)
            for i, r in enumerate(pairs):
                check((r["sdk"],r["width"],r["height"],r["kernel"]) == ("4.1.3","3840","2160","33"), op)
                check(r["first"] == ("vImage" if i % 2 else "QAC") and int(r["mismatched_bytes"]) == 0, op)
                check(all(isfinite(float(r[k])) and float(r[k]) > 0 for k in ("qac_ms","vimage_ms")), op)
            x,y = [median(float(r[k]) for r in pairs) for k in ("qac_ms","vimage_ms")]
            print(f"Mac {mode} {op}: {x:.3f} / {y:.3f} ms, 16 pairs verified")
