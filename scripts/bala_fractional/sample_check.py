# independent sanity: exact integrality for 40 random n in [400,2000] per conjecture via prime factorisation sieve
import random
from fractions import Fraction as F
from collections import defaultdict
from family import FAM
from math import lcm
random.seed(1)
LIM=4*16*2000+10
spf=list(range(LIM));
for i in range(2,int(LIM**.5)+1):
    if spf[i]==i:
        for j in range(i*i,LIM,i):
            if spf[j]==j: spf[j]=i
def addfac(x,d,s):
    while x>1:
        p=spf[x]; d[p]+=s; x//=p
fl=lambda x:x.numerator//x.denominator
for name,(top,bot) in FAM.items():
    D=1
    for c in top+bot: D=lcm(D,c.denominator)
    ok=True
    for n in random.sample(range(400,2001),40):
        v=defaultdict(int)
        for L,sg in ((top,1),(bot,-1)):
            for c in L:
                x=c*n;K=fl(x);f=x-K
                if f==0:
                    for j in range(2,K+1): addfac(j,v,sg)
                else:
                    b=f.denominator;a=f.numerator
                    for j in range(1,K+1): addfac(b*j+a,v,sg)
                    addfac(b,v,-sg*K)
        if min(v.values(),default=0)<0: ok=False;print('FAIL',name,n)
    print(name,'ok' if ok else 'FAIL')
