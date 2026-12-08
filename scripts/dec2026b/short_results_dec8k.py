#!/usr/bin/env python3
"""A194030/A345347 (column 1 of the Fibonacci interspersion) and A336014 (subdiagonal 2 = A206268(n+2)).
Write-up: notes/dec2026b/short_results_dec8k.md."""
import sympy as sp

A194030 = [1, 2, 4, 3, 6, 7, 5, 9, 10, 11, 8, 14, 15, 16, 12, 13, 22, 23, 24, 17, 18, 21, 35, 36, 37, 25, 26, 19, 34,
           56, 57, 58, 38, 39, 27, 20, 55, 90, 91, 92, 59, 60, 40, 28, 29, 89, 145, 146, 147, 93, 94, 61, 41, 42, 30,
           144, 234, 235, 236, 148, 149, 95, 62, 63, 43, 31]
A345347 = [1, 4, 7, 11, 12, 18, 19, 20, 29, 30, 31, 32, 33, 47, 48, 49, 50, 51, 52, 53, 54, 76, 77, 78, 79, 80, 81,
           82, 83, 84, 85, 86, 87, 88, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138,
           139, 140, 141, 142, 143, 199, 200, 201, 202, 203, 204]
A336014 = [1, 1, 2, 2, 2, 2, 2, 3, 3, 4, 4, 4, 4, 3, 3, 4, 4, 6, 7, 8, 8, 8, 7, 6, 4, 4, 5, 5, 8, 10, 13, 15, 16, 16,
           15, 13, 10, 8, 5, 5, 6, 6, 10, 13, 18, 23, 28, 31, 32, 31, 28, 23, 18, 13, 10, 6, 6, 7, 7, 12, 16, 23, 31,
           41, 51, 59, 63, 63, 59, 51, 41, 31, 23, 16, 12, 7, 7]
A206268 = [1, 1, 1, 3, 4, 8, 13, 23, 39, 67, 114, 194, 329, 557, 941, 1587, 2672, 4492, 7541, 12643, 21171, 35411,
           59166, 98758, 164689, 274393, 456793, 759843, 1263004, 2097872, 3482269, 5776559, 9576639]


def fib(i):
    a, b = 0, 1
    for _ in range(i):
        a, b = b, a + b
    return a


# ---- A194030: f(m) = 1 if m in (1, 2, 3, 5, 8, ...), else 1 + f(m-1); row n lists the m with f(m) = n ----
C = {fib(k) for k in range(2, 40)}
M = 300000
f = [0] * (M + 1)
for m in range(1, M + 1):
    f[m] = 1 if m in C else 1 + f[m - 1]
rows = {}
for m in range(1, M + 1):
    rows.setdefault(f[m], []).append(m)
assert [rows[n][s - n] for s in range(1, 13) for n in range(1, s + 1)][:len(A194030)] == A194030


def a345347(n):                       # F(k+2) + n with k the largest index such that F(k) <= n
    k = 0
    while fib(k + 1) <= n:
        k += 1
    return fib(k + 2) + n


assert [a345347(n) for n in range(len(A345347))] == A345347
assert all(rows[n][0] == a345347(n - 1) for n in range(1, 3000))   # column 1 of A194030 is A345347(n-1)

# ---- A336014 ----
T = {}
for n in range(1, 40):
    row = [0] * (3 * n)
    for k in range(1, 3 * n):
        row[k] = n if k in (1, 2, 3 * n - 2, 3 * n - 1) else T[n - 1][k - 2] + T[n - 1][k - 1]
    T[n] = row
assert [T[n][k] for n in range(1, 8) for k in range(1, 3 * n)] == A336014
x, y, t = sp.symbols('x y t')
F = x * y * (1 + y - x * y) / ((1 - x) ** 2 * (1 - x * y - x * y ** 2))   # sum of U(n, k) x^n y^k, U = T for k <= n+1
P = sp.Poly(sp.expand(sp.series(sp.series(F, x, 0, 14).removeO(), y, 0, 16).removeO()), x, y)
assert all(P.coeff_monomial(x ** n * y ** k) == T[n][k] for n in range(1, 14) for k in range(1, min(n + 1, 15) + 1))
u = t ** 2 / (1 - t)
G = lambda d: t * ((d + 1) / (1 - u) + u / (1 - u) ** 2) + (t ** 2 / (1 - t)) * ((d + 2) / (1 - u) + u / (1 - u) ** 2)
for d in range(-1, 6):                 # diagonal k = n - d, generating function sum_k T(k+d, k) t^k
    s = sp.series(G(d), t, 0, 25).removeO()
    ks = range(max(1, 1 - d), 25)
    assert [s.coeff(t, k) for k in ks] == [T[k + d][k] for k in ks] and all(s.coeff(t, k) == 0 for k in range(1, ks[0]))
    assert sp.cancel(G(d) * (1 - t - t ** 2) ** 2).is_polynomial(t)   # so every diagonal has the order-4 recurrence
A = (2 * t ** 3 - 2 * t ** 2 - t + 1) / (t ** 4 + 2 * t ** 3 - t ** 2 - 2 * t + 1)      # A206268's g.f.
As = sp.series(A, t, 0, 40).removeO()
assert [As.coeff(t, k) for k in range(33)] == A206268
assert sp.simplify(G(2) - (A - 1 - t - t ** 2) / t ** 2) == 0      # subdiagonal 2 = A206268(n+2)
print('all checks passed')
