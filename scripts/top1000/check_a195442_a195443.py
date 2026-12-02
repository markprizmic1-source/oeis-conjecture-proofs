# A195442: 1 = sum a(n) x^n / prod_{k=1}^{n+1} (1+kx)^4.  A195443 = sqrt(A).
# Proof facts checked: a(2m+1) == 0 (mod 4); sum a(2m) v^m == C(v)^2 (mod 4), C = Catalan g.f.;
# sqrt(A) integral; parity patterns.
from fractions import Fraction
from math import comb
N = 150
def inv_series(n, M):
    c = [1] + [0]*M
    for k in range(1, n+2):
        for _ in range(4):
            for i in range(1, M+1): c[i] += -k*c[i-1]
    return c
a = []; S = [0]*(N+1)
for n in range(N+1):
    an = (1 if n == 0 else 0) - S[n]; a.append(an)
    iv = inv_series(n, N - n)
    for i in range(N - n + 1): S[n+i] += an*iv[i]
ok = a[:8] == [1, 4, 38, 604, 13797, 416168, 15711490, 715565508]
ok &= all(a[2*m+1] % 4 == 0 for m in range(N//2))
Cat = [comb(2*k, k)//(k+1) for k in range(N+1)]
C2 = [sum(Cat[i]*Cat[m-i] for i in range(m+1)) for m in range(N//2+1)]
ok &= all((a[2*m] - C2[m]) % 4 == 0 for m in range(N//2+1))
R = [Fraction(1)]
for n in range(1, N+1):
    R.append((Fraction(a[n]) - sum((R[i]*R[n-i] for i in range(1, n)), Fraction(0)))/2)
ok &= all(r.denominator == 1 for r in R)
R = [int(r) for r in R]
ok &= R[:6] == [1, 2, 17, 268, 6218, 191092]
pow2m = lambda n: n > 0 and (n & (n-1)) == 0
ok &= all((a[n] % 2 == 1) == (n % 4 == 0 and pow2m(n//4 + 1)) for n in range(N+1))       # n = 2^(j+2)-4
ok &= all((R[n] % 2 == 1) == (n % 2 == 0 and pow2m(n//2 + 1)) for n in range(N+1))       # n = 2^(j+1)-2
print('A195442/A195443 checks:', ok)
