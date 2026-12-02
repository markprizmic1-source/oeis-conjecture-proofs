/* A323844: count winning "same game" strings of length m in restricted-growth form, by number of
   distinct symbols j.  W(m,j) determines T(b,m) = sum_j W(m,j) * b(b-1)...(b-j+1).
   Exhaustive: every restricted-growth string with all blocks of size >= 2 is tested by a complete
   search over removal sequences (memoized on canonical shorter strings). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXM 18
static int M;
#define HBITS 24
#define HSIZE (1u << HBITS)
static uint64_t *hkey; static uint8_t *hval;   /* hval: 0 empty, 1 lose, 2 win */
static int MEMOLEN = 13;

static uint64_t pack(const uint8_t *s, int n) {
    uint64_t k = (uint64_t)n;
    for (int i = 0; i < n; i++) k = (k << 4) | s[i];
    return k + 1;  /* avoid 0 */
}
static int hget(uint64_t k) {
    uint32_t h = (uint32_t)((k * 0x9E3779B97F4A7C15ull) >> (64 - HBITS));
    while (hkey[h]) { if (hkey[h] == k) return hval[h]; h = (h + 1) & (HSIZE - 1); }
    return 0;
}
static long hcount = 0;
static void hput(uint64_t k, int v) {
    uint32_t h = (uint32_t)((k * 0x9E3779B97F4A7C15ull) >> (64 - HBITS));
    while (hkey[h]) { if (hkey[h] == k) { hval[h] = v; return; } h = (h + 1) & (HSIZE - 1); }
    hkey[h] = k; hval[h] = v; hcount++;
    if (hcount > (long)(HSIZE * 0.7)) { fprintf(stderr, "hash full\n"); exit(1); }
}

static int win(const uint8_t *s, int n);

static int win_canon(uint8_t *t, int n) {   /* t is modified: canonicalize then test */
    uint8_t map[16]; memset(map, 255, sizeof map); int k = 0;
    for (int i = 0; i < n; i++) { if (map[t[i]] == 255) map[t[i]] = k++; t[i] = map[t[i]]; }
    if (n <= MEMOLEN) {
        uint64_t key = pack(t, n);
        int v = hget(key);
        if (v) return v == 2;
        int r = win(t, n);
        hput(key, r ? 2 : 1);
        return r;
    }
    return win(t, n);
}

static int win(const uint8_t *s, int n) {
    if (n == 0) return 1;
    int cnt[16] = {0};
    for (int i = 0; i < n; i++) cnt[s[i]]++;
    for (int c = 0; c < 16; c++) if (cnt[c] == 1) return 0;
    uint8_t t[MAXM];
    int i = 0;
    while (i < n) {
        int j = i;
        while (j + 1 < n && s[j + 1] == s[i]) j++;
        if (j > i) {
            int len = 0;
            for (int x = 0; x < i; x++) t[len++] = s[x];
            for (int x = j + 1; x < n; x++) t[len++] = s[x];
            if (win_canon(t, len)) return 1;
        }
        i = j + 1;
    }
    return 0;
}

static uint8_t a[MAXM]; static int cnt[MAXM + 1];
static long long W[MAXM + 1];
static long long total = 0;

static void rec(int pos, int k, int singles) {
    if (singles > M - pos) return;
    if (pos == M) {
        if (singles == 0) { total++; if (win(a, M)) W[k]++; }
        return;
    }
    for (int v = 0; v <= k; v++) {
        if (v == k && singles + 1 > M - pos - 1) continue;
        a[pos] = (uint8_t)v; cnt[v]++;
        int s2 = singles + (cnt[v] == 1 ? 1 : (cnt[v] == 2 ? -1 : 0));
        rec(pos + 1, k + (v == k), s2);
        cnt[v]--;
    }
}

int main(int argc, char **argv) {
    M = atoi(argv[1]);
    if (argc > 2) MEMOLEN = atoi(argv[2]);
    hkey = calloc(HSIZE, sizeof(uint64_t)); hval = calloc(HSIZE, 1);
    rec(0, 0, 0);
    printf("m=%d strings_tested=%lld memo=%ld W:", M, total, hcount);
    for (int j = 0; j <= M; j++) if (W[j]) printf(" %d:%lld", j, W[j]);
    printf("\n");
    return 0;
}
