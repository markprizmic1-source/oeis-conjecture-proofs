exec(open('ranges.py').read().split('for p in')[0])
from sympy import bernoulli
def m2(x,p):
    x=Fr(x); return x.numerator*pow(x.denominator,-1,p*p)%(p*p)
c=lambda k: Fr(comb(2*k,k),k*k)
for p in [7,11,13,17,19,23,29,31]:
    h=(p-1)//2; B=Fr(bernoulli(p-3))
    Hh=lambda n: sum(Fr(1,s) for s in range(1,n+1))
    alpha=sum((-1)**i*c(i) for i in range(1,h+1))
    beta=sum((-1)**i*c(i)*(2*(Hh(2*i)-Hh(i))-Fr(2,i)) for i in range(1,h+1))
    gamma=sum(Fr((-1)**i*(comb(2*i,i)//p),i*i) for i in range(h+1,p))
    psi0=sum((-1)**i*c(i) for i in range(1,p)); psi1=sum((-1)**i*c(p+i) for i in range(1,p))
    W=sum(term(p-1,k) for k in range(1,p)); H2=sum(Fr(1,s*s) for s in range(1,p))
    print(p, m2(psi1-(2*alpha+2*p*beta+6*p*gamma),p)==0, m2(W-H2,p)==0, m2(psi0+Fr(4,15)*p*B,p)==0, m2(psi1+Fr(8,15)*p*B,p)==0, m2(p*beta+2*p*gamma,p)==0)
