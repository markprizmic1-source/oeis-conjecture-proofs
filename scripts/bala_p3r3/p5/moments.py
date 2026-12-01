# exact moment reductions over Q(N)
import sympy as sp
N=sp.symbols('N'); B,Bm,M1p=sp.symbols('B Bm M1p')
def momentsB(K):
    # A005258: M_b = sum_j F(N,j) j^b in terms of B=𝔅(N), Bm=𝔅(N-1)
    M={0:B,1:N*(3*B+Bm)/5}
    for m in range(0,K-1):
        s=(sp.binomial(m,2)+N**2+2*N)*M[m+1]+(-sp.binomial(m,3)-N**2*(N+1))*M[m]
        for k in range(4,m+1): s+=(-1)**k*sp.binomial(m,k)*M[m+3-k]
        M[m+2]=sp.cancel(sp.expand(-s/(N-1-m)))
    return M
def momentsBp(K):
    # A005259: basis B=𝔅'(N), Bm=𝔅'(N-1), M1p=M'_1(N)
    W=N**2+N
    M={0:B,1:M1p,2:2*N*(N+1)*M1p-N**2*(17*N+12)/12*B+N**3/12*Bm}
    for m in range(0,K-2):
        s=(sp.binomial(m,2)-1+2*W)*M[m+2]+(2*W-sp.binomial(m,3))*M[m+1]-W**2*M[m]
        for k in range(4,m+1): s+=(-1)**k*sp.binomial(m,k)*M[m+4-k]
        M[m+3]=sp.expand(s/(m+2))
    return M
