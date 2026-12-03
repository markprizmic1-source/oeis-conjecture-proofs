import sys, os, acert2
lst,out,part,nparts=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
skip=set()
for fn in sys.argv[5:]:
    if os.path.exists(fn): skip|=set(int(l.split()[0]) for l in open(fn))
if os.path.exists(out): skip|=set(int(l.split()[0]) for l in open(out))
f=open(out,"a")
for i,l in enumerate(open(lst)):
    k=int(l.split()[0])
    if i%nparts!=part or k in skip: continue
    try:
        j=acert2.certify(k); f.write(f"{k} {j['rank_lo']} {j['rank_hi']} 1 {j['ratio_upper']:.3f}\n")
    except Exception as e: f.write(f"{k} -1 99 0 {repr(e)[:80]}\n")
    f.flush()
