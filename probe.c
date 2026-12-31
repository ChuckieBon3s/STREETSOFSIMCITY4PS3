/* Synthetic guest memory only. No game execution. */
#define RECOMP_GENERATED_CODE
#include "recomp_types.h"
#include "streets_x87.h"
int g_fp_top;
double g_st[8];
#include <assert.h>
uint32_t g_cur_func;
static unsigned char ram[64];
void *hle_bounded_ptr(uint32_t va, uint64_t width) {
    if (va >= sizeof ram || width > sizeof ram - va) abort();
    return ram + va;
}
int main(void) {
    fp_push(2.0); fp_push(3.0);
    assert(RECOMP_X87_DEPTH() == 2);
    assert(fp_pop() == 3.0 && RECOMP_X87_DEPTH() == 1);
    RECOMP_X87_RESET();
    assert(RECOMP_X87_DEPTH() == 0);
    MEM32(1) = 0x12345678u;
    assert(ram[1] == 0x78 && ram[4] == 0x12 && MEM16(2) == 0x3456);
    MEMF(7) = 1.0f;
    assert(MEM32(7) == 0x3f800000u);
    MEM64(13) = UINT64_C(0x0102030405060708);
    assert(MEM8(20) == 1 && MEM32(13) == 0x05060708);
    return 0;
}
