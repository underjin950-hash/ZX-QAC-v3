# ZX-QAC v3 — Benchmark Results and Verification Status

## 1. Scope and environment

- Hardware: Apple M6 (`Mac18,5`), 12 CPU cores (`L0:2+L1:4+L2:6`), 16 GiB unified memory, macOS `27.2.1` (`arm64`).
- Android runtime platform: physical Samsung `SM-F971N`, Qualcomm `SM8850`, Android 17, native `arm64-v8a` with NEON.
- Workloads: flat rectangular 2D image morphology (`374acb7`).
- Measurements: internal engineering results on the listed devices. Independent verification is pending.
- macOS comparison: Apple Accelerate `vImage`, with 12 configured workers on each side. Actual core utilization may differ.
- Android comparison: OpenCV 4.14.0 with KleidiCV 26.06 on the same phone, detailed in section 6.

The updated comparison harness uses the SDK-recommended `vImageMax_*` / `vImageMin_*` functions for flat rectangular morphology with pre-allocated `tempBuffer` and multithreaded RGB conversion and alpha-restoration parity. Native `vImage` scheduling (`NativeMax`) is reported separately where shown and is not used for the full-engine headline speedups below.

## 2. Full-engine frozen-build performance (`374acb7`)

`33 × 33` kernel, 12 workers, selected measured cases (mean latency, `BENCHMARK_RESULTS_V3.md` §8A):

| Image / operation | Fair `vImage` EqualThreads | ZX-QAC v3 | Speedup | Scratch | Output mismatches |
|---|---:|---:|---:|---:|---:|
| 4K RGB888 dilation | 3.653 ms | 0.677 ms | 5.39× | 4.89 MB | 0 |
| 4K RGB888 morphological gradient | 7.872 ms | 1.393 ms | 5.65× | 10.04 MB | 0 |
| 4K ARGB8888 Preserve dilation | 3.800 ms | 1.142 ms | 3.33× | 6.52 MB | 0 |
| 4K ARGB8888 Preserve morphological gradient | 7.082 ms | 1.810 ms | 3.91× | 13.39 MB | 0 |
| 4K ARGBF32 Preserve dilation | 24.292 ms | 8.140 ms | 2.98× | 35.22 MB | 0 |
| 24MP GrayU8 dilation | 1.840 ms | 0.636 ms | 2.89× | 2.38 MB | 0 |
| 24MP GrayU8 morphological gradient | 4.027 ms | 0.892 ms | 4.52× | 4.95 MB | 0 |

These are selected internal results, not a complete operation/format/kernel performance matrix. Support for 4,225 rectangular kernel size combinations does not imply all combinations were independently performance-tested.

## 3. Public preview (`v3.0.0-preview.1`) vs. unreleased local candidate (`v3.0.0-preview.2-candidate`)

To avoid conflating binaries, results are separated strictly by build:

1. **Currently Published Public Preview (`v3.0.0-preview.1` on GitHub Releases)**:
   - Archive: `ZX-QAC-v3-PublicBenchmark-macOS-arm64.zip` (`61,020 bytes`, SHA-256 `6d26ba26adeca765e4a54871fec6ed5cec81f9c3938b2c0bfdd24a7b3f862261`).
   - Verified accuracy: **3/3 PASS** (`0` element mismatches across all 3 fixed 4K `33 × 33` workloads).
   - Built prior to the harness warmup/carry-over synchronization in the unreleased local candidate; replacement on GitHub Releases is held pending separate release approval.
2. **Unreleased Local Candidate (`v3.0.0-preview.2-candidate`, NOT yet uploaded to GitHub)**:
   - Standalone reference run (`--iters 15`, Apple M6 12T, p50 latency, `0/0` errors):

| Workload (4K `3840×2160`, `33×33`) | Candidate p50 | `vImage` Eq p50 | `vImage` Nat p50 | vs Eq | vs Nat | Scratch | Err |
|---|---:|---:|---:|---:|---:|---:|---:|
| `4K_RGB888_33x33_Dilation` | 0.72 ms | 3.786 ms | 14.275 ms | 5.28× | 19.89× | 4.89 MB | 0/0 |
| `4K_RGB888_33x33_MorphGrad` | 1.17 ms | 6.798 ms | 23.188 ms | 5.83× | 19.88× | 10.04 MB | 0/0 |
| `4K_ARGBF32P_33x33_Dilation` | 6.54 ms | 23.912 ms | 62.173 ms | 3.66× | 9.51× | 35.22 MB | 0/0 |

   - **Contention-Free 7-Round Interleaved A/B Parity vs. Unmodified `374acb7`** (`kWarmup = 10`, unmodified strict `<= +1.0%` criterion, `0` errors across all 14 rounds):
     - **12T (`iters = 25`) — 3/3 PASS**: `4K_RGB888_33x33_Dilation` `-1.96%` (`0.7610 ms` vs `0.7762 ms`, `OrigSpr 23.8%`), `4K_RGB888_33x33_MorphGrad` `-8.52%` (`1.2100 ms` vs `1.3227 ms`, `OrigSpr 20.1%`), `4K_ARGBF32P_33x33_Dilation` `-5.06%` (`7.4670 ms` vs `7.8647 ms`, `OrigSpr 20.7%`).
     - **1T (`iters = 15`) — 2/3 PASS, 1/3 CHECK**:
       - `4K_RGB888_33x33_Dilation`: **`+1.89%` CHECK (`NEEDS_REVIEW`)** (`3.2000 ms` `[3.003..4.052]` vs `3.1406 ms` `[3.094..3.853]`, `OrigSpr 24.2%` cross-process 1T OS/DVFS variance; candidate min `3.003 ms` < original min `3.094 ms`; kept honestly as `CHECK`, not marked `PASS`).
       - `4K_RGB888_33x33_MorphGrad`: `-1.91%` **PASS** (`6.0580 ms` vs `6.1760 ms`, `OrigSpr 14.8%`).
       - `4K_ARGBF32P_33x33_Dilation`: `-1.49%` **PASS** (`14.8440 ms` vs `15.0688 ms`, `OrigSpr 15.2%`).

