from fractions import Fraction as Fr
from math import comb, factorial
def H(n,p=1): return sum(Fr(1,j**p) for j in range(1,n+1))
def rational_part(M):
    c=[Fr((-1)**j*comb(M,j),factorial(M)) for j in range(M+1)]
    R=Fr(0)
    for i in range(M+1):
        R-= c[i]*H(i,3)
        for j in range(M+1):
            if i!=j:
                R-= c[j]*H(i,2)/(j-i)
                R+= c[j]*(H(i)-H(j))/(j-i)**2
    return R
for k in range(0,8):
    M=2*k+1
    lhs=M*factorial(M)*rational_part(M); c=4*sum(Fr(1,(2*i+1)**2) for i in range(k+1))
    print(k, lhs==c, lhs)
# also even M
for M in [2,4,6]: print('even M',M, M*factorial(M)*rational_part(M))
