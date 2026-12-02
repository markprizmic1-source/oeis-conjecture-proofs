# Check script for the A272102 note (Taylor coefficients of the incomplete elliptic integral F(m, phi)).
from fractions import Fraction as Fr
from math import comb, factorial
H = 41  # odd h up to H
def sin_pow_egf(s, N):
    # e.g.f. coefficients e_s(n) = n! [phi^n] sin(phi)^(2s), via the finite Fourier expansion
    out = []
    for n in range(N+1):
        if n % 2: out.append(Fr(0)); continue
        v = Fr(comb(2*s, s), 4**s) if n == 0 else Fr(0)
        for j in range(1, s+1):
            v += Fr(2, 4**s) * (-1)**j * comb(2*s, s-j) * ((-1)**(n//2)) * (2*j)**n
        out.append(v)
    return out
def t(h, s):
    c = Fr(comb(2*s, s), 4**s)
    return c * sin_pow_egf(s, h)[h-1]
# compare with the DATA (rows h = 1,3,...,17)
data = [1,0,1,0,-4,9,0,16,-180,225,0,-64,3024,-12600,11025,0,256,-48960,529200,-1323000,893025,
        0,-1024,785664,-20275200,110602800,-196465500,108056025]
flat = [t(h, s) for h in range(1, 15, 2) for s in range(0, (h+1)//2)]
assert flat == data, (flat[:20])
# independent check against the power series of (1 - m sin^2)^(-1/2) via sympy for small h
import sympy as sp
m, ph = sp.symbols('m phi')
ser = sp.series(sp.integrate(sp.series(1/sp.sqrt(1 - m*sp.sin(ph)**2), ph, 0, 14).removeO(), ph), ph, 0, 14).removeO()
for h in range(1, 14, 2):
    poly = sp.expand(ser.coeff(ph, h) * sp.factorial(h))
    for s in range(0, (h+1)//2):
        assert sp.Rational(poly.coeff(m, s)) == t(h, s)
# the conjectured recurrence, boundary values, and t(h,1)
for h in range(3, H+1, 2):
    assert t(h, 0) == 0
    for s in range(1, (h+1)//2):
        assert t(h, s) == -((2*s)**2 * t(h-2, s) - (2*s-1)**2 * t(h-2, s-1)), (h, s)
    assert t(h, 1) == (-1)**((h+1)//2) * 4**((h-3)//2)
for s in range(1, 20):
    for h in range(1, 2*s, 2): assert t(h, s) == 0
# the stated t(h,2) formula holds only in absolute values: |t(h,2)| = 16|t(h-2,2)| + 9*2^(h-5)
assert t(7, 2) == (-1)**3 * (16*t(5, 2) + 9*2**2)
assert t(9, 2) != (-1)**4 * (16*t(7, 2) + 9*2**4)          # literal signed reading fails at h = 9
for h in range(7, H+1, 2):
    assert abs(t(h, 2)) == 16*abs(t(h-2, 2)) + 9*2**(h-5)
    assert t(h, 2) == -16*t(h-2, 2) + 9*(-1)**((h-1)//2)*2**(h-5)
print('A272102: all checks passed up to h = %d' % H)
