# A207569: G.f. A(x) = sum_{n>=0} prod_{k=1..n} ((1+x)^(2k-1) - 1).  Bala's conjectural g.f.s, checked to x^M:
#  C1 = sum (-1)^n prod_{k=1..n} (1 + (-1/(1+x))^k)
#  C2 = sum (-1)^n (1+x)^(n+1) prod_{k=1..n} (1 + (-1)^k (1+x)^k)^2
#  C3 = (1/2)(1 + sum_{n>=0} (1+x)^-(n+1) prod_{k=1..n} (1 + (-1)^k (1+x)^-k))
# C1 = C3 is proved in the note (telescoping); here all four series are compared coefficientwise.
from fractions import Fraction as Fr
from math import comb
import sys
M = int(sys.argv[1]) if len(sys.argv) > 1 else 60
def mul(a, b):
    c = [0] * M
    for i, u in enumerate(a):
        if u:
            for j in range(M - i):
                if b[j]: c[i + j] += u * b[j]
    return c
add = lambda a, b: [u + v for u, v in zip(a, b)]
sc = lambda a, s: [u * s for u in a]
def qpow(k):
    if k >= 0: return [comb(k, i) for i in range(M)]
    out = []; c = Fr(1)
    for i in range(M): out.append(c); c = c * (k - i) / (i + 1)
    return out
one = [1] + [0] * (M - 1)
val = lambda a: next((i for i, u in enumerate(a) if u), M)
A = [0] * M; t = one[:]; n = 0
while val(t) < M:
    A = add(A, t); n += 1; t = mul(t, add(qpow(2 * n - 1), sc(one, -1)))
C1 = [0] * M; t = one[:]; n = 0
while val(t) < M:
    C1 = add(C1, sc(t, (-1) ** n)); n += 1; t = mul(t, add(one, sc(qpow(-n), (-1) ** n)))
C3 = [Fr(1, 2)] + [0] * (M - 1); t = one[:]; n = 0
while True:
    term = mul(t, qpow(-(n + 1)))
    if val(t) >= M: break
    C3 = add(C3, sc(term, Fr(1, 2))); n += 1; t = mul(t, add(one, sc(qpow(-n), (-1) ** n)))
C2 = [0] * M; t = one[:]; n = 0
while True:
    term = mul(sc(t, (-1) ** n), qpow(n + 1))
    if val(term) >= M: break
    C2 = add(C2, term); n += 1; fct = add(one, sc(qpow(n), (-1) ** n)); t = mul(t, mul(fct, fct))
print('A  =', [int(u) for u in A[:12]], '...')
print(f'through x^{M - 1}:  C1 == A: {C1 == A}   C3 == A: {C3 == A}   C2 == A: {C2 == A}')
