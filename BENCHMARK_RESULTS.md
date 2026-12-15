# ZX-QAC v4.1.3 | Benchmark results

[Run on Apple Silicon](docs/ZX-QAC-v4.1.3-PublicBenchmark-macOS-arm64.zip) · [Get the required SDK](https://github.com/underjin950-hash/ZX-QAC-v3/releases/tag/v4.1.3-eval) · [Method](docs/benchmark.html) · [Recalculate](docs/verify-timings.py)

## Windows and Linux

Archived publisher measurements for v4.1.3-Final, engine commit `bd70485`. The ratio is OpenCV median time divided by ZX-QAC median time, summarized by geometric mean. Each case used two threads per implementation, two warmups and 15 timed iterations per path.

| Host | Output-checked cases | Faster | Geometric mean | All 226 timings |
|---|---:|---:|---:|---:|
| [Windows x64](docs/windows_x86_64_bench.csv), EPYC 9V45, OpenCV 4.13.0 | 222 | 221 | 2.72× | 2.76× |
| [Linux x64](docs/ubuntu_x86_64_bench.csv), EPYC 7763, OpenCV 4.10.0 | 222 | 222 | 2.57× | 2.59× |

The checked set has 153 exact integer and 69 FP32 cases (tolerance 1e-5). Windows 1080p GrayF32 closing, 15 × 15, took 6.0156 ms versus 5.7291 ms for OpenCV. The broader timing set includes three BGR paths with different luma rounding and one Bernsen case with a different formula. Exclude these four when assessing output parity. The pooled versus fresh context comparison is internal and excluded from both ratios.

## Apple Silicon

Two local runs on macOS 27.2.1 arm64, Apple Clang 21.0.0 and the v4.1.3 evaluation dylib. Each workload uses one seeded 3840 × 2160 image and a 33 × 33 kernel. Times below are median milliseconds per frame, ZX-QAC / reference. Each pair is repeated 16 times after two warmups with alternating order. Full output bytes matched across all 192 timed pairs.

| Operation | Single, run 1 | Single, run 2 | Automatic, run 1 | Automatic, run 2 |
|---|---:|---:|---:|---:|
| RGB888 dilation | 3.111 / 15.329 | 3.037 / 14.380 | 0.962 / 15.477 | 0.831 / 14.192 |
| RGB888 gradient | 6.134 / 43.042 | 6.073 / 44.517 | 1.572 / 48.417 | 1.492 / 44.432 |
| ARGBF32 dilation, original alpha | 14.710 / 71.389 | 13.599 / 68.149 | 5.133 / 67.544 | 5.231 / 68.319 |

Single requests one SDK thread and disables vImage tiling. Automatic uses library defaults with unmeasured worker counts. The reference path includes RGB packing, vImage maximum and, for gradient, minimum and subtraction, then unpacking. For float pixels, it restores source alpha after the maximum filter. Ratios describe this implementation including format handling. These repeated synthetic frames do not establish application performance.

[First run](docs/v413_mac_samples.csv) · [Re-run from the extracted client](docs/v413_mac_replay.csv) · [Separate 12-thread archive](docs/macos_arm64_bench.csv)

Run `python3 docs/verify-timings.py` with Python 3.8+ to verify the archived CSV hashes and recompute the tables. The Mac client is ad hoc signed and requires the evaluation kit. No production rights are included.

[Historical v3 report](https://github.com/underjin950-hash/ZX-QAC-v3/blob/08abd9e15620eb86de37cb3ce96397f888f13b0a/BENCHMARK_RESULTS.md)
