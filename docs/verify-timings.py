"""Recalculate the OpenCV-timed geometric means from archived benchmark CSVs."""

import csv
from pathlib import Path
from statistics import geometric_mean

data_directory = Path(__file__).resolve().parent
for platform, filename in (
    ("Windows x64", "windows_x86_64_bench.csv"),
    ("Linux x64", "ubuntu_x86_64_bench.csv"),
):
    with (data_directory / filename).open(newline="", encoding="ascii") as stream:
        rows = list(csv.DictReader(stream))
    comparative_rows = [row for row in rows if row["axis"] != "Axis0_Pool"]
    self_timing_rows = len(rows) - len(comparative_rows)
    speedups = [float(row["speedup_p50"]) for row in comparative_rows]
    print(
        f"{platform} | {len(comparative_rows)} OpenCV timing rows | "
        f"{self_timing_rows} ZX-QAC self-timing row | geometric mean {geometric_mean(speedups):.2f}x"
    )

with (data_directory / "macos_arm64_bench.csv").open(newline="", encoding="ascii") as stream:
    native_rows = list(csv.DictReader(stream))
print(f"macOS ARM64 | {len(native_rows)} standalone native timing rows")
