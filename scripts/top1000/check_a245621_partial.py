# A245621: greedy sequence of distinct least nonnegative integers with every prefix average a cube.
# (1) simulate the greedy rule and compare with a(2n+1) = n^3, a(2n) = 7n^3 - 9n^2 + 5n - 1;
# (2) search for k >= 1 with 7k^3 - 9k^2 + 5k - 1 a perfect cube (the only way the pattern can break; see note),
#     using cubic-residue filters modulo several m and an exact integer cube-root check on the survivors.
import sys
import numpy as np
from sympy import integer_nthroot
sys.path.insert(0, '/home/claude/run/scripts')
from kimberling_batch import data
used = set(); S = 0; seq = []
for m in range(1, 4001):
    c = 0
    while m * c ** 3 < S: c += 1
    while True:
        x = m * c ** 3 - S
        if x >= 0 and x not in used: break
        c += 1
    seq.append(x); used.add(x); S += x
assert seq[:len(data('A245621'))] == data('A245621')
for m, x in enumerate(seq, 1):
    n = m // 2
    assert x == (n ** 3 if m % 2 else 7 * n ** 3 - 9 * n ** 2 + 5 * n - 1)
print('greedy simulation = closed form for n <= 4000')
K = int(float(sys.argv[1])) if len(sys.argv) > 1 else 10 ** 8
mods = [7, 9, 13, 19, 31, 37, 43, 61, 67, 73, 79, 97, 103, 109, 127, 139, 151, 157, 163, 181, 193, 199]
tables = {}
for m in mods:
    cubes = {pow(x, 3, m) for x in range(m)}
    tables[m] = np.array([((7 * k ** 3 - 9 * k ** 2 + 5 * k - 1) % m) in cubes for k in range(m)])
found = []; surv = 0; CH = 10 ** 7
for start in range(1, K + 1, CH):
    k = np.arange(start, min(start + CH, K + 1), dtype=np.int64)
    ok = np.ones(len(k), dtype=bool)
    for m in mods: ok &= tables[m][k % m]
    for kk in k[ok]:
        surv += 1; kk = int(kk); v = 7 * kk ** 3 - 9 * kk ** 2 + 5 * kk - 1
        r, exact = integer_nthroot(v, 3)
        if exact: found.append((kk, r))
print(f'k <= {K}: {surv} residue survivors, cubes found: {found}')
