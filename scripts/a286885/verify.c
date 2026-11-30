// Verify A286885: every N = 6n+1 <= B is x^2 + 3y^2 + 54z^2.
// Method: bitmap S of m == 1 (mod 6), m <= B, represented by x^2 + 3y^2;
// then for each N find z >= 0 with N - 54 z^2 in S.
// Usage: ./verify B   (prints max number of z tries needed and any failures)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

int main(int argc, char **argv) {
    uint64_t B = strtoull(argv[1], 0, 10);
    uint64_t M = (B - 1) / 6 + 1;                 // indices i <-> m = 6i+1
    uint64_t words = (M + 63) / 64;
    uint64_t *S = calloc(words, 8);
    if (!S) { fprintf(stderr, "alloc fail\n"); return 1; }
    // mark x^2 + 3y^2 == 1 mod 6: x+y odd, 3 does not divide x
    for (uint64_t y = 0; 3 * y * y <= B; y++) {
        uint64_t t = 3 * y * y;
        uint64_t x0 = (y % 2 == 0) ? 1 : 0;        // x+y odd
        for (uint64_t x = x0; t + x * x <= B; x += 2) {
            if (x % 3 == 0) continue;
            uint64_t m = t + x * x;
            uint64_t i = (m - 1) / 6;
            S[i >> 6] |= 1ULL << (i & 63);
        }
    }
    fprintf(stderr, "bitmap done\n");
    uint64_t maxz = 0, worstN = 0, fails = 0;
    for (uint64_t i = 0; i < M; i++) {
        uint64_t N = 6 * i + 1;
        uint64_t z = 0;
        for (;; z++) {
            uint64_t s = 54 * z * z;
            if (s > N) { z = UINT64_MAX; break; }
            uint64_t j = (N - s - 1) / 6;
            if ((S[j >> 6] >> (j & 63)) & 1) break;
        }
        if (z == UINT64_MAX) { fails++; if (fails < 20) printf("FAIL N=%llu\n", (unsigned long long)N); }
        else if (z > maxz) { maxz = z; worstN = N; }
    }
    printf("B=%llu checked=%llu fails=%llu max_z_needed=%llu at N=%llu\n",
           (unsigned long long)B, (unsigned long long)M, (unsigned long long)fails,
           (unsigned long long)maxz, (unsigned long long)worstN);
    return 0;
}
