import sympy as sp
t,g,n,n1=sp.symbols('t g n n1')
Q=1-2*g*t-(n-1)*t**2; Q2=1-2*g*t**2-(n-1)*t**4
# BCL Lemma 3.2 decomposition, as printed (with n1 as a free symbol)
F_def=(2-(1-g*t)*(1-(n1-1)*t**2)/Q2)*(1-g*t)/Q
F_dec=(1-g*t)*(1+3*g*t+2*t**2)/Q2 + (1-g*t)/Q*((6*g**2-4*g+n+n1-4)*t**2+g*(3*n-n1+2)*t**3)/Q2
print("printed decomposition is an identity in n1:", sp.simplify(F_def-F_dec)==0)
# corrected version: n1 -> 2-n1 turns (1-(n1-1)t^2) into (1+(n1-1)t^2)
m=sp.symbols('m')
Fc=(2-(1-g*t)*(1+(n1-1)*t**2)/Q2)*(1-g*t)/Q
Fc_dec=F_dec.subs(n1,2-n1)
print("corrected decomposition holds:", sp.simplify(Fc-Fc_dec)==0)
print("corrected coefficients:", sp.expand((6*g**2-4*g+n+n1-4).subs(n1,2-n1)), "|", sp.expand((g*(3*n-n1+2)).subs(n1,2-n1)))
