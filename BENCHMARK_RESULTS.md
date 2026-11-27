# ZX-QAC v2 — Internal Verification Results & Test Conditions

This document reports internal verification measurements for **ZX-QAC v2** compared against **Apple Accelerate `vImage` (12T)** under equal thread-count and equal border-handling conditions, strictly separating **post-hardening measurements** from **pre-hardening matrix/stress measurements**, **full pixel-by-pixel comparison** from **supplementary checksum hashing**, and **final-version soak runtime** from **pre-hardening soak runtime**.

> **Disclosure & Scope**  
> - All figures below are **internal measurements** on a single Apple Silicon desktop host (`Mac18,5`).  
> - Performance gains apply strictly to **2D morphological filtering** under the stated test conditions and must **not** be generalized to unrelated image-processing pipelines or third-party applications.  
> - **No granted patent, confirmed legal non-infringement, existing customers, or revenue are claimed.**

---

## 1. Test Environment & Baseline Fairness Conditions

- **Host**: Apple M6 (`Mac18,5`), 12 Logical CPUs, 16.0 GiB Unified Memory, AC Power
- **OS / Toolchain**: macOS `27.2.1` (`26B131`), Apple clang `21.0.0`, `-O3 -std=c++20`
- **Fair Apple `vImage` 12T Baseline**:
  - Direct zero-pad `vImageMax_Planar8` + `vImageMin_Planar8` (verified bit-identical to exact replicate-clamp scalar reference across borders)
  - Pre-allocated `tempBuffer` via `kvImageGetTempBufferSize` (zero per-call VM faults)
  - Strict `kvImageDoNotTile` across 12 equal strips (no nested oversubscription) + NEON `vsubq_u8` gradient completion
- **Public Unprivileged OS Telemetry**:
  - `proc_pid_rusage(RUSAGE_INFO_V6)` (`ri_energy_nj`, `ri_user_time`, `ri_system_time`, `ri_instructions`)
  - Isolated child-process OS RAM (`task_vm_info::phys_footprint` & `ru_maxrss`) to eliminate heap-freelist reuse bias
- **Accuracy Verification Method (Pixel-by-Pixel vs. Hash)**:
  - **Primary verification**: **Full pixel-by-pixel comparison** over every single output pixel (`diffPixels` count and `maxAbsDiff` over all `24,470,208` pixels at 24MP or `8,294,400` pixels at 4K).
  - **Supplementary check**: Non-cryptographic 64-bit **`FNV-1a`** output checksum recorded alongside the pixel-by-pixel check for quick log auditing (not a replacement for pixel-by-pixel verification).

---

## 2. Final Production-Hardened Build Results (4 Flagship Cases, `33×33` MorphGrad, Equal `12T`)

The following **4 cases** were measured directly on the **final production-hardened build** (`-O3`, sanitizers disabled):

| Input Condition (`33×33` MorphGrad, `12T`) | Speedup (`p50`, `vImage` → `ZX-QAC v2`) | MaxRate Energy/Frame (`mJ/f`) | Iso `60 FPS` CPU Power (`W`) | Total OS RAM (`phys_footprint`) | Full Pixel-by-Pixel Diff | Supplementary `FNV-1a` Checksum |
|---|---:|---:|---:|---:|---:|---|
| **24MP Real Camera Photo (`5712×4284`)** | **`2.98×`** (`4.316 ms` → **`1.448 ms`**) | **`-63.6%`** (`75.43` → **`27.43 mJ`**) | **`-69.6%`** (`3.30 W` → **`1.00 W`**) | **`-63.5%`** (`170.88` → **`62.39 MiB`**) | **`0 / 24,470,208`** (`maxAbsDiff=0`) | Match (`980773064f473775`) |
| **24MP 100% Random Noise (`5712×4284`)** | **`3.16×`** (`4.472 ms` → **`1.417 ms`**) | **`-63.6%`** (`73.63` → **`26.79 mJ`**) | **`-64.5%`** (`2.76 W` → **`0.98 W`**) | **`-63.5%`** (`170.86` → **`62.39 MiB`**) | **`0 / 24,470,208`** (`maxAbsDiff=0`) | Match (`909d79ea337b429e`) |
| **4K Real Camera Crop (`3840×2160`)** | **`2.17×`** (`0.928 ms` → **`0.427 ms`**) | **`-56.5%`** (`21.98` → **`9.56 mJ`**) | **`-54.3%`** (`0.68 W` → **`0.31 W`**) | **`-61.0%`** (`68.91` → **`26.86 MiB`**) | **`0 / 8,294,400`** (`maxAbsDiff=0`) | Match (`3c11d41f032d44d2`) |
| **4K 100% Random Noise (`3840×2160`)** | **`2.15×`** (`0.945 ms` → **`0.438 ms`**) | **`-57.4%`** (`22.09` → **`9.41 mJ`**) | **`-58.3%`** (`0.64 W` → **`0.27 W`**) | **`-61.0%`** (`68.89` → **`26.86 MiB`**) | **`0 / 8,294,400`** (`maxAbsDiff=0`) | Match (`9dfe691d8b6ed19b`) |

