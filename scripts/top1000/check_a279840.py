# Check script for the A279840 note (3-adic valuation of n![x^n] exp(Integral exp(x^2))).
# Verifies: (1) closure lemma for the weight w(n)=floor((n+6)/9); (2) residues of each factor;
# (3) the product of residues equals rho(A); (4) factor bounds V(k,j); (5) the congruence pattern.
from math import factorial, comb
from fractions import Fraction as Fr
N = 400
def v3(x):
    if x == 0: return 10**9
    x = abs(x); c = 0
    while x % 3 == 0: x //= 3; c += 1
    return c
def vq(q):  # 3-adic valuation of a rational
    q = Fr(q); return v3(q.numerator) - v3(q.denominator)
w = lambda n: (n + 6) // 9
# sequence via a(n+1) = sum_k n!/((n-2k)! k!) a(n-2k)
a = [1]
for n in range(N):
    a.append(sum(factorial(n)//(factorial(n-2*k)*factorial(k))*a[n-2*k] for k in range(n//2+1)))
assert a[:12] == [1,1,1,3,9,33,153,723,4209,25377,172689,1269699]
# (1) closure lemma: v3(C(n,k)) + w(k) + w(n-k) >= w(n)
for n in range(0, 600):
    for k in range(n+1):
        assert v3(comb(n,k)) + w(k) + w(n-k) >= w(n), (n,k)
# residue map rho on e.g.f. coefficient lists (integers, in M)
def rho(g, M=N):
    out = []
    for n in range(M+1):
        assert v3(g[n]) >= w(n), ('not in M', n)
        out.append((Fr(g[n], 3**w(n))) % 3 if g[n] else 0)
    return [int(Fr(x).numerator * pow(Fr(x).denominator, -1, 3)) % 3 if x else 0 for x in out]
def rmul(r, s, M=N):  # product in M/3M
    out = [0]*(M+1)
    for n in range(M+1):
        t = 0
        for k in range(n+1):
            if r[k] == 0 or s[n-k] == 0: continue
            e = w(k) + w(n-k) - w(n)
            c = Fr(comb(n,k)) * Fr(3)**e
            assert c.denominator % 3 != 0
            cm = (c.numerator * pow(c.denominator, -1, 3)) % 3
            t += cm * r[k] * s[n-k]
        out[n] = t % 3
    return out
# exact e.g.f. coefficients of exp(c x^d): at dj -> (dj)! c^j / j!
def expmono(c, d, M=N):
    g = [Fr(0)]*(M+1)
    for j in range(M//d + 1):
        g[d*j] = Fr(factorial(d*j)) * Fr(c)**j / factorial(j)
    return g
def egf_mul(g, h, M=N):
    return [sum(comb(n,k)*g[k]*h[n-k] for k in range(n+1)) for n in range(M+1)]
# Artin-Hasse E_3 up to degree M (o.g.f. coefficients must be 3-integral)
M2 = 120
logAH = [Fr(0)]*(M2+1)
p = 1
while p <= M2: logAH[p] = Fr(1, p); p *= 3
# exp of a series (o.g.f.)
def oexp(L, M):
    E = [Fr(0)]*(M+1); E[0] = Fr(1)
    for n in range(1, M+1):
        E[n] = sum(k*L[k]*E[n-k] for k in range(1, n+1)) / n
    return E
AH = oexp(logAH, M2)
assert all(Fr(c).denominator % 3 != 0 for c in AH), 'AH not 3-integral'
eAH = [AH[n]*factorial(n) for n in range(M2+1)]
assert all(x.denominator == 1 for x in eAH)
rAH = rho([int(x) for x in eAH], M2)
assert rAH[:9] == [1,1,1,1,0,1,0,0,0] and not any(rAH[9:]), rAH[:20]
# exp(-x^{3^i}/3^i), i>=2 : in 1+3M
for i in (2,3,4):
    d = 3**i
    g = expmono(Fr(-1, d), d, M2)
    for n in range(1, M2+1):
        if g[n]: assert vq(g[n]) >= w(n) + 1
# factors exp(x^{2k+1}/((2k+1)k!)), k>=2: exact valuations V(k,j)
def V(k, j):
    d = 2*k+1
    return vq(Fr(factorial(d*j), factorial(j)) / (Fr(d*factorial(k))**j))
for k in range(2, 60):
    d = 2*k+1
    for j in range(1, 80):
        vv = V(k, j)
        if k == 4: assert vv == w(9*j) == j
        elif (k, j) in ((2,1), (3,1)): assert vv == w(d*j) == 1
        else: assert vv >= w(d*j) + 1, (k, j, vv)
# u_k = v3((2k)!/k!) analytic tail: for k>=22, 9*u_k - (2k+1) >= 15
for k in range(22, 3000):
    assert 9*vq(Fr(factorial(2*k), factorial(k))) - (2*k+1) >= 15
# (9j)!/(j! 3^{4j}) == 1 mod 3 and residue of exp(x^9/216) is (-1)^j
for j in range(1, 60):
    q = Fr(factorial(9*j), factorial(j)*3**(4*j)); assert q.denominator == 1 and q.numerator % 3 == 1
# residues of the three special factors
r5 = rho([int(x) for x in expmono(Fr(1,10), 5, M2)], M2)
r7 = rho([int(x) for x in expmono(Fr(1,42), 7, M2)], M2)
g9 = expmono(Fr(1,216), 9, M2)
assert all(x.denominator == 1 for x in g9)
r9 = rho([int(x) for x in g9], M2)
assert r5[5] == 1 and not any(r5[1:5]+r5[6:]) and r7[7] == 1 and not any(r7[1:7]+r7[8:])
assert all(r9[n] == ((-1)**(n//9)) % 3 if n % 9 == 0 else r9[n] == 0 for n in range(M2+1))
prod = rmul(rmul(rmul(rAH, r5, M2), r7, M2), r9, M2)
rA = rho(a, M2)
assert prod == rA, 'residue product mismatch'
c = [1,1,1,1,0,2,0,1,2]
for n in range(N+1):
    m, r = divmod(n, 9)
    assert v3(a[n]) >= w(n)
    assert (a[n] // 3**w(n)) % 3 == (c[r] * (-1)**m) % 3
    if r == 2: assert v3(a[n]) == m
print('A279840: all checks passed (closure lemma n<600, factors, residue product to n=%d, pattern to n=%d)' % (M2, N))
