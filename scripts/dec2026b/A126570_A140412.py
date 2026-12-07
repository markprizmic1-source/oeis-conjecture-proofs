import sympy as sp
from math import comb, prod
x=sp.symbols('x')
# A126570: charpoly of n x n matrix: 2 on diagonal, 1 on super/sub-diagonals, extra 1 in upper-right corner
for n in range(3,26):
    M=sp.zeros(n,n)
    for i in range(n):
        M[i,i]=2
        if i+1<n: M[i,i+1]=1; M[i+1,i]=1
    M[0,n-1]=1
    cp=sp.Poly(M.charpoly(x).as_expr(),x).all_coeffs()   # leading first: coefficient of x^(n-k) at index k
    T=[abs(c) for c in cp]
    claim=[comb(2*n+1-k,k)-(1 if k==n else 0)*(-1)**n for k in range(n+1)]
    assert T==claim,(n,T,claim)
    # the stronger signed statement: charpoly = sum_k (-1)^k C(2n+1-k,k) x^(n-k) - 1
    assert [int(c) for c in cp]==[(-1)**k*comb(2*n+1-k,k)-(1 if k==n else 0) for k in range(n+1)]
# A140412: det[lcm(i^2,j^2)] = prod_k J2(k) rad(k)^2 mu(rad(k))
def factor(k): return sp.factorint(k)
def J2(k): return prod(p**(2*e)-p**(2*e-2) for p,e in factor(k).items()) if k>1 else 1
def rad(k): return prod(factor(k).keys()) if k>1 else 1
def mu_rad(k): return (-1)**len(factor(k))
for n in range(1,13):
    L=sp.Matrix(n,n,lambda i,j: sp.ilcm((i+1)**2,(j+1)**2))
    d=L.det()
    assert d==prod(J2(k)*rad(k)**2*mu_rad(k) for k in range(1,n+1)),n
print("A126570 (n=3..25) and A140412 (n<=12) verified")
