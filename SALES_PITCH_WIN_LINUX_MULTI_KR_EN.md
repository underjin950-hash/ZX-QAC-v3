# ZX-QAC v4.1.3-Final — Multi-Platform Industrial Vision, OCR & AOI Preprocessing SDK
### Executive Technical & Commercial Pitch (KR / EN)

---

## [KR] 왜 엔터프라이즈 비전·OCR·AOI 팀이 ZX-QAC v4.1.3-Final을 도입하는가?

### 1. 한눈에 보는 핵심 가치 (Windows x64 · Linux x64 · macOS/Android ARM64)
- **외부 런타임 의존성 0개 & 1줄 즉시 호출 (Zero-Allocation Pooled One-Liner)**: 수백 MB의 OpenCV/CUDA/IPP 런타임 없이 단일 C++20 헤더, C11 공유 라이브러리(`zx_qac_c.dll` / `libzx_qac_c.so` / `libzx_qac_c.dylib`), 또는 Python `cp310-abi3` `4.1.0` 휠로 즉시 배포하며, 16-슬롯 락프리 컨텍스트 풀로 1줄 단발 호출에서도 재할당 지연 `0 ms`를 달성합니다.
- **실제 x86-64 AVX2 및 ARM64 NEON 하드웨어 실측 검증 완료 (정확한 OpenCV 대조 범위 및 자체 매트릭스 검증)**:
  - **Windows x64** (`AMD EPYC 9V45 96-Core Processor`, MSVC 19.52, OpenCV 4.13.0, 2T, A/B/B/A 교차 15회 p50):
    - 전체 227건 기하평균 **2.75배** (OpenCV 시간 대조 226건 **2.76배**, 최대 **14.12배**); **OpenCV 직접 출력 대조 `222/222`건 통과** (`0` 오류: 정수 `U8`/`U16` `153`건 `BitErr = 0`, `FP32` `69`건 `1e-5` 허용오차 기준; 나머지 `5`건은 BT.601 루마 반올림·Bernsen 수식 차이 `4`건 및 풀 단발 자체 대조 `1`건으로 직접 픽셀 대조 제외).
    - 일상 기본 연산(`3x3`·`5x5`·`Preserve`·`OneShot` 39케이스) `>= 1.06x` 우위, 기하평균 **1.88배** (`3x3` 1패스 스크래치 `0.00 MB`).
    - 기본 형태학 168케이스 기하평균 **2.85배** (최대 **10.99배**).
    - 다기능 비전·OCR·AOI 20케이스 기하평균 **4.28배** (4K BGR888 1-Pass OCR **8.19 ms / 6.67배**, 24MP GrayU8 1-Pass OCR **7.08배**, 4K GrayU8 AOI 결함 검출 **6.17 ms / 3.76배**, 4K Bernsen 이진화 **3.83 ms / 14.12배**, 4K 배경 평탄화 **3.18 ms / 12.79배**).
  - **Linux x64** (`AMD EPYC 7763 64-Core Processor`, GCC 15.2, OpenCV 4.10.0, 2T, A/B/B/A 교차 15회 p50):
    - **전체 227건 속도 우위 (`>= 1.11x`)** (기하평균 **2.58배** [OpenCV 시간 대조 226건 **2.59배**, 최소 **1.14배**], 최대 **8.21배**); **OpenCV 직접 출력 대조 `222/222`건 통과** (`0` 오류: 정수 `U8`/`U16` `153`건 `BitErr = 0`, `FP32` `69`건 `1e-5` 허용오차; `5`건 직접 대조 제외).
    - 일상 기본 연산 39케이스 기하평균 **1.55배**, 기본 형태학 168케이스 기하평균 **2.83배**.
    - 다기능 비전·OCR·AOI 20케이스 기하평균 **3.14배** (4K GrayU8 AOI 결함 검출 **5.14 ms / 4.11배**, 4K `boxBlurO1` 65×65 **2.55 ms / 2.26배**, 4K BGR888 1-Pass OCR **6.43 ms / 3.33배**).
  - **macOS ARM64** (`Apple M6`, NEON, 12T, 단독 유휴 p50):
    - OpenCV 직접 대조 **0건** (단독 측정; 자체 정합성 매트릭스 **`12,360/12,360` (`BitErr = 0`)** 및 Python `eval_quickstart.py` **`4/4`** 통과로 정합성 검증).
    - 4K BGR888 1-Pass OCR 클린 네이티브 **1.22 ms** (Python `4.1.0` 휠 `out=` **1.966 ms / 508.7 FPS**), 4K GrayU8 AOI 결함+통계 네이티브 **0.90 ms** (Python **1.031 ms / 969.7 FPS**).
