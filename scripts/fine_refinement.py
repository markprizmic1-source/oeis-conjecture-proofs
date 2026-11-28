"""Numerical check of Fine's refinement of Euler's theorem used for A118301/A118302:
distinct partitions of n with largest part k  <->  odd partitions mu of n with (mu_1-1)/2 + len(mu) = k."""
from collections import Counter
def distinct(n, maxp=None):
    maxp = n if maxp is None else maxp
    if n == 0: yield []; return
    for p in range(min(n, maxp), 0, -1):
        for r in distinct(n - p, p - 1): yield [p] + r
def odd(n, maxp=None):
    maxp = (n if n % 2 else n - 1) if maxp is None else maxp
    if n == 0: yield []; return
    for p in range(maxp if maxp % 2 else maxp - 1, 0, -2):
        if p <= n:
            for r in odd(n - p, p): yield [p] + r
print("Fine's refinement holds for n < 40:",
      all(Counter(max(p) for p in distinct(n)) == Counter((max(p) - 1) // 2 + len(p) for p in odd(n)) for n in range(1, 40)))
