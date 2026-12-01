# p-adic expansion of F(m)=log(-Gamma_p(1+pm)) = sum_j d_j m^j  (d_j = c_j p^j)
from fractions import Fraction as Fr
from math import comb
from sympy import bernoulli
def H(p,n): return sum(Fr(1,k**n) for k in range(1,p))
def dcoeffs(p,J,prec):
    # d_j = sum_{n>=j-1} (-1)^{n+1} p^n H(n) C(n+1,j) B_{n+1-j} / (n(n+1)), truncated once p^n term negligible
    Bn=[Fr(int(bernoulli(t).p),int(bernoulli(t).q)) for t in range(0,prec+J+5)]
    Bn[1]=Fr(-1,2)
    d={}
    for j in range(2,J+1):
        s=Fr(0)
        for n in range(max(j-1,1),prec+j+3):
            t=n+1-j
            if t>1 and t%2==1: continue
            s+=(-1)**(n+1)*Fr(p**n)*H(p,n)*comb(n+1,j)*Bn[t]/(n*(n+1))
        d[j]=s
    return d
def v(x,p):
    x=Fr(x)
    if x==0: return 999
    c=0;a,b=x.numerator,x.denominator
    while a%p==0: a//=p;c+=1
    while b%p==0: b//=p;c-=1
    return c
if __name__=='__main__':
    for p in [5,7,11]:
        d=dcoeffs(p,9,30)
        print(p,{j:v(d[j],p) for j in d})
        # test: log(C(ap,bp)/C(a,b)) vs sum d_j phi_j  via exp comparison mod p^20
        M=p**20
        for a,b in [(2,1),(4,1),(4,2),(5,2)]:
            S=sum(d[j]*(a**j-b**j-(a-b)**j) for j in d)
            # exp(S) mod p^20 via series
            e=Fr(1);term=Fr(1)
            for k in range(1,12): term=term*S/k; e+=term
            lhs=Fr(comb(a*p,b*p),comb(a,b))
            print('  ',a,b,'v(lhs-exp)=',v(lhs-e,p))
