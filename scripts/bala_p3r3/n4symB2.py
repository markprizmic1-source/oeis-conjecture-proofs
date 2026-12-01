import sympy as sp
N,j,B,Bm,M1,D1=sp.symbols('N j B Bm M1 D1')
d3,c00,c10,c01,c20,c11,c02=sp.symbols('d3 c00 c10 c01 c20 c11 c02')
D=8
W=N**2+N
M={0:B,1:M1,2:2*N*(N+1)*M1-N**2*(17*N+12)/12*B+N**3/12*Bm}
for m in range(0,D-2):
    s=(sp.binomial(m,2)-1+2*W)*M[m+2]+(-sp.binomial(m,3)+2*W)*M[m+1]-W**2*M[m]
    for k in range(4,m+1): s+=(-1)**k*sp.binomial(m,k)*M[m+4-k]
    M[m+3]=sp.expand(s/(m+2))
for b in range(3,8):
    e=sp.Poly(sp.expand(M[b]),B,Bm,M1)
    ords={str(mon):min(sp.Poly(c,N).monoms()[-1][0] for c in [cf]) for mon,cf in zip(e.monoms(),e.coeffs())}
    print('M_%d N-orders'%b,ords)
K=12*d3*N**2*j+(N-j)**2*(c00+c10*N+c01*j+c20*N**2+c11*N*j+c02*j**2)
P=sp.Poly(sp.expand(K),N,j)
tot=sum(c*N**a*M[b] for (a,b),c in zip(P.monoms(),P.coeffs()))
tot=sp.expand(tot.subs(M1,N*(5*B-Bm)/6+D1/6))
for k in range(0,6):
    ck=tot.coeff(N,k)
    tb=sp.Rational(17,2)*d3 if k==3 else 0; tbm=-sp.Rational(1,2)*d3 if k==3 else 0
    print('N^%d:'%k,'B:',sp.factor(ck.coeff(B)-tb),' | Bm:',sp.factor(ck.coeff(Bm)-tbm),' | D1:',sp.factor(ck.coeff(D1)))
