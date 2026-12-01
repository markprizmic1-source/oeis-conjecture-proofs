import sympy as sp
N,j=sp.symbols('N j')
cs=sp.symbols('c0:8')
# ansatz R = j^3*(c0 + c1 j + c2 N)/((N+j)*(something)) ; generic: R = j^3*(c0+c1*N+c2*j)/(N+j)  (j^3 kills boundary at j=0)
for den in [1, N+j]:
  for deg in [0,1,2]:
    mons=[N**a*j**b for a in range(deg+1) for b in range(deg+1) if a+b<=deg]
    c=sp.symbols(f'c0:{len(mons)}')
    R=j**3*sum(ci*m for ci,m in zip(c,mons))/den
    ratio=(N-j)**2*(N+j+1)/(j+1)**3
    expr=sp.together(R.subs(j,j+1)*ratio - R - (5*j-3*N-(N-j)**2/(N+j)))
    num=sp.expand(sp.numer(expr))
    eqs=sp.Poly(num,j).coeffs()
    sol=sp.solve(eqs,c,dict=True)
    if sol: print('den',den,'deg',deg,'R=',sp.factor(R.subs(sol[0]))); break
