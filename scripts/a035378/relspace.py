# Theorem C check: relation space {alpha : sum_j alpha_j (-1)^j C(y,j) = 0 mod p for all y in Y_p}
# has dim (p+1)/2, and every relation holds for A035378 data.
import numpy as np, sympy as sp
from math import comb
A7=np.load('a_1500_1001.npy'); A5=np.load('a_2500_15625.npy')
for p in [5,7,11,13]:
    A=A5 if p==5 else A7; N=len(A)
    inv24=pow(24,-1,p)
    Y=sorted({((n*n-1)*inv24)%p for n in range(1,p)})
    V=sp.Matrix([[((-1)**j*comb(y,j))%p for j in range(p)] for y in Y])
    ns=V.nullspace(iszerofunc=lambda e: e%p==0)  # over Q; redo mod p via GF
    from sympy.polys.matrices import DomainMatrix
    from sympy import GF
    D=DomainMatrix.from_Matrix(V).convert_to(GF(p))
    basis=D.nullspace().to_Matrix()
    rows=[[int(c)%p for c in basis.row(i)] for i in range(basis.rows)]
    ok=all(sum(al[j]*int(A[p*m+j]) for j in range(p))%p==0 for al in rows for m in range((N-p)//p))
    # also check no extra relations: rank of data matrix
    data=sp.Matrix([[int(A[p*m+j])%p for j in range(p)] for m in range(min(60,(N-p)//p))])
    rk=DomainMatrix.from_Matrix(data).convert_to(GF(p)).rank()
    print(p,'Y=',Y,'dim relations',len(rows),'(p+1)/2=',(p+1)//2,'all hold:',ok,'data rank',rk,'=> exactly these relations' if rk==p-len(rows) else '')
