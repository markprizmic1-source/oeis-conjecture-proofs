"""A188475: Hankel transform of A137398(n+1) equals (2n^3+3n^2+n+3)/3.
Checks: (1) continued-fraction tail identity symbolically in k; (2) base case;
(3) J-fraction vs 60 coefficients of the g.f. Requires sympy. See notes/a188475_hankel.md."""
from sympy import *
x,k=symbols('x k')
H=lambda n: (2*n**3+3*n**2+n+3)/Integer(3)
Nb=2*(4*k**6 + k**4 + 12*k**3 - 5*k**2 - 12*k + 9)/Integer(9)
print('b numerator', factor(Nb))
b=lambda m: Nb.subs(k,m)/(H(m-1)*H(m))
def T(m):  # tail T_m for m>=1, from fitted data with kk=m-1
    kk=m-1; h=H(kk); h1=H(kk+1)
    ga=4*kk**2; de=4*kk*(kk**3-kk-3)/3; al=4*kk*(kk+1)
    be=2*(2*kk**4+4*kk**3+kk**2-7*kk-3)/3; ep=H(kk-1)*H(kk)
    den=h1*x*(ga*x**2+de*x+ep)
    return (-h*(al*x**2+be*x+h**2)/den, h**3/den)   # (a, b) meaning a + b*C
def mul(u,v):
    a,b_=u; c,d=v
    return (a*c - b_*d/x, a*d+b_*c+b_*d/x)
lam=lambda m: H(m)*H(m-2)/H(m-1)**2
# check (1 - b_k x - lam_{k+1} x^2 T_{k+1}) * T_k == 1 symbolically in k
Tk=T(k); Tk1=T(k+1)
fac=(1-b(k)*x - lam(k+1)*x**2*Tk1[0], -lam(k+1)*x**2*Tk1[1])
prod=mul(fac,Tk)
print('rational part - 1 :', simplify(cancel(prod[0]-1)))
print('C part           :', simplify(cancel(prod[1])))
# check base: G = 1/(1-2x-3x^2 T_1)
G=(-(1+2*x)/(x*(4*x**2+4*x-1)), 1/(x*(4*x**2+4*x-1)))
fac0=(1-2*x-3*x**2*T(1)[0], -3*x**2*T(1)[1])
p0=mul(fac0,G); print('base:', cancel(p0[0]-1), cancel(p0[1]))
# numeric spot check: b formula matches computed b_6
print('b6 =', b(6), ' b7 =', b(7))

# ---- numeric check ----
# independent check: build J-fraction from formulas, expand, compare to A137398 g.f. coefficients to order 60
from fractions import Fraction as Fr
import sympy as sp
H=lambda n: Fr(2*n**3+3*n**2+n+3,3)
b=lambda k: Fr(2*(4*k**6+k**4+12*k**3-5*k**2-12*k+9),9)/(H(k-1)*H(k))
lam=lambda k: H(k)*H(k-2)/H(k-1)**2
N=60
# moments via Motzkin-path weights (Flajolet): s_n = sum over weighted paths
dp=[[Fr(0)]*(N+2) for _ in range(N+1)]
dp[0][0]=Fr(1)
for n in range(N):
    for h in range(N+1):
        v=dp[n][h]
        if not v: continue
        dp[n+1][h+1]+=v
        dp[n+1][h]+=v*b(h)
        if h>0: dp[n+1][h-1]+=v*lam(h)
mom=[dp[n][0] for n in range(N)]
x=sp.symbols('x')
ser=sp.series(2*x**2/(1-2*x-4*x**2+sp.sqrt(1-4*x)),x,0,N+2).removeO()
s=[sp.Rational(ser.coeff(x,n+2)) for n in range(N)]
print(all(Fr(int(s[n].p),int(s[n].q))==mom[n] for n in range(N)))
