# Derive all negative discriminants with h(D)=3 from the complete lists of
# imaginary quadratic fields with class number 1 (Heegner-Baker-Stark) and 3 (Oesterle 1985 / Watkins).
from sympy import primefactors
from fractions import Fraction
h1=[-3,-4,-7,-8,-11,-19,-43,-67,-163]
h3=[-23,-31,-59,-83,-107,-139,-211,-283,-307,-331,-379,-499,-547,-643,-883,-907]
def kron(d,p):
    if p==2:
        if d%2==0: return 0
        return 1 if d%8 in (1,7) else -1
    r=pow(d%p,(p-1)//2,p)
    return 0 if r==0 else (1 if r==1 else -1)
def hD(dK,hK,f):
    u = 3 if dK==-3 else (2 if dK==-4 else 1)
    if f==1: u=1
    x=Fraction(hK*f,u)
    for p in primefactors(f): x*=1-Fraction(kron(dK,p),p)
    return x
res=[]
for dK,hK in [(d,1) for d in h1]+[(d,3) for d in h3]:
    for f in range(1,31):   # h(D)=3 forces phi(f)<=9 (times unit index<=3 => f*prod(1-chi/p)<=9), so f<=30
        if hD(dK,hK,f)==3: res.append((-dK*f*f,dK,f))
res.sort()
print(len(res),[r[0] for r in res])
print([r for r in res if r[2]>1])
