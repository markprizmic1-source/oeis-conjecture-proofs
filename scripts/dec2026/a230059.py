import sympy as sp
x=sp.symbols('x')
A=x**3/(1-x**2); B=x**12/((1-x**4)*(1-x**6))
# -log(1 - (A y - B y^2 + B y^4)): y^3 coefficient = A^3/3 - A*B ; subtract (1/3) * (depth-1 series at x^3)
D3=sp.cancel(A**3/3 - A*B - sp.Rational(1,3)*A.subs(x,x**3))
print(sp.factor(D3))
ser=sp.series(D3,x,0,80).removeO()
coeffs=[ser.coeff(x,2*n+1) for n in range(1,39)]
print(coeffs)
form=[0 if n<5 else sp.floor(sp.Rational((n-1)**2-1,12)) for n in range(1,39)]
print(form)
print('even-weight coeffs zero:', all(ser.coeff(x,2*n)==0 for n in range(1,39)))
# conjectured g.f. in variable t for a(n): t^5(1+t-t^2)/((1-t)(1-t^2)(1-t^3))
t=sp.symbols('t')
G=sp.cancel(D3.subs(x,sp.sqrt(t))/sp.sqrt(t))
print('gf in t:',sp.factor(G))
