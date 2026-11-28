import sympy as sp
x,w,y=sp.symbols('x w y')
Delta=(1-(1+y)*w)**2-4*y*w**2
L=sp.log(2/(1-(1+y)*w+sp.sqrt(Delta)))
# claim: d/dw L = (1/sqrt(Delta) - 1)/w
print('log-derivative identity:', sp.simplify(sp.diff(L,w) - (1/sp.sqrt(Delta)-1)/w))
# check Legendre-type g.f.: sum_n (sum_k C(n,k)^2 y^k) w^n = 1/sqrt(Delta) via series
ser=sp.series(1/sp.sqrt(Delta),w,0,6).removeO()
print('coeff check:',[sp.expand(ser.coeff(w,n)-sum(sp.binomial(n,k)**2*y**k for k in range(n+1))) for n in range(6)])
# final identity
S=sp.sqrt(1-4*x**2-2*x**3+x**6)
lhs=1+x**3*2/(1-(2+x)*x**2+S)
rhs=(1+2*x-x**3-S)/(2*x*(1+x))
print('final:',sp.simplify(sp.radsimp(lhs-rhs)))
print(sp.series(rhs,x,0,14))
