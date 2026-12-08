#!/usr/bin/env python3
"""A168043: |S(n)| = L(n+1) - n, with S(1) = {1}, S(n) = {x+1, x+2, 2x : x in S(n-1)}.
Write-up: notes/dec2026b/A168043.md."""
from collections import deque

import sympy as sp

A168043 = [1, 2, 4, 7, 13, 23, 40, 68, 114, 189, 311, 509, 830, 1350, 2192, 3555, 5761, 9331]
L = [2, 1]
for _ in range(80):
    L.append(L[-1] + L[-2])

# the sets themselves
S = [None, {1}]
for n in range(2, 25):
    S.append({y for x in S[-1] for y in (x + 1, x + 2, 2 * x)})
assert [len(S[n]) for n in range(1, 19)] == A168043
assert all(len(S[n]) == L[n + 1] - n for n in range(2, 25))

# f(m) = least number of steps from 1 to m
M = 1 << 21
f = [None] * (M + 1)
f[1] = 0
q = deque([1])
while q:
    x = q.popleft()
    for y in (x + 1, x + 2, 2 * x):
        if y <= M and f[y] is None:
            f[y] = f[x] + 1
            q.append(y)
assert f[1:6] == [0, 1, 1, 2, 2]
assert all(f[m] == f[m // 2] + 1 + m % 2 for m in range(6, M + 1))      # Lemma 1
assert all(f[y] <= f[y - 1] + 1 for y in range(2, M + 1))
# Lemma 2: m is reachable in exactly k steps iff f(m) <= k <= m - 1
for n in range(1, 20):
    assert S[n] == {m for m in range(1, 3 * 2 ** n) if f[m] <= n - 1 <= m - 1}
# level sizes are Lucas numbers, and N(k) = #{m : f(m) <= k} = L(k+2) - 1
for k in range(2, 20):
    assert sum(1 for m in range(1, 3 * 2 ** k) if f[m] == k) == L[k]
# the other conjectured formulas follow from a(n) = L(n+1) - n
a = lambda n: 1 if n == 1 else L[n + 1] - n
assert all(a(n) == a(n - 1) + a(n - 2) + n - 3 for n in range(4, 60))
assert all(a(n) == 3 * a(n - 1) - 2 * a(n - 2) - a(n - 3) + a(n - 4) for n in range(6, 60))
x = sp.symbols('x')
g = x * (1 - x + x ** 4) / ((1 - x) ** 2 * (1 - x - x ** 2))
gs = sp.series(g, x, 0, 40).removeO()
assert [gs.coeff(x, n) for n in range(1, 40)] == [a(n) for n in range(1, 40)]
phi = (1 + sp.sqrt(5)) / 2
e = phi * sp.exp(phi * x) - sp.exp(-x / phi) / phi - x * (1 + sp.exp(x)) - 1
es = sp.series(e, x, 0, 16).removeO()
assert all(sp.simplify(es.coeff(x, n) * sp.factorial(n) - (a(n) if n else 0)) == 0 for n in range(16))
print('all checks passed')
