"""A260876 (rank 870): for m >= 1, A(m,n) = number of set partitions of [mn] whose block sizes
are multiples of m.  Checks (a) brute force for mn <= 10, (b) Hadjicostas's recurrence
A(m,n) = sum_{k<n} binomial(mn-1, mk) A(m,k), (c) the closed formula
A(m,n) = sum over (a_1..a_n), sum j a_j = n, of (mn)!/prod_j ((mj)!^a_j a_j!),
against the table in the entry (m <= 4, n <= 6)."""
from math import comb, factorial
from functools import lru_cache

TABLE = {1: [1, 1, 2, 5, 15, 52, 203], 2: [1, 1, 4, 31, 379, 6556, 150349],
         3: [1, 1, 11, 365, 25323, 3068521, 583027547],
         4: [1, 1, 36, 6271, 3086331, 3309362716, 6626013560301]}

def setparts(elems):
    if not elems:
        yield []
        return
    first, rest = elems[0], elems[1:]
    for p in setparts(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p

def brute(m, n):
    return sum(all(len(b) % m == 0 for b in p) for p in setparts(list(range(m * n))))

@lru_cache(None)
def rec(m, n):
    return 1 if n == 0 else sum(comb(m * n - 1, m * k) * rec(m, k) for k in range(n))

def parts(n, maxpart=None):
    maxpart = n if maxpart is None else maxpart
    if n == 0:
        yield []
        return
    for p in range(min(n, maxpart), 0, -1):
        for q in parts(n - p, p):
            yield [p] + q

def closed(m, n):
    tot = 0
    for lam in parts(n):
        den = 1
        for j in set(lam):
            a = lam.count(j)
            den *= factorial(m * j) ** a * factorial(a)
        assert factorial(m * n) % den == 0
        tot += factorial(m * n) // den
    return tot

for m in range(1, 11):
    for n in range(0, 11 // m + 1):
        if m * n <= 10:
            assert brute(m, n) == rec(m, n) == closed(m, n), (m, n)
for m, row in TABLE.items():
    assert [rec(m, n) for n in range(7)] == row == [closed(m, n) for n in range(7)], m
for m in range(1, 8):
    for n in range(0, 16):
        assert rec(m, n) == closed(m, n)
print("brute force (mn <= 10), entry table (m <= 4, n <= 6) and recurrence = closed formula (m <= 7, n <= 15): OK")
