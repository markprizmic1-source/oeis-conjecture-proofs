import sys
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
from itertools import permutations
def T4(t): return any(sum(t)-t[i]==3*t[i] for i in range(4))
def MM(t):
    for (i,j,k,l) in [(0,1,2,3),(0,2,1,3),(0,3,1,2)]:
        if max(t[i],t[j])==min(t[k],t[l]) or max(t[k],t[l])==min(t[i],t[j]): return True
    return False
jobs=[(a,k,3,(lambda t:not P3(t)),2) for a,k in [('A248456',3),('A248457',4),('A248458',5),('A248459',6),('A248460',7)]]
jobs+=[(a,k,4,T4,3) for a,k in [('A248533',4),('A248534',5),('A248535',6),('A248536',7)]]
jobs+=[(a,k,4,(lambda t:not T4(t)),3) for a,k in [('A249284',2),('A249285',3),('A249286',4)]]
jobs+=[(a,k,4,MM,3) for a,k in [('A249701',2),('A249702',3),('A249703',4),('A249704',5),('A249705',6),('A249706',7)]]
jobs+=[(a,k,4,(lambda t:not MM(t)),3) for a,k in [('A250382',3),('A250383',4),('A250384',5),('A250385',6),('A250386',7)]]
for a,k,w,P,sh in jobs:
    try: C,n0,data,off=rec(a)
    except Exception as ex: print(a,'parse fail',ex,flush=True); continue
    d=max(C); S=(k+1)**(w-1)
    if n0 is None: n0=d+off-1
    N=d+S+n0+4
    c,_=wcounts(k,w,P,sh,N)
    try:
        ok=all(c[n]==sum(C[i]*c[n-i] for i in C) for n in range(n0+1,N+1))
    except KeyError as ex: ok=f'keyerr {ex}'
    dataok=all(c[i+off]==data[i] for i in range(len(data)) if i+off in c)
    print(a,'PROVED' if ok is True else f'FAIL {ok}','data',dataok,'d',d,'S',S,'N',N,flush=True)
