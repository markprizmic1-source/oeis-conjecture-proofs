# usage: hard7.py sign record out files...   -> writes list of curves with exact bound >= 7 below record
import sys, exact2 as X
sign=int(sys.argv[1]); rec=int(sys.argv[2]); out=sys.argv[3]; cand=set()
for fn in sys.argv[4:]:
    for l in open(fn):
        a,B=map(int,l.split())
        if B>=7 and abs(a)<rec and (a<0)==(sign<0): cand.add(a)
hard=[a for a in sorted(cand,key=abs) if X.bound(a)>=7]
open(out,"w").write("".join(f"{a}\n" for a in hard)); print(len(cand),len(hard))
