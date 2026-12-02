"""A224928 (top-1000, rank 180): pairs x <= y with T(x) + T(y) = 2^n, T(x) = x(x+1)/2.
(1) a(n) = 0 for odd n > 1: 2^m + 1 (m = n+2 odd >= 5) is not a sum of two squares.  [proved]
(2) a(n) even for even n > 14: a(n) = d(4^j + 1)/2 with j = n/2 + 1, so (2) <=> 4 | d(4^j+1)
    for j >= 9; a prime Fermat number F_k (k >= 5) would give a(2^k - 2) = 1.  [open]"""
from sympy import factorint, divisor_count, cyclotomic_poly, primefactors
def a_brute(n):
    N = 2**n; c = 0; x = 0
    while x*(x+1)//2 <= N//2:
        r = N - x*(x+1)//2
        # y with y(y+1)/2 = r, y >= x
        y = int(((8*r + 1)**0.5 - 1)//2)
        for yy in (y-1, y, y+1):
            if yy >= x and yy*(yy+1)//2 == r: c += 1
        x += 1
    return c
t = open('/home/claude/data/oeisdata/seq/A224/A224928.seq').read()
data = [int(v) for v in ''.join(l[11:].strip() for l in t.splitlines() if l[:2] in ('%S','%T','%U')).split(',') if v]
for n in range(0, 41): assert a_brute(n) == data[n], n
print('brute force reproduces a(0..40)')
def sum2sq(N):   # N is a sum of two squares iff every prime 3 mod 4 has even exponent
    return all(e % 2 == 0 for p, e in factorint(N).items() if p % 4 == 3)
for n in range(0, len(data)):
    if n % 2 == 1:
        m = n + 2
        assert (data[n] == 0) == (not sum2sq(2**m + 1)) or n == 1
        if n > 1: assert data[n] == 0
    else:
        j = n//2 + 1
        assert data[n] == divisor_count(4**j + 1)//2
print('a(odd n>1) = 0 and a(even n) = d(4^(n/2+1)+1)/2 for all %d listed terms' % len(data))
# the explicit witness of the proof: largest prime p of m; if p >= 5 use Phi_{2p}(2) = (2^p+1)/3,
# else m = 3^a (a >= 2) and use Phi_{2m}(2)/3; it is 3 mod 4 and coprime to the other cyclotomic parts
for m in range(5, 140, 2):
    p = max(primefactors(m))
    W = (2**p + 1)//3 if p >= 5 else int(cyclotomic_poly(2*m, 2))//3
    assert W % 4 == 3
    if m <= 101:
        F = factorint(2**m + 1)
        wit = [q for q, e in factorint(W).items() if q % 4 == 3 and e % 2 == 1]
        assert wit and all(F[q] % 2 == 1 for q in wit), m
print('witness prime q == 3 mod 4 with odd exponent in 2^m+1 found from the proof for odd 5 <= m <= 101')
