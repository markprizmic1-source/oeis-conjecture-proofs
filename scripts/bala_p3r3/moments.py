# Find M_v(N) = sum_j j^v F(N,j) = a_v(N) B(N) + b_v(N) B(N-1) with a,b rational in N (ansatz: polys / N^e)
from math import comb
import sympy as sp
F=lambda n,k: comb(n,k)**2*comb(n+k,k)
B=lambda n: sum(F(n,k) for k in range(n+1)) if n>=0 else 0
N=sp.symbols('N')
def fit(v,deg,e):
    # M_v(N)*N^e = P(N) B(N) + R(N) B(N-1),  deg P,R <= deg
    unk=sp.symbols(f'p0:{deg+1}')+sp.symbols(f'r0:{deg+1}')
    eqs=[]
    for n in range(1,2*deg+8):
        M=sum(F(n,j)*j**v for j in range(n+1))
        P=sum(unk[i]*n**i for i in range(deg+1)); R=sum(unk[deg+1+i]*n**i for i in range(deg+1))
        eqs.append(sp.Eq(M*n**e, P*B(n)+R*B(n-1)))
    sol=sp.solve(eqs,unk,dict=True)
    if not sol: return None
    s=sol[0]
    if any(u not in s for u in unk): return 'underdetermined'
    P=sum(s[unk[i]]*N**i for i in range(deg+1)); R=sum(s[unk[deg+1+i]]*N**i for i in range(deg+1))
    return sp.factor(P/N**e), sp.factor(R/N**e)
for v in range(1,7):
    res=None
    for e in range(0,4):
        for deg in range(v, v+5):
            r=fit(v,deg,e)
            if r and r!='underdetermined': res=(e,deg,r); break
        if res: break
    print('v=',v,res)
