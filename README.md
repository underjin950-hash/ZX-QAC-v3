# ZX-QAC v4.1.3-Final

ZX-QAC is a native image-processing SDK for morphological filters, OCR preprocessing, and automated optical inspection (AOI).

## Measured performance

| Platform or workload | Result |
| --- | --- |
| Windows x64 benchmark suite | 2.75× geometric-mean speedup, up to 14.12× |
| Linux x64 benchmark suite | 2.58× geometric-mean speedup, up to 8.21× |
| 4K OCR single-pass pipeline | Over 90% less memory traffic |
| macOS ARM64 Python, 4K BGR888 OCR with a preallocated output | 1.966 ms p50 / 508.7 FPS |

The Windows and Linux suite summaries include 227 rows per OS. Each has 222 direct OpenCV output comparisons, including floating-point comparisons with a tolerance. The macOS results are standalone measurements.

## Showcase and evaluation

- [Live showcase](https://underjin950-hash.github.io/ZX-QAC-v3/)
- [Download the ZeroSource-Eval ZIP](https://github.com/underjin950-hash/ZX-QAC-v3/releases/download/v4.1.3-eval/ZX-QAC-v4.1.3-ZeroSource-Eval-CleanRC.zip)

Unzip the archive. On Python 3.10+, run `python -m pip install numpy <path-to-your-platform-wheel> && python eval_quickstart.py` from the extracted directory, substituting the wheel path for your platform.
