# ZX-QAC v4.1.3

Native CPU image processing for document cleanup, OCR preprocessing and automated optical inspection. Use C ABI 3.0.0 from C, C++ or C#, or the zxqac 4.1.0 Python wheel.

[Product and pricing](https://underjin950-hash.github.io/ZX-QAC-v3/) · [Evaluation release](https://github.com/underjin950-hash/ZX-QAC-v3/releases/tag/v4.1.3-eval) · [Installation](https://underjin950-hash.github.io/ZX-QAC-v3/docs/installation.html) · [Public support](https://github.com/underjin950-hash/ZX-QAC-v3/issues)

## Try a local workflow

[Compare sample outputs](lab/interactive.html) · [Review measurements and limitations](docs/field-check.html) · [Prepare a local evaluation note](docs/pilot.html)

[Watch the 21-second demo](https://underjin950-hash.github.io/ZX-QAC-v3/lab/walkthrough.mp4) or [build the C client](lab/README.md). The [sample ZIP](https://underjin950-hash.github.io/ZX-QAC-v3/lab/ZX-QAC-Image-Lab.zip) includes an optional Python image front end, two synthetic inputs and three reference outputs generated with the v4.1.3 C library on Apple Silicon. The SDK is downloaded separately.

| Synthetic input | SDK output |
| --- | --- |
| ![Uneven light](lab/sheet.png) | ![Binary image for OCR](lab/ocr.png) |
| ![Surface with scratches](lab/surface.png) | ![Bright and dark feature mask](lab/aoi.png) |

These examples were built by the publisher. We invite developers to [volunteer for a prototype evaluation](https://github.com/underjin950-hash/ZX-QAC-v3/issues/new?template=pilot.md). Do not post confidential material. You may also evaluate privately without registration.

## ZX-QAC v4.1.3 benchmarks

[Results and raw data](BENCHMARK_RESULTS.md) · [Apple Silicon benchmark ZIP](docs/ZX-QAC-v4.1.3-PublicBenchmark-macOS-arm64.zip) · [Verify timings](docs/verify-timings.py)

The Mac client requires macOS 27.2+ and the extracted v4.1.3 evaluation kit. Choose the kit directory when prompted. This ad hoc signed client includes source for a local build. It checks the SDK library hash before running.

Across 222 output-checked cases per x64 host, the geometric mean of OpenCV median time divided by ZX-QAC median time was 2.72× on Windows and 2.57× on Linux. The separate Mac test compares three full processing paths with vImage.

## Licensing

The [v4.1.3 evaluation terms](docs/evaluation-4.1.3.txt) cover internal technical evaluation. Production use, SaaS, redistribution and OEM use require separate written rights. The repository name and root v3 license refer to the earlier benchmark release. [Archived v3 overview](https://github.com/underjin950-hash/ZX-QAC-v3/blob/ba90dae77286e808a1264748b5f69e0a98ecb5bc/README.md)
