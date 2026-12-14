/* ZX-QAC 4.1.3 client example. The SDK and its evaluation license are separate. */
#include "zx_qac_c.h"
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#include <windows.h>
static double ms(void) {
    LARGE_INTEGER q, f;
    QueryPerformanceCounter(&q); QueryPerformanceFrequency(&f);
    return q.QuadPart * 1000.0 / f.QuadPart;
}
#else
#include <time.h>
static double ms(void) {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC, &t);
    return 1000.0*t.tv_sec + t.tv_nsec/1e6;
}
#endif

static int number(const char *s, int limit) {
    if (!*s || strspn(s,"0123456789") != strlen(s)) return 0;
    long v=strtol(s,NULL,10);
    return v>0 && v<=limit ? (int)v : 0;
}

static int run(zx_qac_context_t *ctx, int op, const uint8_t *in, uint8_t *out, int w, int h, zx_qac_aoi_stats_t *stats) {
    size_t n=(size_t)w*h;
    if (op==1) {
        zx_qac_ocr_clean_desc_t d;
        zx_qac_ocr_clean_desc_init(&d);
        d.width=w; d.height=h; d.src_format=ZX_QAC_COLOR_GRAY_U8;
        d.bg_kernel_w=d.bg_kernel_h=33;
        d.thresh_kernel_w=d.thresh_kernel_h=31;
        d.contrast_gain=1.3f; d.thresh_c=12; d.max_value=255;
        d.src_buffer_bytes=d.dst_buffer_bytes=n; d.num_threads=2;
        return zx_qac_vision_ocr_clean(ctx,in,out,&d);
    }
    if (op==2) {
        zx_qac_aoi_detect_desc_t d;
        zx_qac_aoi_detect_desc_init(&d);
        d.width=w; d.height=h; d.src_format=ZX_QAC_COLOR_GRAY_U8;
        d.kernel_w=d.kernel_h=33; d.mode=ZX_QAC_AOI_BOTH_DEFECTS;
        d.threshold=40; d.src_buffer_bytes=d.dst_mask_buffer_bytes=n; d.num_threads=2;
        return zx_qac_vision_aoi_detect(ctx,in,out,&d,stats);
    }
    zx_qac_pipeline_desc_t d;
    zx_qac_pipeline_desc_init(&d);
    d.width=w; d.height=h; d.format=ZX_QAC_FMT_GRAY_U8;
    d.kernel_w=d.kernel_h=33; d.op=ZX_QAC_PIPE_BG_FLATTEN_LIGHT;
    d.gain=1.25f; d.src_buffer_bytes=d.dst_buffer_bytes=n; d.num_threads=2;
    return zx_qac_context_run_pipeline(ctx,in,out,&d);
}

int main(int argc,char **argv) {
    if (argc!=4) {
        fprintf(stderr,"Usage: qac-lab flatten|ocr|aoi WIDTH HEIGHT < input.gray > output.gray\n");
        return 2;
    }
    int op=!strcmp(argv[1],"flatten")?0:!strcmp(argv[1],"ocr")?1:!strcmp(argv[1],"aoi")?2:-1;
    int w=number(argv[2],8192), h=number(argv[3],8192);
    if(op<0 || w<33 || h<33 || (size_t)w*h>33554432u) {
        fprintf(stderr,"Expected flatten, ocr or aoi, dimensions 33..8192 and at most 32 Mi pixels.\n"); return 2;
    }
#ifdef _WIN32
    _setmode(_fileno(stdin),_O_BINARY); _setmode(_fileno(stdout),_O_BINARY);
#endif
    zx_qac_version_t v=zx_qac_get_version();
    if(v.major!=3 || v.minor!=0 || v.patch!=0) { fprintf(stderr,"Expected C ABI 3.0.0\n");return 2; }
    size_t n=(size_t)w*h;
    uint8_t *in=malloc(n), *out=malloc(n);
    zx_qac_context_t *ctx=NULL;
    int status=1; size_t frames=0; double total=0;
    if(!in || !out || zx_qac_context_create(&ctx)!=ZX_QAC_OK) { fprintf(stderr,"Allocation failed\n");goto done; }
    for (;;) {
        size_t bytes=fread(in,1,n,stdin);
        if (!bytes && feof(stdin) && frames && !ferror(stdin)) break;
        if (bytes!=n) {fprintf(stderr,"Empty, truncated or unreadable frame\n");goto done;}
        zx_qac_aoi_stats_t stats={0};
        double start=ms();
        int err=run(ctx,op,in,out,w,h,&stats);
        total+=ms()-start;
        if(err!=ZX_QAC_OK) {fprintf(stderr,"SDK error %d\n",err);goto done;}
        if(fwrite(out,1,n,stdout)!=n || fflush(stdout)) {fprintf(stderr,"Write failed\n");goto done;}
        if(op==2 && !frames) fprintf(stderr,"First mask: %llu flagged pixels, peak %.1f\n",
            (unsigned long long)stats.defect_count,stats.max_response);
        frames++;
    }
    fprintf(stderr,"C ABI 3.0.0 | %s | %dx%d | %zu frames | %.3f ms/frame (SDK calls only)\n",
            argv[1],w,h,frames,total/frames);
    status=0;
done:
    if(ctx) zx_qac_context_destroy(ctx);
    free(in); free(out);
    return status;
}
