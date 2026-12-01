import sympy as sp
p,h,h2,u=sp.symbols('p h h2 u')
Hj=h+u; H2j=h2+u**2
inv2=1-2*p*u+3*p**2*u**2
F1=1-2*p*Hj+2*p**2*Hj**2
Pi=1+2*p*h-4*p**2*h2+2*p**2*h**2
Z=11-6*p*u-6*p**2*(4*h2+u**2)
T=sp.expand(-u**2*inv2*F1*Pi*Z)
T=sum(T.coeff(p,i)*p**i for i in range(3))
print(sp.collect(T,p))
