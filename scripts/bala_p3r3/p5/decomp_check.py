import pickle
from direct import fB,fBp,p
from check_moments import F,Fp,supp
from fractions import Fraction as Fr
D=pickle.load(open('kappa_80_50.pkl','rb')); MOD=p**80
def v(x):
    x%=MOD
    if x==0: return 80
    c=0
    while x%p==0: x//=p;c+=1
    return c
for N in (5,-5,25,-25):
    for w,f,frak in (('B',F,fB),('Bp',Fp,fBp)):
        Mb=lambda b: sum(f(N,j)*j**b for j in supp(N))
        cache={}
        tot=0
        for (a,b),c in D[w].items():
            if b not in cache:
                m=Mb(b); cache[b]=m.numerator*pow(m.denominator,-1,MOD)%MOD
            tot+=c*pow(N,a,MOD)*cache[b]
        print(w,N,'v(expansion - (frak(5N)-frak(N))) =',v(tot-(frak(5*N)-frak(N))))
