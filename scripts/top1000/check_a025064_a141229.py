# A025064: positions of 3*m^2 in A025060 (= positive non-idoneal numbers); conditional formula.
# A141229: odd k with A006694((k-1)/2) = 3; structure k in {p, p^3} and the Wieferich reduction.
import numpy as np
from sympy import n_order, primerange, isprime, factorint, totient, divisors

# ---------- A025064 ----------
N = 2 * 10 ** 6
rep = np.zeros(N + 1, dtype=bool)
j = 2
while j * j < N:
    for i in range(1, j):
        p, s = i * j, i + j
        start = p + s * (j + 1)
        if start > N: break
        rep[start::s] = True
    j += 1
non = [n for n in range(1, N + 1) if not rep[n]]
IDONEAL = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 15, 16, 18, 21, 22, 24, 25, 28, 30, 33, 37, 40, 42,
           45, 48, 57, 58, 60, 70, 72, 78, 85, 88, 93, 102, 105, 112, 120, 130, 133, 165, 168, 177, 190,
           210, 232, 240, 253, 273, 280, 312, 330, 345, 357, 385, 408, 462, 520, 760, 840, 1320, 1365, 1848]
assert non == IDONEAL, non[:80]
print('complement of A025060 up to', N, '= the 65 known idoneal numbers')
# positions of 3m^2 in A025060 (positions are 1-based)
import bisect
pos = []
for m in range(1, int((N / 3) ** 0.5) + 1):
    x = 3 * m * m
    if rep[x]:
        pos.append(x - bisect.bisect_right(IDONEAL, x))   # rank among non-idoneal numbers
data = [8, 43, 70, 105, 146, 194, 248, 307, 374, 448, 528, 615, 707, 805, 910, 1021, 1138]
assert pos[:len(data)] == data
bad = [n for n in range(1, len(pos) + 1) if n >= 22 and pos[n - 1] != 3 * n * n + 18 * n - 38]
print('A025064: a(n) = 3n^2+18n-38 for 22 <= n <=', len(pos), '; failures:', bad)
print('m with 3m^2 idoneal:', [m for m in range(1, 30) if 3 * m * m in IDONEAL])
print('a(21) =', pos[20], 'vs formula', 3 * 21 ** 2 + 18 * 21 - 38)

# ---------- A141229 ----------
def A006694(n):
    k = 2 * n + 1
    return sum(totient(d) // n_order(2, d) for d in divisors(k) if d > 1)
terms = [k for k in range(3, 20000, 2) if A006694((k - 1) // 2) == 3]
assert terms[:17] == [27, 43, 109, 125, 157, 229, 277, 283, 307, 499, 643, 691, 733, 739, 811, 997, 1021]
for k in terms:
    f = factorint(k)
    assert len(f) == 1
    (p, e), = f.items()
    assert e in (1, 3)
    if e == 1: assert (p - 1) // n_order(2, p) == 3
    if e == 3: assert n_order(2, p * p) == p * (p - 1)
print('A141229 terms < 20000:', len(terms), 'all of the form p ((p-1)/ord_p(2)=3) or p^3 (2 primitive mod p^2)')
# p^3 in the sequence  <=>  2 is a primitive root mod p^2
for p in primerange(3, 3000):
    in_seq = (totient(p) // n_order(2, p) + totient(p * p) // n_order(2, p * p) + totient(p ** 3) // n_order(2, p ** 3)) == 3
    prim2 = n_order(2, p * p) == p * (p - 1)
    assert in_seq == prim2
print('ord_1093(2) =', n_order(2, 1093), ' ord_3511(2) =', n_order(2, 3511), '(neither prime has 2 as a primitive root)')
