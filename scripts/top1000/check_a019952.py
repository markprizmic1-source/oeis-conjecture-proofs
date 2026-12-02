"""A019952 (rank 247): Valianatos's product.  With a_n + b_n = 10n+5, |a_n - b_n| = 1, a_n even:
prod a_n/b_n = Gamma(3/10)Gamma(7/10)/(Gamma(1/5)Gamma(4/5)) = sin(pi/5)/sin(3pi/10) = tan(pi/5) = 1/A019952,
not tan(3pi/10) = A019952 as conjectured (every partial product after the first pair is < 1)."""
from mpmath import mp, mpf, tan, pi, gamma, nprod, inf
mp.dps = 40
# pair the factors for s = 20m+5 and s = 20m+15: (10m+2)/(10m+3) * (10m+8)/(10m+7)
val = nprod(lambda m: (mpf(10*m+2)*(10*m+8))/((10*m+3)*(10*m+7)), [0, inf])
G = gamma(mpf(3)/10)*gamma(mpf(7)/10)/(gamma(mpf(1)/5)*gamma(mpf(4)/5))
print('paired product   =', val)
print('Gamma expression =', G)
print('tan(pi/5)        =', tan(pi/5), '   tan(3pi/10) =', tan(3*pi/10))
assert abs(val - G) < mpf(10)**-30 and abs(G - tan(pi/5)) < mpf(10)**-35
# every paired factor is < 1, so all even-indexed partial products are < 2/3 * (8/7) < 1
assert all((10*m+2)*(10*m+8) < (10*m+3)*(10*m+7) for m in range(10**5))
print('all paired factors < 1; the product cannot equal tan(3pi/10) > 1')
