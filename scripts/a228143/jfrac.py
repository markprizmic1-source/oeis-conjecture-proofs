from fractions import Fraction as Fr
from math import comb
from hank import A,B
from sympy import factorint
def jfrac(seq,N):
    # Chebyshev / Stieltjes algorithm via Hankel dets ratios
    from hank import bareiss
    D=[1]+[bareiss([[seq(i+j) for j in range(n+1)] for i in range(n+1)]) for n in range(N)]
    # alpha_k = D_k D_{k-2} / D_{k-1}^2 with D indices shifted: D[n+1]=det size n+1
    al=[Fr(D[k+1]*D[k-1],D[k]**2) for k in range(1,N)]
    return D,al
D,al=jfrac(B,14)
for k,a in enumerate(al,1): print(k, a, factorint(a.numerator), factorint(a.denominator))
