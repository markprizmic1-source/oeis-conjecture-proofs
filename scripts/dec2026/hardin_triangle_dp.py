import sys
from collections import defaultdict
def count(k,n,mode):
    def ok(a,b):
        d=abs(a-b)
        return d<=1 if mode=='le1' else (d==1 if mode=='eq1' else d<=2)
    king = mode=='king2'
    # state: (prev tuple, cur tuple) ; prev full row i-1 kept, cur partial row i
    cur=defaultdict(int)
    for v in range(n+1): cur[((),(v,))]+=1
    for i in range(1,k):
        # move cur row to prev
        st=defaultdict(int)
        for (p,c),w in cur.items(): st[(c,())]+=w
        for j in range(i+1):
            nst=defaultdict(int)
            for (p,c),w in st.items():
                for v in range(n+1):
                    if j>0 and not ok(c[-1],v): continue
                    if j<i and not ok(p[j],v): continue          # vertical: prev (i-1,j) exists if j<=i-1
                    if king:
                        if j-1>=0 and j-1<i and not ok(p[j-1],v): continue  # diag from (i-1,j-1)
                        if j+1<i and not ok(p[j+1],v): continue   # antidiag from (i-1,j+1)
                    # compress: keep only prev entries still needed: indices >= j (and j for king as j-1 at next step)
                    nst[(p,c+(v,))]+=w
            # compress prev: entries with index < j (king: < j) are not needed after placing col j
            st=defaultdict(int)
            for (p,c),w in nst.items():
                keep = j  # next col j+1 needs p[j] (king: p[j]) and onward
                pp = tuple(None if idx<keep else x for idx,x in enumerate(p))
                st[(pp,c)]+=w
        cur=st
    return sum(cur.values())
if __name__=='__main__':
    k=int(sys.argv[1]); mode=sys.argv[2]; lo=int(sys.argv[3]); hi=int(sys.argv[4])
    print(k,mode,{n:count(k,n,mode) for n in range(lo,hi+1)},flush=True)
