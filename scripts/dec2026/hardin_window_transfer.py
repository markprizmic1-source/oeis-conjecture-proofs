import json,re,sys
from itertools import product
from collections import defaultdict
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
def wcounts(k,w,P,shift,N):
    # count arrays of length L=n+shift over 0..k with all windows of length w satisfying P; return list indexed by n
    vals=range(k+1)
    cur=defaultdict(int)
    for t in product(vals,repeat=w-1): cur[t]+=1
    res={}
    L=w-1
    while L<=N+shift:
        n=L-shift
        if n>=0: res[n]=sum(cur.values())
        nxt=defaultdict(int)
        for t,c in cur.items():
            for v in vals:
                if P(t+(v,)): nxt[t[1:]+(v,)]+=c
        cur=nxt; L+=1
    return res,(k+1)**(w-1)
med=lambda a,b,c: sorted((a,b,c))[1]
P3=lambda t: t[0]+t[1]==2*t[2] or t[0]+t[2]==2*t[1] or t[1]+t[2]==2*t[0]
P4=lambda t: med(*t[:3])<=med(*t[1:])
jobs=[('A248428',3,3,P3),('A248429',4,3,P3),('A248430',5,3,P3),('A248431',6,3,P3),('A248432',7,3,P3),
('A250134',2,4,P4),('A250135',3,4,P4),('A250136',4,4,P4),('A250137',5,4,P4),('A250138',6,4,P4),('A250139',7,4,P4)]
for a,k,w,P in jobs:
    try: C,n0,data,off=rec(a)
    except Exception as ex: print(a,'parse fail',ex,flush=True); continue
    d=max(C); S=(k+1)**(w-1)
    if n0 is None: n0=d+off-1
    N=d+S+n0+4
    c,_=wcounts(k,w,P,2,N)
    ok=all(c[n]==sum(C[i]*c[n-i] for i in C) for n in range(max(n0+1,d),N+1) if n-d>=0)
    dataok=all(c[i+off]==data[i] for i in range(min(len(data),N+1-off)))
    print(a,'PROVED' if ok else 'FAIL','data',dataok,'d',d,'S',S,'N',N,flush=True)
