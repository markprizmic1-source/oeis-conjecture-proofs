# Checks for the A298826 note: the definition (via A298674) versus the multiplicative closed form, and each conjecture.
from fractions import Fraction as Fr
from sympy import mobius, divisors, factorint, primerange, nextprime
from math import gcd, prod
NMAX = 400
def T(n, k):            # (A.B)(n,k) = sum_{j | n, j | k} mu(j) j
    return sum(mobius(j)*j for j in divisors(gcd(n, k)))
def a_def(n):           # A298825(n)/n with A298825(n) = sum_{j=1..n} sum_{d|n} T(j,d) T(j+2, n/d)
    return Fr(sum(sum(T(j, d)*T(j+2, n//d) for d in divisors(n)) for j in range(1, n+1)), n)
def a_mult(n):
    r = 1
    for p, e in factorint(n).items(): r *= (e-1) if p == 2 else (1-e)
    return r
data = [1,0,0,1,0,0,0,2,-1,0,0,0,0,0,0,3,0,0,0,0,0,0,0,0,-1,0,-2,0,0,0,0,4,0]
A = [None] + [a_def(n) for n in range(1, NMAX+1)]
print('definition matches data:', [int(A[n]) for n in range(1, len(data)+1)] == data)
print('a(n) multiplicative, a(2^e)=e-1, a(p^e)=1-e (p odd), n <=', NMAX, ':', all(A[n] == a_mult(n) for n in range(1, NMAX+1)))
tau = lambda n: len(divisors(n))
lam = lambda n: (-1)**sum(factorint(n).values())
omega = lambda n: len(factorint(n))
checks = {
 'Suteu: (-1)^(n+1) sum_{d|n} mu(rad d)': lambda n: (-1)**(n+1)*sum((-1)**omega(d) for d in divisors(n)),
 'Oudra: (-1)^(n+1) sum_{d|n} mu(d)tau(d)tau(n/d)': lambda n: (-1)**(n+1)*sum(mobius(d)*tau(d)*tau(n//d) for d in divisors(n)),
 'Schulte: multiplicative, a(p^e) = (-1)^p (e-1)': lambda n: prod(((-1)**p)*(e-1) for p, e in factorint(n).items()),
}
for name, f in checks.items():
    print(name, all(A[n] == f(n) for n in range(1, NMAX+1)))
def A361430(n): return prod(e-1 for e in factorint(n).values())
print('Kotesovec: |a(n)| = A361430(n):', all(abs(A[n]) == A361430(n) for n in range(1, NMAX+1)))
def powerful(n): return all(e >= 2 for e in factorint(n).values())
print('Granvik: a(n) != 0 iff n powerful (A001694):', all((A[n] != 0) == powerful(n) for n in range(1, NMAX+1)))
# Granvik's long formula: c(n) = tau(n) mu(n) + [n = 4m, m odd squarefree] * lambda(n) * 2/3 ;  a = c * tau
def c(n):
    v = tau(n)*mobius(n)
    if n % 4 == 0 and (n//4) % 2 == 1 and mobius(n//4) != 0: v += Fr(2, 3)*lam(n)
    return v
gran = lambda n: sum(c(n//k)*tau(k) for k in divisors(n))
bad = [n for n in range(1, NMAX+1) if gran(n) != A[n]]
print("Granvik's c(n)-formula holds for all n <= %d: %s; first failures: %s" % (NMAX, not bad, bad[:6]), [(n, A[n], gran(n)) for n in bad[:3]])
# Dirichlet series value at s = 1: 2 * twin prime constant
C2 = 1.0
for p in primerange(3, 2*10**6): C2 *= p*(p-2)/(p-1)**2
part = float(sum(A[n]/n for n in range(1, NMAX+1)))
print('2*C2 =', 2*C2, '; partial sum to', NMAX, '=', part)
