# Run: python3 grh_threshold.py   (grid search; best (x,y)=(1000,1000) gives N0 = 4.0e5)
"""Coupled bound: Chandee Thm 2.1 (x, lam) for L_E(1) and LLS eq. (5.2) (y >= 132) for L(1,chi),
same chi = chi_{-8N}; worst case of chi(p) in {-1,0,1} per prime (chi(2)=0, chi(3)=+1)."""
import math, cypari2
pari=cypari2.Pari()
KAPPA_UP=1.5517405537
E=pari.ellinit([1,-1,1,1,-1])
def K(x,lam,y):
    lx,ly=math.log(x),math.log(y); tot=0.0
    P=int(max(x,y))
    for p in [int(q) for q in pari.primes([3,P])]:
        ap=int(pari.ellap(E,p)) if p>3 else 0
        s=[2.0, ap/math.sqrt(p)]
        terms={}
        k=1
        while p**k<=P:
            n=p**k; t=0.0
            if p>3 and n<=x:
                while len(s)<=k: s.append(s[1]*s[-1]-s[-2])
                t+=s[k]/(k*n**(0.5+lam/lx))*math.log(x/n)/lx
            if n<=y:
                t-=2*math.log(p)*(1/(n*k*math.log(p))-1/(y*ly))
            terms[k]=t; k+=1
        f=lambda ch: sum((ch**kk)*v for kk,v in terms.items())
        tot+= f(1) if p==3 else max(f(1),f(-1),0.0)
    return tot
def bound(N,x,lam,y,Kv):
    lx,ly=math.log(x),math.log(y); C=1728.0*N*N/(2*math.pi**2); q=8.0*N
    upE=Kv+(1+lam)/2*math.log(C)/lx+(lam*lam+lam)*2/(lx*lx)+8*math.exp(-lam)/(math.sqrt(x)*lx*lx)
    chi=2*(math.log(q/math.pi)/((math.sqrt(y)-1)*ly))*(1+(1+1/math.sqrt(y))/ly)+4/math.sqrt(y)
    return upE+chi
def needed(N): return math.log(8/(math.pi**2*KAPPA_UP))+0.5*math.log(N)
def thr(x,lam,y):
    Kv=K(x,lam,y); lo,hi=1.0,40.0
    if bound(10**hi,x,lam,y,Kv)>=needed(10**hi): return Kv,None
    for _ in range(100):
        mid=(lo+hi)/2
        if bound(10**mid,x,lam,y,Kv)<needed(10**mid): hi=mid
        else: lo=mid
    return Kv,hi
if __name__=='__main__':
    best=(99,None)
    for x in [300,600,1000,1800,3000,6000]:
        for y in [132,300,1000,3000,10000,30000]:
            Kv,t=thr(x,0.4913,y)
            if t and t<best[0]: best=(t,(x,y))
            print(f'x={x} y={y}: K={Kv:.3f} N0=10^{t:.3f}' if t else f'x={x} y={y}: none',flush=True)
    print('BEST N0=10^%.4f=%.4g at (x,y)=%s'%(best[0],10**best[0],best[1]))
