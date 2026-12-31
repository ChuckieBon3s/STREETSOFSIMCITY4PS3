/* Synthetic guest memory only. No game execution. */
#include "recomp_types.h"
#include <assert.h>
uint32_t g_cur_func;
static unsigned char ram[64];
void *hle_bounded_ptr(uint32_t va, uint64_t width) {
    if (va >= sizeof ram || width > sizeof ram - va) abort();
    return ram + va;
}
int main(void) {
    MEM32(1) = 0x12345678u;
    assert(ram[1] == 0x78 && ram[4] == 0x12 && MEM16(2) == 0x3456);
    MEMF(7) = 1.0f;
    assert(MEM32(7) == 0x3f800000u);
    MEM64(13) = UINT64_C(0x0102030405060708);
    assert(MEM8(20) == 1 && MEM32(13) == 0x05060708);
    return 0;
}
