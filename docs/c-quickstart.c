#include "zx_qac_c.h"

#include <stdint.h>
#include <stdio.h>

int main(void) {
    enum { side = 8 };
    uint8_t input[side * side] = {0};
    uint8_t output[side * side] = {0};
    input[3 * side + 3] = 100;

    zx_qac_run_desc_t descriptor;
    zx_qac_run_desc_init(&descriptor);
    descriptor.width = side;
    descriptor.height = side;
    descriptor.src_buffer_bytes = sizeof(input);
    descriptor.dst_buffer_bytes = sizeof(output);

    zx_qac_status_t status = zx_qac_run(input, output, &descriptor);
    if (status != ZX_QAC_OK) {
        fprintf(stderr, "%s\n", zx_qac_status_string(status));
    }

    zx_qac_release_default_cache();
    if (status != ZX_QAC_OK || output[3 * side + 4] != 100) {
        return 1;
    }

    zx_qac_version_t version = zx_qac_get_version();
    printf("C ABI %u.%u.%u, GrayU8 dilation passed\n",
           version.major, version.minor, version.patch);
    return 0;
}
