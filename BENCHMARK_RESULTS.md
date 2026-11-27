# ZX-QAC v3 — Benchmark Results and Verification Status

## 1. Scope and environment

- Hardware: Apple M6, 12 CPU cores, 16 GiB unified memory.
- Primary measured platform: macOS on Apple Silicon.
- Workloads: flat rectangular 2D image morphology.
- Measurements: internal engineering results on one host, not independently audited.
- Comparison: Apple Accelerate vImage, equal configured worker count (12). Equal worker counts do not imply identical actual core utilization.

The updated comparison harness uses the SDK-recommended Max/Min functions for flat rectangular morphology and corrects previously identified RGB conversion and alpha-restoration threading biases. Native vImage scheduling is a separate comparison mode; it is not used for the headline figures below.

## 2. Frozen-build performance

33 × 33 kernel, 12 workers, selected measured cases:

| Image / operation | vImage EqualThreads | ZX-QAC v3 | Speedup |
|---|---:|---:|---:|
| 4K RGB888 dilation | 3.653 ms | 0.677 ms | 5.39× |
| 4K RGB888 morphological gradient | 7.872 ms | 1.393 ms | 5.65× |
| 4K ARGB8888 Preserve dilation | 3.800 ms | 1.142 ms | 3.33× |
| 4K ARGB8888 Preserve morphological gradient | 7.082 ms | 1.810 ms | 3.91× |
| 4K ARGBF32 Preserve dilation | 24.292 ms | 8.140 ms | 2.98× |
| 24MP GrayU8 morphological gradient | Not separately stated in summary | 0.892 ms | 4.52× |

Reported output mismatch count: zero for these comparisons. Speedups are rounded as reported; small differences can result from rounding of displayed timings.

Additional reported frozen-build results (24MP GrayU8, 33 × 33):

| Operation | ZX-QAC v3 |
|---|---:|
| Dilation | 0.636 ms |
| Erosion | 0.575 ms |
| Morphological gradient | 0.892 ms |

These are selected results, not a complete operation/format/kernel performance matrix. Support for 4,225 rectangular kernel size combinations does not imply all combinations were independently performance-tested.

## 3. Automatic worker selection and scratch budget

A separate 5-second internal smoke test of 4K RGBAF32 33 × 33 dilation in automatic mode selected 6 workers on the measured host, reporting median latency of 4.72 ms and engine scratch usage of 17.61 MB. This smoke-test figure is not a matched competitor comparison.

The configurable scratch limit applies to engine heap scratch, including alignment staging, on a per-context basis. Worker-stack buffers and total process memory are not included. An insufficient supported heap budget returns an explicit error rather than intentionally exceeding the configured heap budget.

## 4. Internal verification

| Check | Reported status |
|---|---|
| Optimized build tests, warnings treated as errors | PASS |
| AddressSanitizer and UndefinedBehaviorSanitizer | PASS; zero findings reported |
| ThreadSanitizer | PASS; zero data races detected |
| macOS leaks | 0 leaks / 0 bytes reported |
| Heap scratch-budget audit | 96/96 PASS |
| GNU GCC compilation on macOS | PASS |
| iOS ARM64 SDK cross-compilation | PASS |
| Android ARM64 cross-compilation | Earlier development build passed; final-device execution unverified |

The API specifies floating-point special-value behavior and the assumptions required when a caller supplies a constant-input fact. Reported zero mismatches refer to the executed tests and their comparison rules, not a proof for all possible inputs.

## 5. Dedicated long-duration test

As of November 28, 2026, 07:46 KST, the frozen engine's 24-hour mixed-workload soak was in progress:

- Elapsed: 780.2 seconds.
- 28,104 completed mixed cycles.
- Zero reported result errors and scratch-cap violations.
- Process memory: 593.55 MiB, approximately flat after initial warmup.
- Thermal state: nominal.

The initial portion ran alongside another test; subsequent measurements ran with that other test stopped. This is an interim snapshot, not a completed 24-hour result or a claim of zero future defects. Process memory in this multi-context stress test is not equivalent to per-operation scratch usage.

## 6. Limitations and commercial status

- No independent buyer or third-party performance verification yet.
- No direct comparison with OpenCV, Intel IPP or HALCON.
- No published final-build energy-saving claim; the final energy/power summary requires reconciliation before use.
- No validated optimized x86-64 or Windows implementation; physical mobile and Linux ARM64 execution are unverified.
- Internal engineering IP review is not a formal legal freedom-to-operate opinion. Copyright and assignment scope remain subject to final agreement and review.
- Local evaluation executable exists; public binary distribution is held. No source code or implementation details are published here.

Results apply only to the tested morphology workloads and conditions. They do not establish superiority over all competitors, all image operations, or entire applications.
