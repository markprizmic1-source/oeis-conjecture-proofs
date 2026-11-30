"""Cross-check: decoupled bound (Chandee Thm 2.1 + LLS Thm 1.5). Best N0 = 1.8317e12 at (x,lam)=(1800,0.4913)."""
import math, cypari2
import cypari2
pari = cypari2.Pari()
KAPPA_UP = 1.5517405537
GAMMA = 0.5772156649015329
E = pari.ellinit([1, -1, 1, 1, -1])  # 54b1
def Emax(x, lam):
    lx=math.log(x); tot=0.0
    for p in [int(q) for q in pari.primes([5,int(x)])]:
        ap=int(pari.ellap(E,p)); s=[2.0, ap/math.sqrt(p)]; terms=[]; k=1
        while p**k<=x:
            while len(s)<=k: s.append(s[1]*s[-1]-s[-2])
            n=p**k; terms.append(s[k]/(k*n**(0.5+lam/lx))*math.log(x/n)/lx); k+=1
        f=lambda ch: sum((ch**(i+1))*t for i,t in enumerate(terms))
        tot+=max(f(1),f(-1),0.0)
    return tot
def bound(N,x,lam,em):
    lx=math.log(x); C=1728.0*N*N/(2*math.pi**2); q=8.0*N; ll=math.log(math.log(q))
    upE=em+(1+lam)/2*math.log(C)/lx+(lam*lam+lam)*2/(lx*lx)+8*math.exp(-lam)/(math.sqrt(x)*lx*lx)
    inv=(12*math.exp(GAMMA)/math.pi**2)*(ll-math.log(2)+0.5+1/ll+14*ll/math.log(q))
    return upE+2*math.log(inv)
def needed(N): return math.log(8/(math.pi**2*KAPPA_UP))+0.5*math.log(N)
def thr(x,lam):
    em=Emax(x,lam); lo,hi=10.0,40.0
    if bound(10**hi,x,lam,em)>=needed(10**hi): return None
    for _ in range(100):
        mid=(lo+hi)/2
        if bound(10**mid,x,lam,em)<needed(10**mid): hi=mid
        else: lo=mid
    return hi
LAM0=0.4912
best=(99,None)
for x in [1200,1500,1800,2000,2200,2500,3000]:
    for lam in [0.4913,0.5,0.6,0.7,0.8,1.0]:
        if lam>math.log(x)/2: continue
        t=thr(x,lam)
        if t and t<best[0]: best=(t,(x,lam))
        print(f'x={x} lam={lam}: 10^{t:.4f}' if t else f'x={x} lam={lam}: none', flush=True)
print('BEST: N0 = 10^%.4f = %.4g at (x,lam)=%s'%(best[0],10**best[0],best[1]))
