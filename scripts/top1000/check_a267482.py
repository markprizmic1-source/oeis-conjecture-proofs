# Checks for the A267482 note: [2n+m+1-(m mod 2), m]_q = sum_k a(m;n,k) (1+q^2)^k q^(g-k)
import sympy as sp
q, x, t = sp.symbols('q x t')
def gauss(N, m):
    num = sp.prod([1 - q**(N-i) for i in range(m)]); den = sp.prod([1 - q**(i+1) for i in range(m)])
    return sp.expand(sp.cancel(num/den))
ok = True
for m in range(0, 6):
    for n in range(0, 5):
        Nn = n + (m - m % 2)//2
        G = sp.expand((1+t)*sp.prod([1 + t**2 + 2*t*sp.chebyshevt(k, x/2) for k in range(1, Nn+1)]))
        Gm = sp.expand(sp.Poly(G, t).coeff_monomial(t**m))
        g = m*n if m % 2 else (2*n+1)*m//2
        coeffs = [sp.Poly(Gm, x).coeff_monomial(x**k) for k in range(g+1)] if Gm != 0 else []
        assert sp.degree(Gm, x) <= g
        rhs = sp.expand(sum(c*(1+q**2)**k*q**(g-k) for k, c in enumerate(coeffs)))
        lhs = gauss(2*n + m + 1 - m % 2, m)
        ok &= sp.expand(lhs - rhs) == 0
print('identity holds for 0<=m<=5, 0<=n<=4:', ok)
# m = 2 recovers the entry's rows
data = [1,1,1,1,2,-1,-1,1,3,-1,-2,1,1,4,-1,-3,1,2]
