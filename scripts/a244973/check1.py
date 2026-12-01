exec(open('ranges.py').read().split('for p in')[0])
from sympy import bernoulli
def modp2(x,p):
    x=Fr(x); return x.numerator*pow(x.denominator,-1,p*p)%(p*p)
for p in [7,11,13,17,19,23]:
    n=2*p-1; B=Fr(bernoulli(p-3))
    I=sum(term(n,k) for k in range(1,p)); II=term(n,p); III=sum(term(n,k) for k in range(p+1,2*p))
    print(p,'II ok',modp2(II-(Fr(-3,p*p)+Fr(40,3)*p*B),p)==0, ' I+III ok',modp2(I+III+Fr(20,3)*p*B,p)==0)
