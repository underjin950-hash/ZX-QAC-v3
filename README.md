# ZX-QAC v2 — Technical Overview & Evaluation Package

**ZX-QAC v2** is a CPU cache-resident 2D morphological filtering engine (`Max`, `Min`, and fused single-read `Morphological Gradient = Max - Min`) designed for large-kernel image processing, automated optical inspection (AOI), medical/document imaging, and high-resolution vision pipelines on Apple Silicon (`arm64` NEON, with C++20 scalar fallback).

This public repository publishes the **technical overview, verified internal benchmark results, test methodology, and draft evaluation license** for prospective commercial licensees and full-acquisition buyers.

---

## Binary Evaluation Package Status (Public Distribution Held Pending Legal Review)

A standalone, stripped **macOS `arm64` binary-only evaluation executable** (live on-device comparison against Apple Accelerate `vImage`, zero hardcoded numbers, zero third-party dependencies) has been built and verified locally.

**Public GitHub Releases upload of the binary is intentionally held** until the following pre-distribution clearance items are finalized:
1. Formal external patent counsel Freedom-to-Operate (FTO) opinion (internal 5-jurisdiction screening found no overlapping active claims, but legal non-infringement is not yet formally confirmed).
2. Legal review of the draft `EVALUATION_LICENSE.txt` and chain-of-title / copyright review prior to unrestricted public binary distribution.
3. Optional Apple Developer ID signing and notarization (current local build is ad-hoc signed).

Qualified buyers and commercial evaluation partners may request direct evaluation access under mutual NDA / finalized evaluation terms via the listing platform.

---

## Key Internal Benchmark Highlights (`33×33` Morphological Gradient, Equal `12T`)

Measured on **Apple M6 (`Mac18,5`, 12 CPUs, 16 GiB RAM, macOS `27.2.1`)** on the production-hardened build against fair, zero-pad, pre-allocated `tempBuffer`, `kvImageDoNotTile` **Apple Accelerate `vImage` 12T**:

| Metric (`24MP 5712×4284` Real Photo, `33×33` MorphGrad, `12T`) | Apple `vImage` 12T | **ZX-QAC v2 12T** | Delta |
|---|---:|---:|---:|
| Median Latency (`p50`) | `4.316 ms` | **`1.448 ms`** | **`2.98×` faster** |
| Max-Throughput CPU Energy / Frame | `75.43 mJ` | **`27.43 mJ`** | **`-63.6%` energy/frame** |
| Iso-Throughput `60 FPS` CPU Power | `3.30 W` | **`1.00 W`** | **`-69.6%` CPU power** |
| Total Process OS RAM (`phys_footprint`) | `170.88 MiB` | **`62.39 MiB`** | **`-63.5%` total RAM** |
| Full Pixel-by-Pixel Mismatches | Baseline | **`0 / 24,470,208`** | **`maxAbsDiff = 0` (Exact)** |

> **Scope & Honesty Notice**  
> - These gains apply specifically to **2D morphological filtering (`33×33` Morphological Gradient)** under the stated test conditions and do **not** represent general-purpose speedup across unrelated image pipelines or third-party applications.  
> - Full test tables, exact test-case counts (distinguishing post-hardening vs. pre-hardening measurements), pixel-by-pixel vs. checksum verification details, separated soak test runtimes, and explicit unverified items are documented in [`BENCHMARK_RESULTS.md`](BENCHMARK_RESULTS.md).  
> - **No open-source license is granted.** See [`EVALUATION_LICENSE.txt`](EVALUATION_LICENSE.txt) (Draft) for reference evaluation terms.

---

## Contents of This Repository

- [`README.md`](README.md) — Technical overview, scope notice, and binary evaluation availability status
- [`BENCHMARK_RESULTS.md`](BENCHMARK_RESULTS.md) — Internal benchmark tables, exact test counts, hardening evidence, separated soak logs, and unverified items
- [`EVALUATION_LICENSE.txt`](EVALUATION_LICENSE.txt) — Draft non-commercial evaluation terms (reference only; not legal advice)
