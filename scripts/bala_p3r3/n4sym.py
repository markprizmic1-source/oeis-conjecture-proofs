import sympy as sp
N,j,B,Bp=sp.symbols('N j B Bp')
d3,c00,c10,c01,c20,c11,c02=sp.symbols('d3 c00 c10 c01 c20 c11 c02')
D=7
M={0:B,1:N*(3*B+Bp)/5}
for m in range(0,D-1):
    s=(sp.binomial(m,2)+N**2+2*N)*M[m+1]+(-sp.binomial(m,3)-N**2*(N+1))*M[m]
    for k in range(4,m+1): s+=(-1)**k*sp.binomial(m,k)*M[m+3-k]
    M[m+2]=sp.factor(-s/(N-1-m))
K=d3*(9*N**2*j-3*N*j**2)+(N-j)**2*(c00+c10*N+c01*j+c20*N**2+c11*N*j+c02*j**2)
P=sp.Poly(sp.expand(K),N,j)
tot=sum(c*N**a*M[b] for (a,b),c in zip(P.monoms(),P.coeffs()))
tot=sp.expand(sp.series(tot,N,0,6).removeO())
for k in range(0,6):
    ck=tot.coeff(N,k)
    print('N^%d:'%k,'B:',sp.factor(ck.coeff(B)),' | Bp:',sp.factor(ck.coeff(Bp)))
