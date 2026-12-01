# Exact algebra for the proof of Bala's A058265 identity.
import sympy as sp
from mpmath import mp, mpf, exp, pi, sqrt
x,X,Y,y=sp.symbols('x X Y y')
# (1) X = f2(tau0)^24 with j(tau0) = -2^15, tau0=(-1+sqrt(-11))/2 :  (X+16)^3 + 2^15 X = 0
PX=sp.expand((X+16)**3+2**15*X)
# (2) Y = f(sqrt(-11))^24 = -2^12/X
PY=sp.factor(sp.numer(sp.together(PX.subs(X,-2**12/Y))))
print('poly for Y=f^24:',PY)
PYc=sp.expand((Y-256)**3-2**15*Y**2)
print('equals (Y-256)^3-2^15 Y^2 up to const:', sp.simplify(PY/PYc))
# (3) W(x)=x^3-2x^2+2x-2 ; resultant in x of W and Y-x^24
W=x**3-2*x**2+2*x-2
R=sp.resultant(W,Y-x**24,x)
q,r=sp.div(sp.Poly(R,Y),sp.Poly(PYc,Y))
print('Res(W, Y-x^24) divisible by PYc:', r.is_zero, ' quotient:', q.as_expr())
# (4) tribonacci: resultant of W and y-x^3/2
R2=sp.factor(sp.resultant(W,2*y-x**3,x))
print('Res(W,2y-x^3):',R2)
# real roots
print('real roots of PYc:',[sp.N(r_,30) for r_ in sp.Poly(PYc,Y).real_roots()])
print('real roots of W:',[sp.N(r_,30) for r_ in sp.Poly(W,x).real_roots()])
mp.dps=60
Q=exp(-pi*sqrt(11)); f=Q**(-mpf(1)/24)
n=1
while Q**(2*n-1)>mpf(10)**-70: f*=1+Q**(2*n-1); n+=1
print('f(sqrt-11)^24 numeric:', f**24)
