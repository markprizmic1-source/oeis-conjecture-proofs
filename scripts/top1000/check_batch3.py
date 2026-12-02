"""Checks for top1000 batch 3: A176848, A254048, A272266, A272267, A272398, A281000."""
from fractions import Fraction as Fr
from math import comb, isqrt
import sympy as sp
from ps import ratfun, poly_from_factors
x = sp.symbols('x')
def ok(n, c): print(('PASS ' if c else 'FAIL ') + n)
def ser(e, N):
    num, den = sp.fraction(sp.together(e))
    pn = sp.Poly(sp.expand(num), x).all_coeffs()[::-1]; pd = sp.Poly(sp.expand(den), x).all_coeffs()[::-1]
    return ratfun([int(c) for c in pn], [int(c) for c in pd], N)
# A176848: compositions with floor(j/3) kinds of part j
N = 40
c = [0]*N; c[0] = 1
for n in range(1, N): c[n] = sum((j//3)*c[n-j] for j in range(1, n+1))
ok('A176848 g.f.', ser((x-1)**2*(x**2+x+1)/(x**4-2*x**3-x+1), N) == c)
# A254048: A126760(A007494(n)) == A126760(A139391(n))
def f(n):                      # A126760
    if n == 0: return 0
    while n % 2 == 0: n //= 2
    while n % 3 == 0: n //= 3
    return (n + 1)//3 if n % 6 == 5 else (n + 2)//3   # 6m+1 -> 2m+1, 6m+5 -> 2m+2
def oddpart(n):
    while n % 2 == 0: n //= 2
    return n
def a139391(n): return oddpart(n) if n % 2 == 0 else oddpart(3*n + 1)
def a007494(n): return n + (n + 1)//2
ok('A126760 formula sanity', [f(n) for n in range(1, 13)] == [1, 1, 1, 1, 2, 1, 3, 1, 1, 2, 4, 1])
ok('A254048 identity n=1..10^6', all(f(a007494(n)) == f(a139391(n)) for n in range(1, 10**6)))
# unions of figurate numbers: brute force vs claimed g.f.
def union(A, B, N):
    s = sorted(set(A) | set(B)); return s[:N]
N = 120
sq = [k*k for k in range(0, 400)][1:]; dec = [m*(4*m-3) for m in range(1, 400)]
u = union(sq, dec, N)
ok('A272266 g.f. (120 terms)', ser(x*(1+3*x+5*x**2-x**3-x**5+x**6)/((1-x)**3*(1+x+x**2)**2), N+1)[1:] == u)
csq = [2*k*k + 2*k + 1 for k in range(0, 400)]; c9 = [(9*b*b - 9*b + 2)//2 for b in range(1, 400)]
u = union(csq, c9, N)
ok('A272267 g.f. (120 terms)', ser(x*(1+4*x+5*x**2+3*x**3+12*x**4+x**5+5*x**6+4*x**7+x**10)/((1-x)**3*(1+x+x**2+x**3+x**4)**2), N+1)[1:] == u)
hexa = [k*(2*k-1) for k in range(1, 400)]
u = union(hexa, c9, N)
I = sp.I
def cf(n):
    re_i = {0: 2, 1: 0, 2: -2, 3: 0}[n % 4]   # (-i)^n + i^n = 2 Re(i^n)
    return (-1 + (-1)**n - 6*re_i*n + 18*n*n)//16
ok('A272398 closed form (120 terms)', [cf(n) for n in range(1, N+1)] == u)
ok('A272398 = T_m, m mod 6 in {1,3,4,5}', u == [m*(m+1)//2 for m in range(1, 400) if m % 6 in (1, 3, 4, 5)][:N])
# A281000
C = lambda m: comb(2*m, m)//(m+1)
T = lambda n, k: comb(2*n+1, 2*k+1)*C(n-k) if 0 <= k <= n else 0
M = 16
Nar = sp.Matrix(M+2, M+2, lambda n, k: (comb(n+1, k+1)*comb(n+1, k)//(n+1)) if k <= n else 0)
a = [None] + list(Nar.inv()[:, 0])
ok('A103365 data = first column of inverse Narayana', a[1:12] == [1, -1, 2, -7, 39, -321, 3681, -56197, 1102571, -27036487, 810263398])
schr = [1, 1, 3, 11, 45, 197, 903, 4279, 20793, 103049, 518859, 2646723, 13648869, 71039373, 372693519, 1968801519, 10463578353]
ok('A281000 conj 1 (antidiagonals = A001003(n+1))', [sum(T(n-k, k) for k in range(n+1)) for n in range(M)] == schr[1:M+1])
Tm = sp.Matrix(M, M, lambda n, k: T(n, k)); Ti = Tm.inv()
ok('A281000 conj 3 (inverse = T(n,k) A103365(n+1-k))', all(Ti[n, k] == T(n, k)*a[n+1-k] for n in range(M) for k in range(n+1)))
ok('A281000 conj 2 corrected: sum_k (-1)^k T(n,k)(2k+1)C(k)|A103365(k+1)| = [n=0]', [sum((-1)**k*T(n, k)*(2*k+1)*C(k)*abs(a[k+1]) for k in range(n+1)) for n in range(M)] == [1] + [0]*(M-1))
u = union(hexa, c9, N)
ok('A272398 g.f. (120 terms)', ser(x*(1+4*x+5*x**3+6*x**4+x**5+x**6)/((1-x)**3*(1+x)*(1+x**2)**2), N+1)[1:] == u)
ok('A272398 recurrence n=9..120', all(u[n-1] == 2*u[n-2]-2*u[n-3]+2*u[n-4]-2*u[n-6]+2*u[n-7]-2*u[n-8]+u[n-9] for n in range(9, N+1)))
