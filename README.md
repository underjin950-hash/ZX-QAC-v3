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

A standalone, offline benchmark-only preview has been prepared for three fixed 4K, 33 × 33 workloads:

- RGB888 dilation
- RGB888 morphological gradient
- ARGBF32 dilation, preserving alpha

[Check GitHub Releases for the preview ZIP](https://github.com/underjin950-hash/ZX-QAC-v3--/releases). **Upload pending; no public binary is available yet.**

The preview is not a general-purpose SDK. It compares real on-device execution with Apple vImage and checks output accuracy. Internal testing of the preview reported zero output mismatches in all three cases. The full engine's 24-hour soak and final uncontended performance comparison against the original build are still pending completion. The headline figures above are full-engine internal measurements, not guaranteed preview results.

When the preview is available, download only the named public benchmark ZIP from Releases. Extract it, verify the included file checksums with `shasum -a 256 -c SHA256SUMS.txt` in the extracted folder, and run `./ZX-QAC-Benchmark --quick` in Terminal. No administrator access is required. The preview is ad-hoc signed, not Apple-notarized; macOS may require individual approval via System Settings → Privacy & Security → Open Anyway. Do not disable system-wide security protections. Consult the evaluation terms included with the preview.

## Engine capabilities

- 15 pixel formats across unsigned 8-bit, unsigned 16-bit and 32-bit floating-point data; grayscale, RGB, RGBA, BGRA and ARGB.
- Seven operations: dilation, erosion, morphological gradient, opening, closing, white top hat and black hat.
- 65 odd kernel sizes per axis, from 1 to 129: 4,225 rectangular size combinations.
- Native color handling, alpha preservation, reusable execution contexts, manual or automatic worker selection, and configurable heap scratch-memory budget.
- Native ARM64 core with scalar fallback; no external image-processing library required by the engine itself.

## Validation and platform scope

The frozen engine has passed internal optimized-build tests, ASan, UBSan, TSan and macOS leak checks, plus 96 reported scratch-budget audit cases. The dedicated 24-hour mixed-workload soak is in progress as of November 28, 2026 (KST). Apple Silicon macOS is the measured platform; iOS and Android ARM64 cross-compilation have been reported, but physical mobile-device execution and Linux ARM64 execution have not been established. No optimized x86-64 or Windows support is offered.

See [benchmark results and limitations](BENCHMARK_RESULTS.md) for the precise comparison scope.

## Acquisition & Contact

**Asking price for full technology acquisition: $4,900 (negotiable).**

The engine is offered for potential full technology acquisition, with the transfer scope and included assets to be agreed in a written contract. A local macOS ARM64 evaluation package exists but is not publicly distributed. Prospective buyers can contact the repository owner or the existing sales listing to discuss evaluation access and acquisition terms.

This repository contains public documentation only. **No source code, executable, downloadable SDK, or open-source license is provided.** Evaluation distribution remains subject to agreed terms and unresolved rights and signing checks. See [draft evaluation terms](EVALUATION_LICENSE.txt).

- **Full IP Acquisition / Commercial Inquiries:** underjin950@gmail.com (Escrow.com supported)

## Measurement disclosure

All results are internal measurements, not independent certification. The headline speedup is specific to the stated image format, operation, kernel, host and comparison mode; it is not a general-purpose application speedup. OpenCV, Intel IPP and HALCON have not been directly benchmarked against this version. No granted patent, confirmed freedom to operate, existing commercial customers or revenue is claimed.
