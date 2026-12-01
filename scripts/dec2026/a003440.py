from sympy import *
x,s=symbols('x s')
D=(1+x+x**2)*(1-3*x+x**2)
q=s-x*(s+1)*(s+x)
# integrand H(s,x/s)/s
num=(1+s+s**2)*(s**2+x*s+x**2)
I=num/(s**2*q)
s0=((1-x-x**2)-sqrt(D))/(2*x)
r0=residue(I,s,0)
r1=(num/(s**2*diff(q,s))).subs(s,s0)
diag=simplify(r0+r1)
G=1+(diag-1)/2
claim=((1-x)**2*sqrt((1+x+x**2)/(1-3*x+x**2))+x**2-1)/(2*x**2)
print('r0=',simplify(r0))
print(series(G,x,0,12))
claim2=((1-x)**2*(1+x+x**2)/sqrt(D)+x**2-1)/(2*x**2)
d=simplify(radsimp((G-claim2)))
print('diff:',d)
