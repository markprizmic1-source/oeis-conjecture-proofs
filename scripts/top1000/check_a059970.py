"""A059970 (bonus, rank 1317): nim-factorials.
Checks the two conjectures directly and the lemmas used in the proof
(notes/top1000/a059970_nim_factorials.md)."""
from functools import lru_cache
import random

@lru_cache(maxsize=None)
def nm(a, b):                      # nim product (Conway); field of char 2 on the naturals
    if a < 2 or b < 2: return a*b
    m = max(a, b); k = 0
    while (1 << (1 << (k+1))) <= m: k += 1
    h = 1 << k; F = 1 << h         # F = 2^(2^k) is the largest Fermat 2-power <= max(a,b)
    a1, a0, b1, b0 = a >> h, a & (F-1), b >> h, b & (F-1)
    c11, c00 = nm(a1, b1), nm(a0, b0)
    mid = nm(a1 ^ a0, b1 ^ b0) ^ c00          # a1b1 + a1b0 + a0b1
    return (mid << h) ^ c00 ^ nm(c11, F >> 1)   # F*F = F + F/2

def npow(a, e):
    r = 1
    while e:
        if e & 1: r = nm(r, a)
        a = nm(a, a); e >>= 1
    return r

# sanity: small nim facts and field axioms
assert nm(2,2) == 3 and nm(2,3) == 1 and nm(4,4) == 6 and nm(16,16) == 24
for _ in range(3000):
    a, b, c = (random.randrange(1 << 20) for _ in range(3))
    assert nm(nm(a,b),c) == nm(a,nm(b,c)) and nm(a, b ^ c) == nm(a,b) ^ nm(a,c)

# OEIS data
t = open('/home/claude/data/oeisdata/seq/A059/A059970.seq').read()
data = [int(v) for v in ''.join(l[11:].strip() for l in t.splitlines() if l[:2] in ('%S','%T','%U')).split(',') if v]
fac = [1]
for n in range(1, (1 << 17) + 1): fac.append(nm(fac[-1], n))
assert fac[1:len(data)+1] == data
print('OEIS data reproduced (%d terms)' % len(data))

# Conjecture (1): NimFact(2^n - 1) = 1 ; Conjecture (2): NimFact(2^n + 2^(n-1) - 1) = 2
for n in range(1, 18): assert fac[(1 << n) - 1] == 1
for n in range(1, 17): assert fac[(1 << n) + (1 << (n-1)) - 1] == 2
print('conjecture (1) checked for n<=17, conjecture (2) for n<=16')

def L(k, x):                       # subspace polynomial of V_k = {0..2^k-1}, evaluated at x
    r = 1
    for v in range(1 << k): r = nm(r, x ^ v)
    return r

# Lemma 1: L_k(x) = L_{k-2^j}(x^q + x) for 2^j <= k < 2^(j+1), q = 2^(2^j)
for k in range(1, 11):
    j = k.bit_length() - 1; q = 1 << (1 << j)       # 2^j <= k < 2^(j+1)
    for _ in range(20):
        x = random.randrange(1 << 40)
        assert L(k, x) == L(k - (1 << j), npow(x, q) ^ x), (k, x)
print('Lemma 1 checked for k<=10 at random points')

# X^q = X + 1 for X = q = 2^(2^j); case-B quantities Z = Y^q + Y = X*e1 + e2 with e1 = 1
for j in range(0, 5):
    q = X = 1 << (1 << j)
    assert npow(X, q) == X ^ 1
    Y = 1 << (1 << (j+1)); Z = npow(Y, q) ^ Y
    d = X >> 1; e1 = 0; dd = d
    for _ in range(1 << j): e1 ^= dd; dd = nm(dd, dd)
    assert e1 == 1 and Z in (X, X ^ 1), (j, Z)
print('X^q = X+1 and Y^q + Y in {X, X+1}, Tr(X/2) = 1 checked for j<=4')

# G(k) = L_k(2^(k+1)) = 2
for k in range(0, 17): assert L(k, 1 << (k+1)) == 2
print('G(k) = 2 for k<=16; all checks passed')
