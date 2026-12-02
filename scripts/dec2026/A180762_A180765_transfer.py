import json,re
from itertools import product
from collections import defaultdict
def counts2d(k,N):
    rows=list(product((0,1),repeat=k))
    def hsat(r): return tuple(any(0<=j2<k and r[j2]==r[j] for j2 in (j-1,j+1)) for j in range(k))
    cur=defaultdict(int)
    for r in rows: cur[(r,hsat(r))]+=1
    out=[0]
    for n in range(1,N+1):
        out.append(sum(c for (r,f),c in cur.items() if all(f))//2)
        nxt=defaultdict(int)
        for (p,f),c in cur.items():
            for r in rows:
                if any((not f[j]) and r[j]!=p[j] for j in range(k)): continue
                h=hsat(r); nf=tuple(h[j] or r[j]==p[j] for j in range(k))
                nxt[(r,nf)]+=c
        cur=nxt
    return out, 4**k
def rec(a):
    d=json.load(open(f'/home/claude/oma/ent/{a}.json'));r=d[0] if isinstance(d,list) else d['results'][0]
    e=[c for c in r.get('formula',[]) if c.startswith('Empirical: a(n) =')][0]
    body=e.split('a(n) =')[1]
    m=re.search(r'for n ?> ?(\d+)',body); n0=int(m.group(1)) if m else None
    body=body.split('for')[0].split('. -')[0]
    C={}
    for c,i in re.findall(r'([+-]?\s*\d*)\s*\*?\s*a\(n-(\d+)\)',body):
        c=c.replace(' ',''); C[int(i)]=1 if c in ('','+') else (-1 if c=='-' else int(c))
    return C,n0,[int(t) for t in r['data'].split(',')],int(r['offset'].split(',')[0])
for a,k in [('A180762',2),('A180763',3),('A180764',4),('A180765',5)]:
    C,n0,data,off=rec(a); d=max(C)
    _,S=counts2d(k,1)
    if n0 is None: n0=d+off-1
    N=d+S+n0+3
    c,_=counts2d(k,N)
    ok=all(c[n]==sum(C[i]*c[n-i] for i in C) for n in range(max(n0+1,d+1),N+1))
    dataok=all(c[i+off]==data[i] for i in range(min(len(data),N+1-off)))
    print(a,'PROVED' if ok else 'FAIL','data',dataok,'n0',n0,'d',d,'N',N,flush=True)