*Honest Instantaneous Power Disclosure*: At unconstrained max throughput on 24MP inputs, `ZX-QAC v2` draws slightly higher instantaneous CPU watts (`18.01 W` vs. `17.70 W`, `+1.8%` on real photo; `18.13 W` vs. `16.40 W`, `+10.6%` on random noise) while processing ~3× more frames per second, cutting energy per frame by **`63.6%`**. At equal `60 FPS`, CPU power is reduced by **`64.5% – 69.6%`**.

---

## 3. Production Hardening & Sanitizer Evidence (Final Hardened Build, Separated from `-O3` Benchmarks)

Executed directly on the **final production-hardened build**:
- **ASan + UBSan** (`-O1 -g -fsanitize=address,undefined`, `abort_on_error=1`, `halt_on_error=1`): **PASS** (`0` OOB, `0` UB, `0` UAF) across:
  - `17` abnormal/overflow/aliasing input & error-recovery checks
  - **`1,605` edge-case accuracy tests**: `20` extreme/odd resolutions (`1×1`, `1×129`, `129×1`, `31×33`, `63×64`, `127×129`, `317×211`, etc.) × `R ∈ [0..64]` (`1×1`..`129×129`) × `3` ops (`Max`, `Min`, `MorphGrad`) × `1T/4T/12T`, all verified **pixel-by-pixel (`diff = 0`)** against exact brute-force scalar reference (and `vImage` for `317×211, R=64`)
  - Misaligned pointers (`+1, +3, +7, +13, +15 B`) with leading/trailing guard canaries
  - 4 corners & 4 edges single-pixel impulse tests + 24MP real JPEG & 24MP random noise pixel-by-pixel parity
- **TSan (ThreadSanitizer)**: **PASS** (`0` data races, `0` deadlocks across 8 independent parallel contexts + 6 concurrent threads sharing 1 context)
- **macOS `/usr/bin/leaks --atExit`** (clean `-O3` build, 200 repeated init/run/reset/destroy cycles): **PASS** (`0 leaks for 0 total leaked bytes`)
- **Defect Status**: `0` reproducible defects, `0` unresolved critical defects within verified scope.

---

## 4. Pre-Hardening Extended Matrix & Stress Measurements (Disclosed Separately)

The following broader matrix and stress measurements were executed on the **pre-hardening energy-optimized build** (prior to adding input/mutex/overflow validation guards; the inner SIMD compute kernel is identical, though the full 90-case matrix was not re-run in entirety after the hardening commit):
- **90-Case 4K Matrix** (`5` input patterns: Real Photo, 100% Random, Constant, Checkerboard, Adversarial Ramp+Spike × `6` kernels: `3×3`, `5×5`, `7×7`, `17×17`, `33×33`, `65×65` × `3` ops: `Max`, `Min`, `MorphGrad`): **`90 / 90` faster** than fastest valid `vImage` mode (`1.05× – 2.55×`), **`0` pixel mismatches** across all 90 cases.
- **Constrained / Contention Stress (`33×33` MorphGrad)**:
  - `QOS_CLASS_BACKGROUND` (2T E-core power-constrained, 4K): **`3.59×`** faster, **`-70.0%`** CPU energy/frame.
  - `10.0 GiB` resident memory balloon (16 GiB UMA, 24MP cold-alloc): **`5.13×`** faster (`1.958 ms` vs `10.050 ms`, `0` pixel mismatches).
  - Simultaneous 6T CPU + GPU overload contention (4K 12T): **`1.70×`** faster (`45.6%` retention vs `vImage 45.5%`).

---

## 5. Continuous Stability Soak Status (Pre-Hardening vs. Final Hardened Build Separated)

- **Pre-Hardening Build Soak (Session #1 — Separate Historical Record)**:
  - Duration: `480.1 s` (`8.0 min`), `15,517` cycles, `0` bit errors, `ThermalState = 0 (Nominal)`. *(Excluded from final-version soak total.)*
- **Final Production-Hardened Build Soak (Session #2 — Live / In Progress)**:
  - Elapsed as of `2026-11-27 17:00 KST`: **`1,980.6 s` (`33.0 min`)**, **`63,325` cycles**, **`0` bit errors**, `RAM = 308.78 MiB` flat, `ThermalState = 0 (Nominal)`.
  - **Status**: **In progress — full 24-hour (`86,400 s`) completion is NOT yet finalized.**

---

## 6. Explicit Unverified Items & Limitations

1. **24-Hour Continuous Soak Completion**: Final production-hardened build is currently at `33.0 min` elapsed (`0` errors); full 24-hour completion is **unverified**.
2. **Independent Third-Party Audit & External Buyer Mac Verification**: All benchmarks and sanitizer runs above are internal measurements on one Apple M6 host.
3. **External Patent Counsel FTO & Legal Review**: Internal 5-jurisdiction (US/KR/EP/JP/CN) patent screening found no overlapping active claims for ZX-QAC v2, but a formal external patent counsel FTO opinion and legal review of `EVALUATION_LICENSE.txt` / chain-of-title have **not** yet been completed.
4. **Non-Apple Silicon Hardware (x86-64 AVX2/AVX-512, ARM64 Linux)**: Physical hardware measurements are **unverified**.
5. **Physical Die Temperature (`°C`) & Isolated GPU Die Power (`W`)**: **Unverified** via unprivileged public macOS APIs.
