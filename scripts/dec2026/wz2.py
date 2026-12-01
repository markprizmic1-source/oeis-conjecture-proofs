import sympy as sp
x,y,j=sp.symbols('x y j',integer=True,nonnegative=True)
def t(a,b,jj): return sp.factorial(a+jj)/(sp.factorial(a-jj))/sp.factorial(jj)**4*sp.factorial(b+jj)/sp.factorial(b-jj)
base=t(x,y-1,j)
rho=sp.factor(sp.combsimp(base.subs(j,j+1)/base))
r=-2*(x+y)*(-j**2*x**2-j**2*y**2+x**2*y**2)/((-j+y)*(j+x))
print('rho=',rho)
# ansatz Q(j) = P(j)/D(j); try D(j)=1 and D(j)=(y-j)(x+j)... solve Q(j+1)*rho - Q(j) = r with P polynomial deg<=4
c=sp.symbols('c0:8')
for D in [1,(j+x),(y-j),(j+x)*(y-j),j,(x-j+1)*(y-j)]:
  for deg in range(0,6):
    P=sum(c[i]*j**i for i in range(deg+1)); Q=P/D
    eq=sp.together(Q.subs(j,j+1)*rho-Q-r)
    num=sp.Poly(sp.numer(eq),j)
    sol=sp.solve(num.coeffs(),c[:deg+1],dict=True)
    if sol:
        print('FOUND D=',D,'Q=',sp.factor(Q.subs(sol[0]))); raise SystemExit
print('none')
