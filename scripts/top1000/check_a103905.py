# Checks for the A103905 note (Bala's Vandermonde-sum formula, with the index shift).
from fractions import Fraction as Fr
from math import factorial as F, prod
from itertools import product
def PP(a, b, c):   # MacMahon: plane partitions in an a x b x c box
    return Fr(prod(h+i+j-1 for h in range(1, a+1) for i in range(1, b+1) for j in range(1, c+1)),
              prod(h+i+j-2 for h in range(1, a+1) for i in range(1, b+1) for j in range(1, c+1)))
def T(n, k): return prod(Fr(F(j)*F(j+2*n), F(j+n)**2) for j in range(k))     # entry's formula (k >= 0)
print('entry formula = PP(n,n,k):', all(T(n, k) == PP(n, n, k) for n in range(1, 7) for k in range(0, 7)))
def vsum(n, N):    # sum over x in [1..N]^n of Vandermonde^2, normalized as in the entry
    tot = 0
    for x in product(range(1, N+1), repeat=n):
        tot += prod((x[j]-x[i])**2 for i in range(n) for j in range(i+1, n))
    return Fr(tot, prod(F(j) for j in range(n))**2 * F(n))
print('literal statement T(n,k) = vsum(n,k) fails, e.g. T(2,1) =', T(2, 1), 'vs', vsum(2, 1))
print('shifted statement T(n,k) = vsum(n, k+n) for n<=4, k<=5:', all(T(n, k) == vsum(n, k+n) for n in range(1, 5) for k in range(0, 6 if n < 4 else 3)))
# discrete Chebyshev norms h_j(N) = (j!)^4/((2j)!(2j+1)!) * (N+j)!/(N-j-1)!  (monic OPs, uniform weight on {1..N})
def monic_norms(N, J):
    xs = list(range(1, N+1)); P = [[Fr(1)]]   # coefficient lists, low degree first
    ev = lambda c, x: sum(ci*x**i for i, ci in enumerate(c))
    norms = []
    for j in range(J):
        # Gram-Schmidt: p_j = x^j - sum proj
        c = [Fr(0)]*j + [Fr(1)]
        for q, hq in zip(P[1:], norms):
            coef = Fr(sum(x**j*ev(q, x) for x in xs), 1)/hq
            c = [a - coef*(q[i] if i < len(q) else 0) for i, a in enumerate(c)]
        if j == 0: c = [Fr(1)]
        P.append(c); norms.append(sum(ev(c, x)**2 for x in xs))
    return norms
ok = all(monic_norms(N, min(N, 7))[j] == Fr(F(j)**4*F(N+j), F(2*j)*F(2*j+1)*F(N-j-1)) for N in range(1, 12) for j in range(min(N, 7)))
print('discrete Chebyshev norms formula (N<=11, j<=6):', ok)
G = lambda n, N: prod(Fr(F(j)**2*F(N+j), F(N-j-1)*F(2*j)*F(2*j+1)) for j in range(n))
print('Heine product G(n, k+n) = T(n,k), n,k <= 25:', all(G(n, k+n) == T(n, k) for n in range(1, 26) for k in range(0, 26)))
