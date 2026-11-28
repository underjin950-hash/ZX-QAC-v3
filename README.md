# ZX-QAC v3 — High-Performance Image Morphology for ARM64

**A specialized CPU image-morphology engine for high-resolution vision pipelines. Available for acquisition discussions.**

ZX-QAC v3 is a native C++20 engine with a C11 ABI, optimized for ARM64 NEON and validated internally on Apple Silicon. It targets flat rectangular 2D morphological filtering in applications such as industrial inspection, document imaging and machine vision.

## Performance highlights

Selected internal measurements on Apple M6, using a corrected Apple Accelerate vImage equal-thread (12-worker) comparison harness, 33 × 33 kernels.

| Workload | vImage | ZX-QAC v3 | Speedup |
|---|---:|---:|---:|
| 4K RGB888 morphological gradient | 7.872 ms | 1.393 ms | **5.65×** |
| 4K RGB888 dilation | 3.653 ms | 0.677 ms | **5.39×** |
| 24MP grayscale U8 morphological gradient | — | 0.892 ms | **4.52×** |
| 4K ARGB8888 gradient, alpha preserved | 7.082 ms | 1.810 ms | **3.91×** |
| 4K ARGB8888 dilation, alpha preserved | 3.800 ms | 1.142 ms | **3.33×** |
| 4K ARGBF32 dilation, alpha preserved | 24.292 ms | 8.140 ms | **2.98×** |

Zero output mismatches were reported for these measured comparisons. The 24MP baseline time is omitted because the supplied summary reports the speedup rather than the direct timing.

## Public Benchmark Preview (Apple Silicon macOS)

A standalone, offline benchmark-only preview (**`v3.0.0-preview.1`**, Apple Silicon macOS `arm64` only) is **now available for public download** on GitHub Releases for three fixed 4K (`3840×2160`), `33 × 33` workloads:

- 4K RGB888 dilation (`33 × 33`)
- 4K RGB888 morphological gradient (`33 × 33`)
- 4K ARGBF32 dilation, preserving alpha (`33 × 33`)

- **Release page:** [ZX-QAC v3 — Public Benchmark Preview (`v3.0.0-preview.1`)](https://github.com/underjin950-hash/ZX-QAC-v3--/releases/tag/v3.0.0-preview.1)
- **Direct download:** [`ZX-QAC-v3-PublicBenchmark-macOS-arm64.zip`](https://github.com/underjin950-hash/ZX-QAC-v3--/releases/download/v3.0.0-preview.1/ZX-QAC-v3-PublicBenchmark-macOS-arm64.zip) (`61,020 bytes`)
- **Archive SHA-256:** `6d26ba26adeca765e4a54871fec6ed5cec81f9c3938b2c0bfdd24a7b3f862261`

The preview is not a general-purpose SDK; all unused formats, operations, and kernel sizes are excluded at compile time. It compares real on-device execution with Apple vImage (`EqualThreads` and `NativeMax`) and checks output accuracy (**3/3 workloads passed with 0 output mismatches**). The dedicated 24-hour mixed-workload soak test is currently in progress, and final contention-free A/B regression verification against the original build is not yet complete. The headline figures above are full-engine internal measurements, not guaranteed preview results.

### Verification and Running

Download only `ZX-QAC-v3-PublicBenchmark-macOS-arm64.zip` from the official release above, verify the archive and extracted file checksums, and run the benchmark (no administrator access or network connection required):

```zsh
shasum -a 256 ZX-QAC-v3-PublicBenchmark-macOS-arm64.zip
unzip ZX-QAC-v3-PublicBenchmark-macOS-arm64.zip -d ZX-QAC-v3-PublicBenchmark
cd ZX-QAC-v3-PublicBenchmark
shasum -a 256 -c SHA256SUMS.txt
./ZX-QAC-Benchmark
```

You can also double-click `Run-Benchmark.command` to run the benchmark and save `benchmark_report.txt` and `benchmark_report.json`. The preview binary is **ad-hoc signed and not Apple-notarized**; macOS may require individual approval via **System Settings → Privacy & Security → Open Anyway**. Do not disable Gatekeeper or SIP system-wide. Public download and execution are governed strictly by [EVALUATION_LICENSE.txt](EVALUATION_LICENSE.txt) (non-commercial evaluation only).

## Engine capabilities

- 15 pixel formats across unsigned 8-bit, unsigned 16-bit and 32-bit floating-point data; grayscale, RGB, RGBA, BGRA and ARGB.
- Seven operations: dilation, erosion, morphological gradient, opening, closing, white top hat and black hat.
- 65 odd kernel sizes per axis, from 1 to 129: 4,225 rectangular size combinations.
- Native color handling, alpha preservation, reusable execution contexts, manual or automatic worker selection, and configurable heap scratch-memory budget.
- Native ARM64 core with scalar fallback; no external image-processing library required by the engine itself.

## Validation and platform scope

The frozen engine has passed internal optimized-build tests, ASan, UBSan, TSan and macOS leak checks, plus 96 reported scratch-budget audit cases. The dedicated 24-hour mixed-workload soak is in progress as of November 28, 2026 (KST), and final contention-free A/B verification for the public benchmark preview is pending soak completion. Apple Silicon macOS is the measured platform; iOS and Android ARM64 cross-compilation have been reported, but physical mobile-device execution and Linux ARM64 execution have not been established. No optimized x86-64 or Windows support is offered.

See [benchmark results and limitations](BENCHMARK_RESULTS.md) for the precise comparison scope.

## Acquisition & Contact

**Asking price for full technology acquisition: $4,900 (negotiable).**

The full engine is offered for potential technology acquisition, with the transfer scope and included assets to be agreed in a written contract. Prospective buyers can evaluate the 3-workload Public Benchmark Preview directly from GitHub Releases, or contact the repository owner to discuss full-engine evaluation access and acquisition terms.

This repository provides public documentation and links to the standalone 3-workload Public Benchmark Preview on GitHub Releases. **No source code, downloadable SDK, or open-source license is provided.** Public benchmark evaluation is governed strictly by [EVALUATION_LICENSE.txt](EVALUATION_LICENSE.txt) (non-commercial evaluation only).

- **Full IP Acquisition / Commercial Inquiries:** [underjin950@gmail.com](mailto:underjin950@gmail.com) (Escrow.com supported)

## Measurement disclosure

All results are internal measurements, not independent certification. The headline speedup is specific to the stated image format, operation, kernel, host and comparison mode; it is not a general-purpose application speedup. OpenCV, Intel IPP and HALCON have not been directly benchmarked against this version. Independent external patent/IP counsel review has not been completed; no granted patent, confirmed freedom to operate, non-infringement warranty, existing commercial customers or revenue is claimed.
