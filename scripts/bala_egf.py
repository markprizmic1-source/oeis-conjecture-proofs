#!/usr/bin/env python3
"""Verification for: Bala's periodicity conjectures for e.g.f.s of the form G(e^x - 1).
For each sequence we build G(w) as an exact power series, check that its coefficients are integers
(or, where stated, have only the denominators 2 or 3), recompute the OEIS data from
a(n) = sum_k g_k k! S(n,k), and check eventual periodicity modulo k with period lambda(k).
Standard library only."""
from fractions import Fraction as Fr
from math import comb, factorial, gcd
K=70   # number of w-coefficients
N=60   # number of terms a(0..N-1)
ok=True
def check(c,m):
    global ok
    if not c: ok=False; print("FAIL",m)
# --- truncated power series in w ---
def S(lst): return ([Fr(x) for x in lst]+[Fr(0)]*K)[:K]
ONE=S([1]); W=S([0,1])
def add(a,b): return [x+y for x,y in zip(a,b)]
def sub(a,b): return [x-y for x,y in zip(a,b)]
def scal(c,a): return [c*x for x in a]
def mul(a,b):
    r=[Fr(0)]*K
    for i,x in enumerate(a):
        if x:
            for j in range(K-i): r[i+j]+=x*b[j]
    return r
def inv(a):
    assert a[0]!=0
    r=[Fr(0)]*K; r[0]=Fr(1)/a[0]
    for n in range(1,K): r[n]=-sum(a[i]*r[n-i] for i in range(1,n+1))/a[0]
    return r
def powi(a,n):
    r=ONE
    for _ in range(n): r=mul(r,a)
    return r
def powr(a,alpha):  # a[0]=1, real exponent alpha (Fraction): via J.C.P. Miller recurrence
    assert a[0]==1
    r=[Fr(0)]*K; r[0]=Fr(1)
    for n in range(1,K): r[n]=sum(((alpha*k-(n-k))*a[k]*r[n-k]) for k in range(1,n+1))/n
    return r
def compose(f,g):  # f(g), g[0]=0
    r=[Fr(0)]*K; p=ONE
    for k in range(K):
        if f[k]: r=add(r,scal(f[k],p))
        p=mul(p,g)
    return r
U=add(ONE,W)       # u = e^x = 1+w
UI=inv(U)
def upow(n): return powi(U,n) if n>=0 else powi(UI,-n)
cat=[Fr(comb(2*k,k),k+1) for k in range(K)]
part=[0]*K; part[0]=1
for s in range(1,K):
    for n in range(s,K): part[n]+=part[n-s]
G={}
G['A004123']=inv(sub(ONE,scal(2,W)))
G['A002050']=mul(mul(W,U),inv(sub(ONE,W)))
G['A080253']=mul(U,inv(sub(scal(2,ONE),powi(U,2))))
G['A006531']=compose(cat,mul(W,UI))
G['A167137']=S([Fr(x) for x in part])
p=ONE
for k in range(1,K): p=mul(p,add(ONE,powi(W,k)))
G['A305550']=p
G['A052895']=S(cat)
G['A064618']=S([Fr(factorial(k)) for k in range(K)])
G['A354242']=powr(sub(ONE,scal(4,W)),Fr(-1,2))
G['A354253']=powr(sub(ONE,scal(8,W)),Fr(-1,2))
G['A320352']=mul(W,inv(add(sub(U,powi(U,2)),ONE)))
G['A355409']=inv(sub(add(ONE,powi(U,2)),powi(U,3)))
cf=ONE
for k in range(K,0,-1): cf=inv(sub(ONE,mul(powi(W,k),cf)))
G['A301921']=cf
p=ONE
for k in range(1,9): p=mul(p,inv(sub(ONE,powi(W,k*k))))
G['A306082']=p
p=ONE; q=ONE; r=ONE
for k in range(1,K):
    wk=powi(W,k); p=mul(p,mul(add(ONE,wk),add(ONE,wk))); q=mul(q,inv(mul(sub(ONE,wk),sub(ONE,wk)))); r=mul(r,mul(mul(add(ONE,wk),add(ONE,wk)),inv(mul(sub(ONE,wk),sub(ONE,wk)))))
G['A316142']=p; G['A316143']=q; G['A316144']=r
s=ONE; pr=ONE
for n in range(1,K):
    pr=mul(pr,sub(upow(2*n-1),ONE)); s=add(s,pr)
