# Check script for the A139544 note: if x^2+nxy+y^2 and x^2+my^2 represent the same primes then m = u^2 - v^2 (u > v >= 1).
# (1) residue facts mod 8 used in the proof; (2) for n <= 60 and every "bad" m <= 400 (m in {1,4} or m = 2 mod 4)
#     an explicit distinguishing prime < 20000 exists; (3) the m in A139491 are differences of two positive squares.
import math
from sympy import primerange
P = list(primerange(3, 20000))
def rep_Q2(m, p):           # p = x^2 + m y^2 ?
    y = 0
    while m*y*y <= p:
        r = p - m*y*y; x = math.isqrt(r)
        if x*x == r: return True
        y += 1
    return False
def rep_Q1(n, p):           # p = x^2 + n x y + y^2 ?  (4p = X^2 - D Y^2, X = 2x + n y)
    D = n*n - 4
    if D < 0:
        for y in range(0, 2*math.isqrt(p) + 2):
            disc = 4*p - (-D)*y*y
            if disc < 0: break
            X = math.isqrt(disc)
            if X*X == disc and (X - n*y) % 2 == 0: return True
        return False
    if D == 0: return False
    # indefinite: reduce to bounded search using a fundamental-domain bound |y| <= sqrt(4p*eps/D)-ish; use generous search
    lim = 4*math.isqrt(p) + 50
    for y in range(0, lim):
        v = 4*p + D*y*y; X = math.isqrt(v)
        if X*X == v and ((X - n*y) % 2 == 0 or (-X - n*y) % 2 == 0): return True
    return False
# (1) residues
for m in range(2, 200, 4):
    for x in range(0, 40):
        for y in range(0, 40):
            v = x*x + m*y*y
            if v % 2: assert v % 8 in (1, (1 + m) % 8)
for n in range(1, 120):
    for x in range(-30, 31):
        for y in range(-30, 31):
            v = x*x + n*x*y + y*y
            if v % 2 == 1 and v > 0:
                if n % 4 == 2: assert v % 8 == 1
                if n % 4 == 0: assert v % 4 == 1
    if n % 2 == 1:
        t = 1; v = 1 + 4*n*t + 16*t*t; assert v % 8 == 5
# (2) distinguishing primes for bad m, using only exact criteria:
#     m in {1,4}: a prime p = 1 mod 4 with Kronecker (D1/p) = -1 is represented by Q2 but by no form of disc D1;
#     m = 2 mod 4, n even: a prime p = 3 mod 4 represented by Q2 (Q1 represents only odd primes = 1 mod 4);
#     m = 2 mod 4, n odd: an explicit representation of a prime p = 5 mod 8 by Q1 (Q2 represents none).
from sympy import jacobi_symbol
def kron(D, p): return jacobi_symbol(D % p, p)
for n in range(1, 61):
    D1 = n*n - 4
    for m in [1, 4] + list(range(2, 401, 4)):
        ok = (n == 2)
        if not ok and m in (1, 4):
            ok = any(p % 4 == 1 and D1 % p != 0 and kron(D1, p) == -1 and rep_Q2(m, p) for p in P)
        elif not ok and n % 2 == 0:
            ok = any(p % 4 == 3 and rep_Q2(m, p) for p in P)
        elif not ok:
            ok = any(p % 8 == 5 and rep_Q1(n, p) for p in P)
        assert ok, (n, m)
# (3) A139491 terms are differences of two positive squares
A139491 = [3,8,9,12,15,16,21,24,40,45,48,60,72,120,168,240,840,1848]
diffsq = lambda m: any(u*u - m > 0 and math.isqrt(u*u - m)**2 == u*u - m for u in range(1, m + 2))
assert all(diffsq(m) for m in A139491)
assert not any(diffsq(m) for m in (1, 2, 4, 6, 10, 14, 18))
print('A139544: residue facts, distinguishing primes (n <= 60, bad m <= 400) and A139491 check passed')
