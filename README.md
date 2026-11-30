# ZX-QAC v3 — High-Performance Image Morphology for ARM64

**A specialized CPU image-morphology engine for high-resolution vision pipelines. Available for acquisition discussions.**

ZX-QAC v3 is a native C++20 engine with a C11 ABI, optimized for ARM64 NEON and validated internally on Apple Silicon macOS and on a physical Android ARM64 device. It targets flat rectangular 2D morphological filtering in applications such as industrial inspection, document imaging and machine vision.

## Performance highlights (Full Engine Internal Measurements — `374acb7`)

Selected internal measurements on Apple M6 (`Mac18,5`, 12 logical cores, 16 GiB RAM, macOS `27.2.1`), using a fair Apple Accelerate `vImage` equal-thread (12-worker) comparison harness (`vImageMax`/`vImageMin`, pre-allocated `tempBuffer`, multithreaded RGB conversion and alpha restoration), `33 × 33` kernels (mean latency):

| Workload | Fair `vImage` Eq 12T | ZX-QAC v3 | Speedup |
|---|---:|---:|---:|
| 4K RGB888 morphological gradient | 7.872 ms | 1.393 ms | **5.65×** |
| 4K RGB888 dilation | 3.653 ms | 0.677 ms | **5.39×** |
| 24MP grayscale U8 morphological gradient | 4.027 ms | 0.892 ms | **4.52×** |
| 4K ARGB8888 gradient, alpha preserved | 7.082 ms | 1.810 ms | **3.91×** |
| 4K ARGB8888 dilation, alpha preserved | 3.800 ms | 1.142 ms | **3.33×** |
| 4K ARGBF32 dilation, alpha preserved | 24.292 ms | 8.140 ms | **2.98×** |
| 24MP grayscale U8 dilation | 1.840 ms | 0.636 ms | **2.89×** |

Zero output mismatches were reported for these measured comparisons. These headline figures are full-engine internal measurements (`374acb7`), separate from the standalone public benchmark preview builds below.

## Android ARM64 device results

ZX-QAC v3 (`374acb7`) ran natively with NEON on a physical Samsung `SM-F971N` (Qualcomm `SM8850`, Android 17). All **719,880 correctness checks** passed across 15 pixel formats and seven operations. ZX-QAC was faster in **336 of 339** matched-output comparisons against OpenCV 4.14.0 with KleidiCV 26.06 at 1080p, 4K and 24MP with 1 or 4 configured threads. It was slower in the other three cases.

