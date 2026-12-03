# usage: search.py lo hi thr   -> for cube-free k in [lo,hi] with crude bound >= thr run PARI ellrank (GRH); log rank >= thr-ish
import cypari2, sys, os
pari=cypari2.Pari(); pari.allocatemem(3*10**9)
lo,hi,thr=map(int,sys.argv[1:4])
out=f"out/s_{lo}_{hi}.txt"
if os.path.exists(out): sys.exit()
N=hi+1
spf=list(range(N))
i=2
while i*i<N:
    if spf[i]==i:
        for j in range(i*i,N,i):
            if spf[j]==j: spf[j]=i
    i+=1
res=[];cnt=0
for k in range(max(lo,2),hi+1):
    t=k; s=1; ok=True
    while t>1:
        p=spf[t]; e=0
        while t%p==0: t//=p; e+=1
        if e>=3: ok=False; break
        if p%4==1: s+=1
        if p%12 in (1,11): s+=1
    if not ok or s<thr: continue
    cnt+=1
    r=pari(f"ellrank(ellinit([0,0,0,0,-{k}^2]))"); a,b=int(r[0]),int(r[1])
    if a>s: res.append(f"VIOLATION {k} {s} {a} {b}")
    res.append(f"{k} {s} {a} {b}")
open(out+".tmp","w").write(f"# candidates {cnt}\n"+"\n".join(res)+"\n"); os.rename(out+".tmp",out)
