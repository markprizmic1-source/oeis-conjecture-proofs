#!/usr/bin/env python3
"""Checks for the partial proof of Z.-W. Sun's conjecture on OEIS A208425.

a(n) = sum_k T(n,k),  T(n,k) = (n+k)! / ((n-2k)! k!^3) = C(n+k,2k) C(2k,k) C(n-k,k).
Standard library only.
"""
from fractions import Fraction as Fr
from math import comb, factorial as F

PRIMES = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]

def T(n, k):
    return F(n + k) // (F(n - 2 * k) * F(k) ** 3) if 0 <= 2 * k <= n else 0

def a(n):
    return sum(T(n, k) for k in range(n // 2 + 1))

def vp(x, p):
    x = Fr(x)
    if x == 0:
        return 10**9
    a_, b_, c = x.numerator, x.denominator, 0
    while a_ % p == 0: a_ //= p; c += 1
    while b_ % p == 0: b_ //= p; c -= 1
    return c

ok = True
def check(cond, msg):
    global ok
    if not cond:
        ok = False
        print("FAIL:", msg)

for p in PRIMES:
    n0 = (p - 1) // 2
    # Lemma 2 ingredients
    check(sum((-1)**r * Fr(comb(p - r, r), p - r) for r in range(1, n0 + 1)) == 0, f"Lucas identity p={p}")
    for r in range(1, n0 + 1):
        lhs = Fr(comb(p + r, 2 * r) * comb(2 * r, r))
        rhs = p * (-1)**(r - 1) * (1 + Fr(p, r)) / r
        check(vp(lhs - rhs, p) >= 3, f"C(p+r,2r)C(2r,r) expansion p={p} r={r}")
    check((a(p) - 1) % p**3 == 0, f"a(p)=1 mod p^3, p={p}")
    # Sun-Tauraso input
    check(vp(sum(Fr(comb(2 * r, r), r) for r in range(1, p)), p) >= 2, f"Sun-Tauraso p={p}")

# Lemma 1 (blocks) and Lemma 3 (Jacobsthal) and the theorem, for small p
for p in PRIMES[:6]:
    for n in range(1, 3 * p if p < 13 else 2 * p):
        for j in range(0, n // 2 + 1):
            blk = sum(T(p * n, p * j + r) for r in range(1, p))
            check(blk % p**3 == 0, f"block p={p} n={n} j={j}")
            check((T(p * n, p * j) - T(n, j)) % p**3 == 0, f"Jacobsthal p={p} n={n} j={j}")
        check((a(p * n) - a(n)) % p**3 == 0, f"a(pn)=a(n) mod p^3 p={p} n={n}")
        if n % p:
            check(vp(Fr(a(p * n) - a(n), (p * n) ** 3), p) >= 0, f"Sun's conjecture p={p} n={n}")

# Conjecture (blockwise, case p | n): (B_s - B_{s-1})/T(n,j) in p^{3s} Z_(p); exponent sharp.
def B(s, p, n, j):
    return sum(T(p**s * n, p**s * j + t) for t in range(p**s))
for p, s, nmax in [(5, 2, 15), (7, 2, 21), (5, 3, 8), (7, 3, 5)]:
    vals = [vp(Fr(B(s, p, n, j) - B(s - 1, p, n, j), T(n, j)), p)
            for n in range(1, nmax) for j in range(n // 2 + 1)]
    check(min(vals) == 3 * s, f"blockwise conjecture p={p} s={s} (min {min(vals)})")
# telescoping certificate and constant-term representation
for N in range(1, 30):
    for k in range(N // 2 + 1):
        check(T(N, k) * ((N+k+1)*(N-2*k)*(N-2*k-1) - k**3) == (k+1)**3 * T(N, k+1) - k**3 * T(N, k), "telescoping")
    check(a(N) == sum(comb(N, k) * comb(k, N - k) * comb(2*N - k, N) for k in range(N + 1)), "CT representation")



# Pan--Sun representation and the full conjecture (credited to Pan--Sun, arXiv:2012.05121)
from math import comb as _c
from fractions import Fraction as _Fr
import sympy as _sp
_x=_sp.symbols('x')
for n in range(0,25):
    lhs=sum(_c(n,k)**3*_x**k for k in range(n+1))
    rhs=sum(_c(n,k)*_c(n-k,k)*_c(n+k,k)*_x**k*(1+_x)**(n-2*k) for k in range(n//2+1))
    check(_sp.expand(lhs-rhs)==0, f"MacMahon n={n}")
# a(n) = sum C(n,k)^3 (-w)^(2k-n): verify exactly in Z[w] with w^2=-1-w
def _mul(u,v): return (u[0]*v[0]-u[1]*v[1], u[0]*v[1]+u[1]*v[0]-u[1]*v[1])  # (a+bw)(c+dw), w^2=-1-w
def _pw(u,e):
    r=(1,0)
    for _ in range(e): r=_mul(r,u)
    return r
mw=(0,-1); mw_inv=_pw(mw,5)  # (-w)^6=1
for n in range(0,60):
    tot=(0,0)
    for k in range(n+1):
        e=(2*k-n)%6; t=_pw(mw,e); cc=_c(n,k)**3
        tot=(tot[0]+cc*t[0],tot[1]+cc*t[1])
    check(tot==(a(n),0), f"cube identity n={n}")
# full Sun conjecture including p | n
for p in [5,7,11]:
    for n in range(1,(60 if p<11 else 25)):
        check(vp(Fr(a(p*n)-a(n),(p*n)**3),p)>=0, f"full Sun p={p} n={n}")
print("Pan-Sun section checks done")
print("all checks passed" if ok else "SOME CHECKS FAILED")