## 4. Automatic worker selection, scratch budget and internal verification

- The configurable `maxScratchBytes` limit applies to engine heap scratch, including alignment staging, on a per-context basis (`96/96` audit cases PASS). Worker-stack buffers and total process memory are not included. An insufficient heap budget returns an explicit error (`ErrBufferTooSmall`) rather than exceeding the configured cap.

| Check | Verified status |
|---|---|
| Isolated buyer-source build (`-Wall -Wextra -Werror`) & C++20 / C11 ABI examples | PASS |
| Full regression suite (`zx_qac_v3_test`, 15 formats × 7 ops × 65 kernels, FP32 special values, concurrency) | PASS (0 failures) |
| AddressSanitizer and UndefinedBehaviorSanitizer | PASS (0 findings) |
| ThreadSanitizer | PASS (0 data races) |
| macOS `/usr/bin/leaks` | PASS (0 leaks / 0 bytes) |
| Heap scratch-budget audit (`maxScratchBytes`) | PASS (96/96) |
| GNU GCC compilation on macOS | PASS |
| iOS ARM64 SDK cross-compilation | PASS (compile only; physical runtime unverified) |
| Android ARM64 NDK cross-compilation | PASS |
| Android ARM64 native runtime on Samsung `SM-F971N` | PASS (719,880 correctness checks, see section 6) |

## 5. Completed 24-hour mixed-workload soak test (`374acb7`)

Completed on Apple M6 (`benchmarks/v3_soak_24h_live.log`, `benchmarks/v3_soak_24h_state.txt`):

- **Result**: **PASS**
- **Elapsed**: `86,400.010s / 86,400s` (`100.00%`, single session `#1`, `1,440` 60-second intervals).
- **Cycles**: **`3,524,294`** completed mixed cycles (`24MP GrayU8`, `4K RGBA8888`, `4K RGBAF32`, `16 MiB` cap workload).
- **Errors / Cap Violations**: `err = 0`, `capV = 0` across all 1,440 intervals.
- **Process Memory**: Final `593.52 MiB` (`+0.45 MiB` vs `593.06 MiB` baseline; 24-hour range `593.33–593.55 MiB`).
- **Thermal & Process CPU Energy**: Max `NSProcessInfo.thermalState = 0` (`Nominal`) throughout all 24 hours; `proc_pid_rusage` process CPU power median `18.00 W`, cumulative `1,585,862.5 J`.
- **Execution Note**: The first ~3m 02s (`0.21%`) overlapped a stopped v2 soak test; the remaining `99.79%` ran standalone. Process memory in this multi-context stress harness is not equivalent to per-operation scratch usage.

## 6. Android ARM64 device validation (`374acb7`)

| Check | Internal result |
|---|---|
| Device and execution | Physical Samsung `SM-F971N`, Qualcomm `SM8850`, Android 17, native ARM64 NEON |
| Correctness | **719,880/719,880 checks passed** across 15 pixel formats and seven morphology operations |
| Matched-output performance | **336/339 faster**, three slower, against OpenCV 4.14.0 with KleidiCV 26.06. The matrix covered 1080p, 4K and 24MP with 1 or 4 configured threads. |
| Largest observed slowdown | About **21% higher median latency** than the KleidiCV SME path for 1080p RGBA8888 3 × 3 dilation with one thread |
| Continuous load | About six minutes, ending when Android reported `CRITICAL` thermal status. The run processed **69,727 frames** and completed **175 output checks with zero errors**. |

Ten-minute stability at maximum load remains unverified. Starting temperatures differed between the thermal comparison runs, so a thermal advantage remains unverified. Android energy use and comparative scratch-memory usage remain unverified.

## 7. Limitations, IP boundary and commercial status

- **Public Binary Status**: `v3.0.0-preview.1` is published on GitHub Releases (ad-hoc signed, unnotarized); the local candidate (`v3.0.0-preview.2-candidate`) is held locally pending separate release approval. No source code is published in this repository.
- **Independent Verification & Competitors**: The direct OpenCV/KleidiCV comparison covers the Android device in section 6. Independent third-party verification and direct comparisons with Intel IPP and HALCON remain unverified.
- **Energy Telemetry Boundary**: `proc_pid_rusage(RUSAGE_INFO_V6)` reports OS-attributed process CPU energy only—not system AC wall power, whole-SoC/DRAM/display/fan power, or physical die temperature. No promotional whole-system energy-reduction percentage or multiplier is claimed.
- **Platform Scope**: Native execution was tested on Apple Silicon macOS and the one Android ARM64 device listed in section 6. iOS ARM64 was verified by cross-compilation. Physical iOS runtime, Linux ARM64 execution, and optimized x86-64 or Windows implementations remain unverified.
- **IP, Copyright & FTO Boundary**: Internal engineering IP/clean-room audit is completed (`0` third-party libraries, `0` copyleft code, `0` excluded/HOLD research code, Schedule A vs. Schedule B asset boundary defined). **Independent external patent counsel FTO review has not been completed.** AI coding assistants were used under human direction/review; **no patent non-infringement guarantee or blanket exclusive statutory copyright warranty is made.** Final rights transfer (trade secret/know-how, human architecture/specs, Schedule A source) is subject to written APA execution (**asking price `$3,900` negotiable, Escrow.com supported**).
