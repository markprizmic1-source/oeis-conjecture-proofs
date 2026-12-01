import sympy as sp
N,j=sp.symbols('N j')
ratio=(N-j)**2*(N+j+1)**2/(j+1)**4
back=(N-j)**2/(N+j)**2
target=j**2-2*N*(N+1)*j+N**2*(17*N+12)/12-N**3/12*back   # should telescope
for den in [(N+j),(N+j)**2]:
  for deg in range(0,4):
    mons=[N**a*j**b for a in range(deg+1) for b in range(deg+1) if a+b<=deg]
    c=sp.symbols(f'c0:{len(mons)}')
    R=j**4*sum(ci*m for ci,m in zip(c,mons))/den
    expr=sp.together(R.subs(j,j+1)*ratio-R-target)
    eqs=sp.Poly(sp.expand(sp.numer(expr)),j).coeffs()
    sol=sp.solve(eqs,c,dict=True)
    if sol:
        Rs=sp.factor(R.subs(sol[0]).subs({ci:0 for ci in c}))
        print('certificate R =',Rs)
        chk=sp.simplify(Rs.subs(j,j+1)*ratio-Rs-target); print('check:',chk); raise SystemExit
print('none')
