/* T(n,3), T(n,4): k non-attacking brooks on the n-triboard (distinct x, y, x+y). Bitset counting. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
int main(int argc, char **argv) {
  int nmax = atoi(argv[1]);
  for (int n = 0; n <= nmax; n++) {
    int N = 0, cap = 3*n*n + 3*n + 1;
    int *X = malloc(sizeof(int)*cap), *Y = malloc(sizeof(int)*cap);
    for (int x = -n; x <= n; x++) for (int y = -n; y <= n; y++) if (abs(x+y) <= n) { X[N] = x; Y[N] = y; N++; }
    int W = (N + 63) / 64;
    uint64_t *M = calloc((size_t)N * W, 8);
    for (int i = 0; i < N; i++) for (int j = 0; j < N; j++)
      if (X[i] != X[j] && Y[i] != Y[j] && X[i]+Y[i] != X[j]+Y[j]) M[(size_t)i*W + j/64] |= (uint64_t)1 << (j%64);
    uint64_t *C = malloc(8*W);
    unsigned long long t3 = 0, t4 = 0;
    for (int i = 0; i < N; i++)
      for (int j = i+1; j < N; j++) {
        if (!((M[(size_t)i*W + j/64] >> (j%64)) & 1)) continue;
        /* C = M_i & M_j restricted to indices > j */
        int w0 = (j+1)/64;
        for (int w = 0; w < W; w++) C[w] = (w < w0) ? 0 : (M[(size_t)i*W+w] & M[(size_t)j*W+w]);
        if (w0 < W) C[w0] &= ~(((uint64_t)1 << ((j+1)%64)) - 1);
        for (int w = w0; w < W; w++) {
          uint64_t c = C[w];
          while (c) {
            int b = __builtin_ctzll(c); c &= c - 1;
            int l = w*64 + b; t3++;
            int v0 = (l+1)/64;
            for (int v = v0; v < W; v++) {
              uint64_t z = C[v] & M[(size_t)l*W+v];
              if (v == v0) z &= ~(((uint64_t)1 << ((l+1)%64)) - 1);
              t4 += __builtin_popcountll(z);
            }
          }
        }
      }
    printf("%d %d %llu %llu\n", n, N, t3, t4); fflush(stdout);
    free(X); free(Y); free(M); free(C);
  }
  return 0;
}
