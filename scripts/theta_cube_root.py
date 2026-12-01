# Verify theta-power congruences and the F^k reduction lemma.
from fractions import Fraction as Fr
import sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 600
def F(c,s):
    f=[0]*N;n=0
    while n*(n+1)//2<N:
        t=n*(n+1)//2; f[t]+=(2*n+1)*c**n*s**t; n+=1
    return f
def mul(a,b):
    r=[0]*N
    for i,x in enumerate(a):
        if x:
            for j in range(N-i): r[i+j]+=x*b[j]
    return r
def power(f,al):
    a=[Fr(0)]*N;a[0]=Fr(1)
    for n in range(1,N):
        a[n]=sum((al*k-(n-k))*f[k]*a[n-k] for k in range(1,n+1))/n
    return a
cases={'A193236':(-3,1,Fr(-1,3)),'A193237':(3,-1,Fr(-1,3)),'A202210':(3,1,Fr(1,3)),'A111984':(8,1,Fr(1,3)),'A202438':(9,-1,Fr(-1,3))}
for name,(c,s,al) in cases.items():
    f=F(c,s); a=power(f,al)
    integral=all(x.denominator==1 for x in a)
    a=[int(x) for x in a] if integral else None
    f2=mul(f,f); f3=mul(f2,f)
    r5=all(a[5*n+4]%5==0 for n in range((N-4)//5))
    r7=all(a[7*n+5]%7==0 for n in range((N-5)//7))
    r25=all(a[25*n+24]%25==0 for n in range((N-24)//25))
    lem5=all((f2 if al>0 else f3)[m]%5==0 for m in range(4,N,5))
    lem7=all(f2[m]%7==0 for m in range(5,N,7))
    f8=f2
    for _ in range(6): f8=mul(f8,f)
    print(name,'integral',integral,'mod5',r5,'mod7',r7,'mod25',r25,'| F^k lemma mod5',lem5,'mod7',lem7,'| F^8[5m+4]%25==0:',all(f8[m]%25==0 for m in range(4,N,5)))