G['A215066']=s
G['A259533']=mul(powi(U,3),inv(sub(scal(2,ONE),U)))
G['A162314']=mul(powi(U,2),inv(sub(scal(2,ONE),powi(U,2))))
s=[Fr(0)]*K
for n in range(0,K): s=add(s,powi(sub(ONE,upow(-n)),n))
G['A220181']=s
s=[Fr(0)]*K
for j in range(0,K): s=add(s,scal(Fr(4)**j,powi(sub(upow(j),ONE),j)))
G['A338040']=s
s=[Fr(0)]*K
for n in range(0,K): s=add(s,powi(sub(upow(n),ONE),n))
G['A122399']=s
s=[Fr(0)]*K
for n in range(0,K): s=add(s,scal(Fr(1,2**n),powi(sub(upow(n),upow(-n)),n)))
G['A224899']=s
s=[Fr(0)]*K
for n in range(0,K): s=add(s,powi(mul(sub(upow(2*n),ONE),inv(add(upow(2*n),ONE))),n))
G['A221077']=s
DEN={'A224899':2,'A221077':2}   # allowed denominators (only for moduli coprime to these)
DATA={
'A004123':(0,[1,2,10,74,730,9002,133210,2299754,45375130,1007179562]),
'A002050':(0,[0,1,5,25,149,1081,9365,94585,1091669,14174521]),
'A080253':(0,[1,3,17,147,1697,24483,423857,8560947,197613377]),
'A006531':(0,[1,1,3,19,183,2371,38703,763099,17648823]),
'A167137':(0,[1,1,5,31,257,2551,30065,407191,6214577]),
'A305550':(0,[1,1,3,19,135,1171,12543,156619,2185095]),
'A052895':(0,[1,1,5,43,545,9211,195305,4990483]),
'A064618':(0,[1,1,5,49,821,21121,775205,38516689]),
'A354242':(0,[1,2,14,158,2486,50222,1239254]),
'A354253':(0,[1,4,52,1108,32980,1261204]),
'A320352':(0,[0,1,3,19,159,1651,20583,299419]),
'A355409':(0,[1,1,7,55,571,7471,117307,2148175]),
'A301921':(0,[1,1,3,19,159,1651,21303,324619]),
'A306082':(0,[1,1,3,13,99,901,8763,92653]),
'A316142':(0,[1,2,8,56,476,4832,58508,815936]),
'A316143':(0,[1,2,12,92,912,10772,148512]),
'A316144':(0,[1,4,28,268,3148,43564,692428]),
'A215066':(0,[1,1,7,127,4315,235831,18911467]),
'A259533':(0,[1,4,18,94,582,4294,37398]),
'A162314':(0,[1,4,24,208,2400,34624,599424]),
'A220181':(0,[1,1,7,115,3451,164731,11467387]),
'A338040':(0,[1,4,132,11140,1763076,449262724]),
'A122399':(0,[1,1,9,211,9285,658171,68504709]),
'A224899':(0,[1,1,8,163,6272,389581,35560448]),
'A221077':(0,[1,1,8,160,5888,345856,29677568]),
}
# Stirling numbers of the second kind
St=[[0]*(K+1) for _ in range(N)]; St[0][0]=1
for n in range(1,N):
    for k in range(1,min(n,K)+1): St[n][k]=k*St[n-1][k]+St[n-1][k-1]
def carmichael(m):
    from math import lcm
    res=1; x=m; p=2
    fac={}
    while p*p<=x:
        while x%p==0: fac[p]=fac.get(p,0)+1; x//=p
        p+=1
    if x>1: fac[x]=fac.get(x,0)+1
    for p,e in fac.items():
        l=(p-1)*p**(e-1)
        if p==2 and e>=3: l//=2
        res=lcm(res,l)
    return res,max(fac.values()) if fac else 0
for name,g in G.items():
    d=DEN.get(name,1)
    for k in range(K):
        den=g[k].denominator
        while d>1 and den%d==0: den//=d
        check(den==1,f"{name}: coefficient g_{k} has denominator {g[k].denominator}")
    a=[sum(g[k]*factorial(k)*St[n][k] for k in range(0,min(n,K-1)+1)) for n in range(N)]
    check(all(x.denominator==1 for x in a),f"{name} integrality")
    off,dat=DATA[name]
    check([int(x) for x in a[:len(dat)]]==dat,f"{name}: data mismatch {[int(x) for x in a[:len(dat)]]}")
    for m in range(1,40):
        if d>1 and m%d==0: continue
        L,e=carmichael(m); n0=max(e,1)
        check(all((a[n+L]-a[n])%m==0 for n in range(n0,N-L)),f"{name}: period lambda({m}) fails")
# A195415: a(n) = A221077(n)/4^(n-1) for n>=1; check against data
a221=[sum(G['A221077'][k]*factorial(k)*St[n][k] for k in range(0,n+1)) for n in range(N)]
a195=[a221[n]/Fr(4)**(n-1) for n in range(1,N)]
check([int(x) for x in a195[:8]]==[1,2,10,92,1351,28982,855100,33214232],"A195415 data")
for p in [3,5,7,11,13]:
    check(all((a195[i+p-1]-a195[i])%p==0 for i in range(0,N-p-1)),f"A195415 mod {p}")
print("all checks passed" if ok else "SOME CHECKS FAILED")
