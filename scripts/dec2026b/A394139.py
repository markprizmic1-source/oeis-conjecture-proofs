#!/usr/bin/env python3
"""A394139: -1/A(x) = -1/x + (g.f. of A244062).  Proof in notes/dec2026b/A394139.md.

Checks:
  1. (1 - xG)^4 * P(x, x/(1 - xG)) == x^5 * E(x, G) as polynomials in x, G;
  2. P(x, x(1 + x w)) == x^5 * R(x, w), with R(0, w) = w - 1;
  3. G from G = 2/(1 - xG^2) - 1/(1 - xG) reproduces the listed terms of A244062;
  4. x/(1 - xG) reproduces the listed terms of A394139 and satisfies the quartic to O(x^N).
"""
import sympy as sp

A244062 = [1, 1, 4, 21, 124, 786, 5228, 36005, 254568, 1837214, 13479308, 100239418,
           753880440, 5724153044, 43820345784, 337850230061, 2621033435856,
           20445810352950, 160271222750348, 1261838520251886, 9973780991950168,
           79115475268744044, 629605388017281768, 5025263773704414050]
A394139 = [0, 1, 1, 2, 7, 34, 194, 1208, 7947, 54318, 381918, 2744560, 20068358,
           148829716, 1116773044, 8463323632, 64683640051, 497999144726,
           3858699223862, 30067745845088, 235468907374386, 1852285897565836,
           14629457346782604, 115964861319175536, 922269694511198782]
N = 60

x, A, G, w = sp.symbols('x A G w')
P = (x - 1)*A**4 + (-2*x**2 + 3*x - 1)*A**3 + (-2*x**2 + 3*x)*A**2 - 3*x**2*A + x**3
E = x**2*G**4 - x*G**3 - 2*x*G**2 + 2*x*G + G - 1
R = -1 + (1 - 2*x)*w + x*w**2 + x*(x - 1)*(2*x + 1)*w**3 + x**3*(x - 1)*w**4

# 1. the substitution identity
lhs = sp.cancel((1 - x*G)**4 * P.subs(A, x/(1 - x*G)))
assert sp.expand(lhs - x**5*E) == 0
assert sp.expand(G*(1 - x*G**2)*(1 - x*G) - 2*(1 - x*G) + (1 - x*G**2) - E) == 0
# 2. the uniqueness reduction
assert sp.expand(P.subs(A, x*(1 + x*w)) - x**5*R) == 0
assert sp.expand(R.subs(x, 0)) == w - 1
print("symbolic identities: OK")


# integer power series mod x^N
def mul(a, b):
    c = [0]*N
    for i, ai in enumerate(a):
        if ai:
            for j in range(N - i):
                c[i + j] += ai*b[j]
    return c


def inv1(a):                       # inverse of a series with constant term 1
    assert a[0] == 1
    b = [1] + [0]*(N - 1)
    for n in range(1, N):
        b[n] = -sum(a[k]*b[n - k] for k in range(1, n + 1))
    return b


def shift(a):                      # multiply by x
    return [0] + a[:N - 1]


one = [1] + [0]*(N - 1)
g = one[:]
for _ in range(N + 1):             # each pass fixes at least one more coefficient
    t1 = inv1([one[i] - shift(mul(g, g))[i] for i in range(N)])
    t2 = inv1([one[i] - shift(g)[i] for i in range(N)])
    g = [2*t1[i] - t2[i] for i in range(N)]
assert g[:len(A244062)] == A244062
print("G reproduces the %d listed terms of A244062: OK" % len(A244062))

B = shift(inv1([one[i] - shift(g)[i] for i in range(N)]))
assert B[:len(A394139)] == A394139
print("x/(1 - xG) reproduces the %d listed terms of A394139: OK" % len(A394139))

B2 = mul(B, B); B3 = mul(B2, B); B4 = mul(B3, B)


def pol(cs):
    return cs + [0]*(N - len(cs))


terms = [mul(pol([-1, 1]), B4), mul(pol([-1, 3, -2]), B3), mul(pol([0, 3, -2]), B2),
         mul(pol([0, 0, -3]), B), pol([0, 0, 0, 1])]
assert all(sum(t[i] for t in terms) == 0 for i in range(N))
print("P(x, x/(1 - xG)) = O(x^%d): OK" % N)

# -1/A = -1/x + G: (1/x)(1 - xG) is 1/A, i.e. B * (1 - xG) = x
assert mul(B, [one[i] - shift(g)[i] for i in range(N)]) == shift(one)
print("OK")
