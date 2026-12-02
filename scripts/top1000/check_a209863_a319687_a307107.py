# Checks for three short notes: A209863 (even fixed-point counts), A319687 (evenness),
# A307107 (two conjectures about A025487 / largest primorial divisor).
from math import prod
from sympy import factorint, primerange, prime

# ---------- A209863 ----------
def A209642(n):
    s, i = 0, 1
    while n:
        if n % 2 == 0:
            n //= 2; s = 4 * s + 1
        else:
            n = (n - 1) // 2; s = (s + i) * 2
        i *= 4
    return s

def A054429(n):
    m = n.bit_length()
    return 3 * 2 ** (m - 1) - 1 - n if n else 0

M = 16
codes = [A209642(n) for n in range(2 ** M)]
rank = {c: k for k, c in enumerate(sorted(codes))}
A209861 = [rank[c] for c in codes]                       # = A209640(A209642(n))
assert all(A209861[A054429(n)] == A054429(A209861[n]) for n in range(2 ** M))
fix = [n for n in range(2 ** M) if A209861[n] == n]
counts = [sum(1 for f in fix if f.bit_length() == b) for b in range(M + 1)]
print('A209863(0..16) =', counts)
assert all(c % 2 == 0 for c in counts[2:])
# A054429 has no fixed point in a block of width >= 2, and it maps fixed points of A209861 to fixed points:
assert all(A054429(n) != n for n in range(2, 2 ** M))
assert all(A209861[A054429(f)] == A054429(f) for f in fix)
print('A209863: fixed points pair up under A054429; all counts from a(2) on are even (to 2^16)')

# ---------- A319687 ----------
def stern(n):
    a, b = 1, 0
    while n > 0:
        if n & 1: b += a
        else: a += b
        n >>= 1
    return b

N = 20000
assert all((stern(n) % 2 == 0) == (n % 3 == 0) for n in range(1, N))
def A318509(n):
    return prod(stern(p) ** e for p, e in factorint(n).items())
assert all((A318509(n) - stern(n)) % 2 == 0 for n in range(1, N))
print('A319687: A318509(n) - A002487(n) even for n <', N)

# ---------- A307107 ----------
# A025487 = products of primorials, i.e. 2^e1 3^e2 ... with e1 >= e2 >= ... ; generate all <= X.
X = 10 ** 15
P = list(primerange(2, 60))
out = []
def gen(i, cur, maxe):
    out.append(cur)
    if i >= len(P): return
    v = cur
    for e in range(1, maxe + 1):
        v *= P[i]
        if v > X: break
        gen(i + 1, v, e)
gen(0, 1, 60)
A025487 = sorted(out)
S = set(A025487)
def primorial(k): return prod(P[:k])
a = [x // primorial(len(factorint(x))) for x in A025487]
assert all(v in S for v in a)
# Conjecture 2: every m in A025487 occurs (m * primorial(omega(m)) is again in A025487 and maps to m)
for m in A025487:
    x = m * primorial(len(factorint(m)))
    if x <= X:
        assert x in S and x // primorial(len(factorint(x))) == m
# Conjecture 1: in every prefix, 1 occurs strictly more often than any other value
from collections import Counter
C = Counter(); best_other = 0
for v in a:
    C[v] += 1
    if v != 1: best_other = max(best_other, C[v])
    assert C[1] > best_other
print('A307107: checked on all', len(A025487), 'terms of A025487 up to 10^15')