- **비-AVX2 구형 산업용 PC 3계층 자동 가속 (`AVX2 -> SSE2 -> Scalar`, `0` SIGILL)**:
  - AVX2 미지원 x86-64 장비에서도 느린 스칼라 대신 전용 128-bit **SSE2 벡터 백엔드**(Scalar 대비 기하평균 Windows **3.91x** / Linux **2.95x**, 최대 **14.61배**)가 즉시 동작하며, `objdump` 자동 게이트로 `::avx2::` 외부 VEX/YMM 및 SSSE3/SSE4/POPCNT/BMI 명령어 **0건**, 전 바이너리·휠 내부 로컬/CI 경로 **0건**을 증명했습니다.

---

## [EN] Why Enterprise Vision, OCR & AOI Teams Adopt ZX-QAC v4.1.3-Final

### 1. Hardware-Verified Performance, Exact Parity Scope & 3-Tier ISA Safety
- **Zero External Runtime Dependencies & Pooled One-Liner APIs**: Ship a single C++20 header, compact C11 shared library (`zx_qac_c.dll` / `libzx_qac_c.so` / `libzx_qac_c.dylib`), or `cp310-abi3` `4.1.0` Python wheel with zero per-call context allocation overhead.
- **Transparently Verified Accuracy (`222/222` Direct OpenCV Output Checks on Win & Linux + `12,360/12,360` Internal Matrix `BitErr = 0`)**:
  - **Windows x64** (`AMD EPYC 9V45`, MSVC 19.52, OpenCV 4.13.0, 2T): All-227 GeoMean **2.75x** (`226` OpenCV-timed GeoMean **2.76x**, Max **14.12x**); **`222/222` direct OpenCV output comparisons pass (`0` mismatches: `153` U8/U16 `BitErr = 0`, `69` FP32 `<= 1e-5` tolerance; `5` non-compared rows)**; Everyday Axis 0+Pool GeoMean **1.88x** (`39/39 >= 1.06x`); Core Morphology Axis 1 GeoMean **2.85x**; Multi-Function Vision/OCR/AOI Axis 2 GeoMean **4.28x** (4K BGR888 1-Pass OCR **8.19 ms / 6.67x**, 4K AOI Detect **6.17 ms / 3.76x**).
  - **Linux x64** (`AMD EPYC 7763`, GCC 15.2, OpenCV 4.10.0, 2T): **`227/227` speedups `>= 1.11x`** (All-227 GeoMean **`2.58x`**, `226` OpenCV-timed GeoMean **`2.59x`**, Max **`8.21x`**); **`222/222` direct OpenCV output comparisons pass (`0` mismatches: `153` U8/U16 `BitErr = 0`, `69` FP32 `<= 1e-5` tolerance; `5` non-compared rows)**; Everyday Axis 0+Pool GeoMean **1.55x**; Core Morphology Axis 1 GeoMean **2.83x**; Multi-Function Vision/OCR/AOI Axis 2 GeoMean **3.14x** (4K AOI Detect **5.14 ms / 4.11x**, 4K `boxBlurO1` 65×65 **2.55 ms / 2.26x**).
  - **macOS ARM64** (`Apple M6`, NEON, 12T): **`0` direct OpenCV comparisons** (standalone native run; correctness verified via **`12,360/12,360` matrix (`BitErr = 0`)** and Python `eval_quickstart.py` **`4/4`**); 4K BGR888 1-Pass OCR native **1.22 ms** (Python `4.1.0` wheel `out=`: **1.966 ms / 508.7 FPS**), 4K GrayU8 AOI Detect+Stats native **0.90 ms** (Python: **1.031 ms / 969.7 FPS**).
- **3-Tier x86-64 Dispatch (`AVX2 -> SSE2 -> Scalar`)**: Legacy x86-64 PCs without AVX2 automatically run dedicated 128-bit SSE2 vector kernels (**3.91x** Win / **2.95x** Linux GeoMean over Scalar) with **0** VEX or post-SSE2 leaks and **0** embedded build paths.

### 2. Commercial Licensing & Evaluation Path
- **Zero-Source Evaluation Kit (`ZX-QAC-v4.1.3-ZeroSource-Eval-CleanRC.zip`)**: Evaluate on production images in 60 seconds via prebuilt Windows/Linux/macOS binaries, `4.1.0` `cp310-abi3` Python wheels, and C# `.NET` wrapper — zero source exposure.
- **Full Source Handover Package (`ZX-QAC-v4.1.3-Buyer-Handover-CleanRC.zip`)**: Complete C++20/C11 source, clean-room IP lineage & rights clearance, multi-platform CI workflows, and full test/benchmark harnesses.
