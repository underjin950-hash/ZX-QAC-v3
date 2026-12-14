# ZX-QAC v4.1.3

Native CPU image processing for document cleanup, OCR preprocessing and automated optical inspection. Use C ABI 3.0.0 from C, C++ or C#, or the zxqac 4.1.0 Python wheel.

[Product and pricing](https://underjin950-hash.github.io/ZX-QAC-v3/) · [Evaluation release](https://github.com/underjin950-hash/ZX-QAC-v3/releases/tag/v4.1.3-eval) · [Installation](https://underjin950-hash.github.io/ZX-QAC-v3/docs/installation.html) · [Public support](https://github.com/underjin950-hash/ZX-QAC-v3/issues)

## Try a local workflow

[Watch the 21-second demo](https://underjin950-hash.github.io/ZX-QAC-v3/lab/walkthrough.mp4) or [build the C client](lab/README.md). The [sample ZIP](https://underjin950-hash.github.io/ZX-QAC-v3/lab/ZX-QAC-Image-Lab.zip) includes an optional Python image front end, two synthetic inputs and three reference outputs generated with the v4.1.3 C library on Apple Silicon. The SDK is downloaded separately.

| Synthetic input | SDK output |
| --- | --- |
| ![Uneven light](lab/sheet.png) | ![Binary image for OCR](lab/ocr.png) |
| ![Surface with scratches](lab/surface.png) | ![Bright and dark feature mask](lab/aoi.png) |

These examples were built by the publisher. We invite developers to [volunteer for a prototype evaluation](https://github.com/underjin950-hash/ZX-QAC-v3/issues/new?template=pilot.md). Do not post confidential material. You may also evaluate privately without registration.

## Measurements

Across 226 archived OpenCV timing comparisons per x64 host, geometric mean speedups were 2.76× on Windows and 2.59× on Linux. On each, 222 had direct output checks and four were timing only. Mac results are standalone. [Methods and data](https://underjin950-hash.github.io/ZX-QAC-v3/docs/benchmark.html) · [Recalculate](docs/verify-timings.py)

## Licensing

The [v4.1.3 evaluation terms](docs/evaluation-4.1.3.txt) cover internal technical evaluation. Production use, SaaS, redistribution and OEM use require separate written rights. The repository name and root v3 license refer to the earlier benchmark release. [Archived v3 overview](https://github.com/underjin950-hash/ZX-QAC-v3/blob/ba90dae77286e808a1264748b5f69e0a98ecb5bc/README.md)