The continuous-load run stopped when Android reached the `CRITICAL` thermal state after about six minutes. See the [Android benchmark details](BENCHMARK_RESULTS.md#6-android-arm64-device-validation-374acb7) for the slowest comparison, test counts and measurement limits.

## Public Benchmark Preview (Currently Published vs. Unreleased Local Candidate)

### 1. Currently Published on GitHub Releases (`v3.0.0-preview.1`)

A standalone, offline benchmark-only preview (**`v3.0.0-preview.1`**, Apple Silicon macOS `arm64` only) is **currently available for public download** on GitHub Releases for three fixed 4K (`3840×2160`), `33 × 33` workloads:

- 4K RGB888 dilation (`33 × 33`)
- 4K RGB888 morphological gradient (`33 × 33`)
- 4K ARGBF32 dilation, preserving alpha (`33 × 33`)

- **Release page:** [ZX-QAC v3 — Public Benchmark Preview (`v3.0.0-preview.1`)](https://github.com/underjin950-hash/ZX-QAC-v3--/releases/tag/v3.0.0-preview.1)
- **Direct download:** [`ZX-QAC-v3-PublicBenchmark-macOS-arm64.zip`](https://github.com/underjin950-hash/ZX-QAC-v3--/releases/download/v3.0.0-preview.1/ZX-QAC-v3-PublicBenchmark-macOS-arm64.zip) (`61,020 bytes`)
- **Archive SHA-256:** `6d26ba26adeca765e4a54871fec6ed5cec81f9c3938b2c0bfdd24a7b3f862261`

The published `v3.0.0-preview.1` executable is not a general-purpose SDK; all unused formats, operations, and kernel sizes are excluded at compile time. It runs live on-device comparisons against Apple `vImage` (`EqualThreads` and `NativeMax`) and passed **3/3 accuracy checks (`0` output mismatches)**. Replacement of this published binary is currently held pending separate release approval.

### 2. Unreleased Local Candidate (`v3.0.0-preview.2-candidate` — Not Yet Uploaded)

A local harness-updated candidate (`v3.0.0-preview.2-candidate`, built against unmodified engine `374acb7`, **not yet published on GitHub Releases**) was verified after completion of the 24-hour soak test:

- **Standalone Reference Run (`--iters 15`, Apple M6 12T, `0/0` errors)**:
  - `4K RGB888 Dilation 33×33`: `0.72 ms` p50 (`5.28×` vs `vImage Eq`, `19.89×` vs `vImage Nat`)
  - `4K RGB888 MorphGrad 33×33`: `1.17 ms` p50 (`5.83×` vs `vImage Eq`, `19.88×` vs `vImage Nat`)
  - `4K ARGBF32 Preserve Dilation 33×33`: `6.54 ms` p50 (`3.66×` vs `vImage Eq`, `9.51×` vs `vImage Nat`)
- **Contention-Free 7-Round Interleaved A/B Parity vs. Unmodified `374acb7` (strict `<= +1.0%` gate, `0` errors)**:
  - **12T (`iters = 25`)**: **3/3 PASS** (`Dilation -1.96%`, `MorphGrad -8.52%`, `ARGBF32P -5.06%`).
  - **1T (`iters = 15`)**: **2/3 PASS** (`MorphGrad -1.91%`, `ARGBF32P -1.49%`), **1/3 CHECK** (`4K RGB888 Dilation +1.89%` [`3.2000 ms` vs `3.1406 ms`, baseline spread `24.2%`, candidate min `3.003 ms` < orig min `3.094 ms`] — open cross-process 1T OS/DVFS measurement variance item, kept as `CHECK`).

### Verification and Running (`v3.0.0-preview.1`)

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

- **24-Hour Mixed-Workload Soak Test (`374acb7`) — PASS**: Completed `86,400.010s / 86,400s` (`100.00%`, single session, `1,440` intervals), **`3,524,294` mixed cycles**, **`0` compute errors**, **`0` scratch-cap violations**, final process RAM `593.52 MiB` (`+0.45 MiB` vs `593.06 MiB` baseline; 24h range `593.33–593.55 MiB`), max `NSProcessInfo.thermalState = 0` (`Nominal`) throughout all 24 hours *(initial ~3m 02s overlapped a stopped v2 soak; 99.79% ran solo)*.
- **Core Tests & Sanitizers**: Isolated buyer-source build (`-Wall -Wextra -Werror`), C++20 and C11 ABI integration, full regression suite (`0` failures), ASan+UBSan (`0` findings), TSan (`0` races), macOS `/usr/bin/leaks` (`0` bytes leaked), and `96/96` scratch-budget audit cases all passed on Apple Silicon macOS.
- **Platform Scope**: Native runtime was tested on Apple Silicon macOS and the Samsung Android ARM64 device listed above. iOS ARM64 was verified by cross-compilation. Physical iOS runtime and Linux ARM64 runtime remain unverified. No optimized x86-64 or Windows support is offered.

See [benchmark results and limitations](BENCHMARK_RESULTS.md) for the precise comparison scope.

## Acquisition & Contact

**Asking price for full technology acquisition: $3,900 (negotiable).**

The acquisition scope covers strictly the standalone 2D CPU mathematical morphology codebase (**Schedule A**), separated cleanly from Seller's other independent engines (**Schedule B**), with exact transfer scope and terms to be executed in a written Asset Purchase Agreement (APA). Prospective buyers can evaluate the published 3-workload Public Benchmark Preview on GitHub Releases or contact the owner to discuss due diligence and acquisition terms.

This repository provides public documentation and links to the standalone 3-workload Public Benchmark Preview on GitHub Releases. **No source code, downloadable SDK, or open-source license is provided here.** Public benchmark evaluation is governed strictly by [EVALUATION_LICENSE.txt](EVALUATION_LICENSE.txt) (non-commercial evaluation only).

- **Full IP Acquisition / Commercial Inquiries:** [underjin950@gmail.com](mailto:underjin950@gmail.com) (Escrow.com supported)

## Measurement & IP disclosure

- **Internal Engineering IP Audit**: Completed internally (`0` third-party libraries, `0` copyleft/GPL dependencies, `0` excluded/HOLD research code). **Independent external patent counsel Freedom-to-Operate (FTO) review has not been completed.**
- **AI-Assisted Development Notice**: AI coding assistants were used under the owner's architectural direction, specification, and verification.
- **No Unverified Legal Warranties**: **No granted patent, patent non-infringement guarantee, blanket exclusive statutory copyright warranty over unseparated AI-assisted code lines, existing commercial customers, or active revenue is claimed.** Transfer is structured around closed-source trade secret / confidential know-how, human specifications/architecture, and written APA terms.
- **Measurement Scope**: These are internal measurements from the listed devices. The vImage comparison applies to Apple M6, and the OpenCV/KleidiCV comparison applies to the tested Android device. Results are specific to the stated workloads and comparison settings. Direct comparisons with Intel IPP and HALCON and Android energy measurements remain unverified.
