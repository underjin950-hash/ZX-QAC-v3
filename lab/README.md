# ZX-QAC 4.1.3 | Local image lab

A publisher-built C11 command-line application for internal evaluation. It reads decoded grayscale pixels and calls the SDK. The optional Python front end handles image files and verifies the reference outputs. There is no upload step. The examples use synthetic data. The printed form and its contents are fictional.

Download the [evaluation kit](https://github.com/underjin950-hash/ZX-QAC-v3/releases/tag/v4.1.3-eval) and review its evaluation license. Extract the lab and the SDK into separate directories. Run the following commands in the lab directory, with the extracted SDK at ../kit (containing include and bin). Use a Python 3.10+ environment with Pillow installed for the PNG commands.

## Build the client

macOS Apple Silicon, native libraries targeting macOS 27.2+ (tested)

    clang -O2 -std=c11 -I../kit/include qac-lab.c ../kit/bin/macos_arm64/libzx_qac_c.a -lc++ -o qac-lab

Linux x64 (suggested build, not tested for this client)

    cc -O2 -std=c11 -D_POSIX_C_SOURCE=200809L -I../kit/include qac-lab.c -L../kit/bin/linux_x64 -lzx_qac_c -Wl,-rpath,'$ORIGIN/../kit/bin/linux_x64' -o qac-lab

Windows x64 Developer PowerShell (suggested build, not tested for this client)

    cl /nologo /O2 /std:c11 /DZX_QAC_USE_SHARED /I..\kit\include qac-lab.c ..\kit\bin\windows_x64\zx_qac_c.lib
    Copy-Item ..\kit\bin\windows_x64\zx_qac_c.dll .

## Compare or process a file

    python -m pip install Pillow
    python demo.py verify
    python demo.py flatten sheet.png corrected.png
    python demo.py ocr sheet.png binary.png
    python demo.py aoi surface.png mask.png

Use a new output name for each run. For your own test, replace the input with a local image. The front end takes the first frame, applies EXIF orientation, and converts to eight-bit grayscale. Use opaque input. The sample accepts 33 to 8192 pixels per side, up to 33,554,432 pixels total. The reference hashes in vectors.txt cover raw, row-major Gray8 pixels without PNG headers. A difference on other hardware should be investigated using the actual output.

- flatten calls zx_qac_context_run_pipeline with BG_FLATTEN_LIGHT, 33 × 33 and gain 1.25.
- ocr calls zx_qac_vision_ocr_clean with background 33, threshold window 31, gain 1.3 and C = 12. Output is a binary image for a separate OCR engine.
- aoi calls zx_qac_vision_aoi_detect for both polarities, 33 × 33 and threshold 40. The count measures flagged pixels. Nearby marks may merge.

The C program also accepts a sequence of equal-sized frames through stdin. Example for a POSIX shell with FFmpeg and an existing clip of 960 × 600 pixels

    ffmpeg -v error -i clip.mp4 -f rawvideo -pix_fmt gray - | ./qac-lab aoi 960 600 > masks.gray

One context is reused. Timings cover only the SDK calls, excluding decoding, transport and display. Check the process exit code before using any frames. Validate thresholds on representative samples using your own ground truth. Never upload customer images or the SDK to a public issue.
