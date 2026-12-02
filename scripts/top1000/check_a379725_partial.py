# A379725: a(n) = A023900(n*A000396(n)), A023900(m) = prod_{p | m} (1-p).  Conjecture (entry):
# a(n) = (-1)^(n+1) * A023900(n) * A023900(A000396(n)).  Identity used: f(ab) = f(a) f(b) / f(rad gcd(a,b)).
from sympy import factorint
import sys
sys.path.insert(0, '/home/claude/run/scripts')
from kimberling_batch import data
def f(m):
    out = 1
    for p in factorint(m): out *= 1 - p
    return out
mers = [2, 3, 5, 7, 13, 17, 19, 31, 61, 89]           # first Mersenne exponents
P = [2 ** (p - 1) * (2 ** p - 1) for p in mers]
d = data('A379725')
for n in range(1, len(d) + 1):
    if n > len(P): break
    assert f(n * P[n - 1]) == d[n - 1]
    assert d[n - 1] == (-1) ** (n + 1) * f(n) * f(P[n - 1])
    assert (2 ** mers[n - 1] - 1) > n          # the Mersenne prime never divides n
print('data and conjectured formula agree for n <=', min(len(d), len(P)), '; M_n > n checked')
