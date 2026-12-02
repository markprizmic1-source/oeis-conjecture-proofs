# A163940: triangle from g(x,m)=sum_k (-1)^(k+1) k^m k! x^k = A_m(1/x) + B_m(1/x) E(x),
# E(x)=sum_k (-1)^(k+1)(k-1)! x^k ; M(x,m)=(-1)^m x^m A_m(1/x).
import sympy as sp
from math import factorial, comb
from sympy.functions.combinatorial.numbers import stirling
u, y, x = sp.symbols('u y x')
N = 14
# recursion A_{m+1} = -u A_m' + B_m, B_{m+1} = -u(B_m' + B_m), A_{-1}=0, B_{-1}=1
A, B = sp.Integer(0), sp.Integer(1)
rows = []
for m in range(0, N):
    A, B = sp.expand(-u*sp.diff(A, u) + B), sp.expand(-u*(sp.diff(B, u) + B))
    M = sp.expand((-1)**m * u**m * A).subs(u, 1/x)  # careful: A_m(1/x)*x^m
    M = sp.expand((-1)**m * x**m * A.subs(u, 1/x))
    rows.append([sp.Poly(M, x).coeff_monomial(x**k) if M != 0 else 0 for k in range(m+1)])
# (0) the defining identity: theta^{m+1}E = A_m(1/x)+B_m(1/x)E as formal Laurent series (check to order 12)
ok = True
E = sum((-1)**(k+1)*factorial(k-1)*x**k for k in range(1, 30))
A, B = sp.Integer(0), sp.Integer(1)
for m in range(0, 6):
    A, B = sp.expand(-u*sp.diff(A, u) + B), sp.expand(-u*(sp.diff(B, u) + B))
    lhs = sum((-1)**(k+1)*k**m*factorial(k)*x**k for k in range(1, 14))
    rhs = sp.expand(A.subs(u, 1/x) + B.subs(u, 1/x)*E)
    ok &= all(sp.expand(rhs).coeff(x, k) == lhs.coeff(x, k) for k in range(-8, 14))
data = [1,1,0,1,2,0,1,5,3,0,1,9,17,4,0,1,14,52,49,5,0,1,20,121,246,129,6,0,1,27,240,834,1039,321,7,0]
flat = [c for r in rows for c in r]
ok &= flat[:len(data)] == data
# (1) T(n,k) = sum_j (-1)^j j! S2(n+1, n+1+j-k)
T = lambda n, k: sum((-1)**j*factorial(j)*stirling(n+1, n+1+j-k) for j in range(k+1))
ok &= all(rows[n][k] == T(n, k) for n in range(N) for k in range(n+1))
# (2) Bala's explicit formula
bala = lambda n, k: stirling(n, n-k) + (n-k)*sum((-1)**j*stirling(n, n+1+j-k)*factorial(j) for j in range(k))
ok &= all(rows[n][k] == bala(n, k) for n in range(N) for k in range(n+1))
# (3) column g.f.s (Meijer): T(n,k) = [y^k] 1/((1-(n-k)y) prod_{i=1}^{n-k}(1-iy))
for n in range(N):
    for k in range(n+1):
        m = n-k
        den = sp.Poly(sp.expand((1-m*y)*sp.prod([1-i*y for i in range(1, m+1)])), y).all_coeffs()[::-1]
        c = []
        for t in range(k+1):
            c.append(((1 if t == 0 else 0) - sum(den[i]*c[t-i] for i in range(1, min(t, len(den)-1)+1))))
        ok &= c[k] == rows[n][k]
# (4) row recurrence R(n,x) = n x^(n-1) + sum_{k=1}^{n-1} C(n,k+1) x^(n-k-1) R(k,x)
R = [sum(rows[n][k]*x**k for k in range(n+1)) for n in range(N)]
ok &= all(sp.expand(R[n] - (n*x**(n-1) + sum(comb(n, k+1)*x**(n-k-1)*R[k] for k in range(1, n)))) == 0 for n in range(1, N))
print('A163940 checks:', ok)
