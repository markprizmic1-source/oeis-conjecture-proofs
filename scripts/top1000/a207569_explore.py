# formal power series in x, q = 1+x, truncated at x^M; exact integers/fractions
from fractions import Fraction as Fr
M = 40
def mul(a,b):
    c=[0]*M
    for i,u in enumerate(a):
        if u:
            for j in range(M-i):
                if b[j]: c[i+j]+=u*b[j]
    return c
def add(a,b): return [u+v for u,v in zip(a,b)]
def sc(a,s): return [u*s for u in a]
def qpow(k):  # (1+x)^k, k may be negative
    from math import comb
    if k>=0: return [comb(k,i) for i in range(M)]
    # (1+x)^k = sum binom(k,i) x^i generalized
    out=[];c=Fr(1)
    for i in range(M):
        out.append(c); c=c*(k-i)/(i+1)
    return out
one=[1]+[0]*(M-1)
def val(a):
    for i,u in enumerate(a):
        if u: return i
    return M
# A = sum_n prod_{k=1..n} (q^(2k-1)-1)
A=[0]*M; t=one[:]; n=0
while val(t)<M:
    A=add(A,t); n+=1; t=mul(t,add(qpow(2*n-1),sc(one,-1)))
print('A ', A[:20])
# C1 = sum (-1)^n prod_{k=1..n} (1+(-1/q)^k)
C1=[0]*M; t=one[:]; n=0
while val(t)<M:
    C1=add(C1,sc(t,(-1)**n)); n+=1; t=mul(t,add(one,sc(qpow(-n),(-1)**n)))
print('C1', [int(u) for u in C1[:20]], C1==A)
# C2 = sum (-1)^n q^(n+1) prod (1+(-1)^k q^k)^2
C2=[0]*M; t=one[:]; n=0
while True:
    term=mul(sc(t,(-1)**n),qpow(n+1))
    if val(term)>=M: break
    C2=add(C2,term); n+=1; f=add(one,sc(qpow(n),(-1)**n)); t=mul(t,mul(f,f))
print('C2', C2[:20], C2==A)
