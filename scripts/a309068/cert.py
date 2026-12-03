# certified 2-descent for y^2 = x^3 - k^2 : cert.py listfile outfile part nparts
import cypari2, sys, os, time
pari=cypari2.Pari(); pari.allocatemem(3*10**9)
lst,out,part,nparts=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
done=set()
if os.path.exists(out): done=set(int(l.split()[0]) for l in open(out))
f=open(out,"a")
for i,l in enumerate(open(lst)):
    k=int(l.split()[0])
    if i%nparts!=part or k in done: continue
    t=time.time()
    pari(f"E=ellinit([0,0,0,0,-{k}^2]); R=ellrankinit(E); B=R[3][1];")
    c=int(pari("bnfcertify(B)")); r=pari("ellrank(R)")
    f.write(f"{k} {r[0]} {r[1]} {c} {time.time()-t:.2f}\n"); f.flush()
