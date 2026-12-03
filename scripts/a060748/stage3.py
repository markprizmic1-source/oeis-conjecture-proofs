# certified 2-descent on survivors.  usage: stage3.py infile outfile part nparts [certify 0/1]
import cypari2, time, sys
pari=cypari2.Pari(); pari.allocatemem(3*10**9)
inf,outf,part,nparts,cert=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
S=sorted(int(l.split()[0]) for l in open(inf))
done=set()
try:
    done=set(int(l.split()[0]) for l in open(outf))
except FileNotFoundError: pass
out=open(outf,"a")
for i,m in enumerate(S):
    if i%nparts!=part or m in done: continue
    t=time.time()
    pari(f"E=ellinit([0,0,0,0,-432*{m}^2]); R=ellrankinit(E); B=R[3][1];")
    c=int(pari("bnfcertify(B)")) if cert else -1
    r=pari("ellrank(R)")
    out.write(f"{m} lo {r[0]} hi {r[1]} cert {c} cyc {pari('B.cyc')} t {time.time()-t:.1f}\n"); out.flush()
