#pragma once
/* PCRecomp now queries the x87 depth and resets the stack on FINIT.
   Alpha.4's default stack keeps the count in g_fp_top. */
#if defined(RECOMP_X87_RING) || defined(RECOMP_X87_LOCAL)
#error "Streets adapter requires the default array stack"
#endif
#define RECOMP_X87_DEPTH() (g_fp_top)
#define RECOMP_X87_RESET() ((void)(g_fp_top = 0))
