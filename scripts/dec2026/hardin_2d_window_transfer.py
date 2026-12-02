import sys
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
med=lambda t: sorted(t)[1]
stats={'med':med,'mm':lambda t:max(t)-min(t),'sum':sum,'max':max}
def run(a,W,stat):
    f=stats[stat]
    rows=[r for r in product((0,1),repeat=W) if all(f(r[i:i+3])<=f(r[i+1:i+4]) for i in range(W-3))]
    C,n0,data,off=rec(a); d=max(C); S=len(rows)**3
    if n0 is None: n0=d+off-1
    N=d+S+n0+4
    cur=defaultdict(int)
    for t in product(rows,repeat=3):
        if all(f(tuple(t[r][j] for r in range(3)))<=f(tuple(t[r][j] for r in range(3))) for j in range(W)): cur[t]+=1
    c={}; L=3
    while L-2<=N:
        c[L-2]=sum(cur.values())
        nxt=defaultdict(int)
        for t,cnt in cur.items():
            for r in rows:
                if all(f((t[0][j],t[1][j],t[2][j]))<=f((t[1][j],t[2][j],r[j])) for j in range(W)):
                    nxt[(t[1],t[2],r)]+=cnt
        cur=nxt; L+=1
    ok=all(c[n]==sum(C[i]*c[n-i] for i in C) for n in range(n0+1,N+1))
    dataok=all(c[i+off]==data[i] for i in range(len(data)) if i+off in c)
    print(a,'PROVED' if ok else 'FAIL','data',dataok,'d',d,'S',S,'N',N,flush=True)
for a,W,s in [('A250497',3,'med'),('A250820',3,'mm'),('A251187',3,'sum')]: run(a,W,s)
