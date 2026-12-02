import json,re,sys
sys.path.insert(0,'.')
from itertools import product
from collections import defaultdict
import json,re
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

def counts2(k,N):
    rows=list(product((0,1),repeat=k))
    def hc(r): return tuple(sum(1 for j2 in (j-1,j+1) if 0<=j2<k and r[j2]==r[j]) for j in range(k))
    cur=defaultdict(int)
    for r in rows: cur[(r,tuple(min(2,x) for x in hc(r)))]+=1
    out=[0]
    for n in range(1,N+1):
        out.append(sum(c for (r,f),c in cur.items() if all(x>=2 for x in f))//2)
        nxt=defaultdict(int)
        for (p,f),c in cur.items():
            for r in rows:
                if any(f[j]+(1 if r[j]==p[j] else 0)<2 for j in range(k)): continue
                h=hc(r); nf=tuple(min(2,h[j]+(1 if r[j]==p[j] else 0)) for j in range(k))
                nxt[(r,nf)]+=c
        cur=nxt
    return out, 2**k*3**k
for a,k in [('A180752',3),('A180753',4),('A180754',5)]:
    C,n0,data,off=rec(a); d=max(C)
    if n0 is None: n0=d+off-1
    S=2**k*3**k; N=d+S+n0+3
    c,_=counts2(k,N)
    ok=all(c[n]==sum(C[i]*c[n-i] for i in C) for n in range(max(n0+1,d+1),N+1))
    dataok=all(c[i+off]==data[i] for i in range(min(len(data),N+1-off)))
    print(a,'PROVED' if ok else 'FAIL','data',dataok,'d',d,'N',N,flush=True)
