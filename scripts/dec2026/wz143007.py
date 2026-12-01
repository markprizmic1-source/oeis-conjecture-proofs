import sympy as sp
x,y,j=sp.symbols('x y j',integer=True)
def t(a,b,jj): return sp.binomial(a+jj,2*jj)*sp.binomial(2*jj,jj)**2*sp.binomial(b+jj,2*jj)
K=(x+y)*(x**2+x*y+y**2)
F=x**3*t(x-1,y-1,j)+y**3*t(x,y,j)-K*t(x,y-1,j)
base=t(x,y-1,j)
r=sp.simplify(sp.combsimp(F/base))
print('summand/base =',sp.factor(r))
# Gosper: find G(j)=R(j)*F(j) with G(j+1)-G(j)=F(j)
from sympy.concrete.gosper import gosper_term
R=gosper_term(F,j)
print('gosper R =',sp.factor(R) if R is not None else None)
