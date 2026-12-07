import sys
from functools import lru_cache
sys.setrecursionlimit(100000)
def norm(cells):
    mx=min(x for x,y in cells); my=min(y for x,y in cells)
    return frozenset((x-mx,y-my) for x,y in cells)
def transforms(cells):
    res=[]
    for f in [lambda x,y:(x,y),lambda x,y:(-y,x),lambda x,y:(-x,-y),lambda x,y:(y,-x),
              lambda x,y:(-x,y),lambda x,y:(x,-y),lambda x,y:(y,x),lambda x,y:(-y,-x)]:
        res.append(norm([f(x,y) for x,y in cells]))
    return res
def is_tlc(cells):
    S=set(cells)
    for (x,y) in S:
        if (x+1,y) in S and (x,y+1) in S and (x+1,y+1) in S: return False
    rows={}; cols={}
    for x,y in S: rows.setdefault(y,[]).append(x); cols.setdefault(x,[]).append(y)
    for d in (rows,cols):
        for k,v in d.items():
            if max(v)-min(v)+1!=len(v): return False
    # connectivity
    st=[next(iter(S))]; seen={st[0]}
    while st:
        x,y=st.pop()
        for nb in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if nb in S and nb not in seen: seen.add(nb); st.append(nb)
    return len(seen)==len(S)
# row-model generator of fixed shapes
def gen_rows(n):
    out=[]
    def rec(rows, area):
        if area==n: out.append(list(rows)); 
        if area>=n: return
        s,e=rows[-1]; L=e-s+1
        for L2 in range(1,n-area+1):
            # all placements of next row of length L2 intersecting [s,e] in exactly one cell
            for s2 in range(s-L2+1, e+1):
                e2=s2+L2-1
                inter=min(e,e2)-max(s,s2)+1
                if inter!=1: continue
                rows.append((s2,e2)); rec(rows, area+L2); rows.pop()
    for L in range(1,n+1):
        rec([(0,L-1)], L)
    return out
def cells_of(rows):
    return [(x,y) for y,(s,e) in enumerate(rows) for x in range(s,e+1)]
def unimodal_ok(rows):
    s=[r[0] for r in rows]; e=[r[1] for r in rows]
    def V(seq):  # non-increasing then non-decreasing
        i=0
        while i+1<len(seq) and seq[i+1]<=seq[i]: i+=1
        while i+1<len(seq) and seq[i+1]>=seq[i]: i+=1
        return i==len(seq)-1
    return V(s) and V([-v for v in e])
def fixed_shapes(n):
    res=set()
    for rows in gen_rows(n):
        if unimodal_ok(rows): res.add(norm(cells_of(rows)))
    return res
# brute force check for small n: grow all polyominoes
def all_polyominoes(n):
    cur={frozenset([(0,0)])}
    for k in range(1,n):
        nxt=set()
        for P in cur:
            for (x,y) in P:
                for nb in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                    if nb not in P: nxt.add(norm(list(P)+[nb]))
        cur=nxt
    return cur
if __name__=="__main__":
    for n in range(1,10):
        F=fixed_shapes(n)
        B={P for P in all_polyominoes(n) if is_tlc(P)}
        assert F==B, n
        print(n,len(F))
