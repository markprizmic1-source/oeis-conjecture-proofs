import json, re, sys
sys.path.insert(0,'.')
from tm3 import counts, preds
def rec(a):
    d=json.load(open(f'/home/claude/oma/ent/{a}.json'));r=d[0] if isinstance(d,list) else d['results'][0]
    e=[c for c in r.get('formula',[]) if c.startswith('Empirical: a(n) =')][0]
    body=e.split('a(n) =')[1]
    m=re.search(r'for n ?> ?(\d+)',body); n0=int(m.group(1)) if m else None
    body=body.split('for')[0].split('. -')[0]
    terms=re.findall(r'([+-]?\s*\d*)\s*\*?\s*a\(n-(\d+)\)',body)
    C={}
    for c,i in terms:
        c=c.replace(' ','')
        c=1 if c in ('','+') else (-1 if c=='-' else int(c))
        C[int(i)]=c
    return C,n0,[int(t) for t in r['data'].split(',')],int(r['offset'].split(',')[0]),e
jobs=[('A221455',4,'ne0','rg'),('A221456',5,'ne0','rg'),('A221457',6,'ne0','rg'),('A221458',7,'ne0','rg'),('A221461',6,'ne0',1),('A221462',7,'ne0',1),
('A221520',4,'ge2',0),('A221521',5,'ge2',0),('A221522',6,'ge2',0),('A221523',7,'ge2',0),('A221569',4,'ne1',0),('A221570',5,'ne1',0),('A221571',6,'ne1',0),('A221572',7,'ne1',0),
('A221593',5,'le1',0),('A221594',6,'le1',0),('A221595',7,'le1',0)]
for a,k,p,s0 in jobs:
    try: C,n0,data,off,e=rec(a)
    except Exception as ex: print(a,'parse fail',ex,flush=True); continue
    rg=s0=='rg'
    _,S=counts(k,preds[p],s0==1,rg,1)
    d=max(C)
    if n0 is None: n0=d+off-1   # recurrence asserted for all n where defined: n >= off+d
    N=d+S+n0+3
    c,_=counts(k,preds[p],s0==1,rg,N)
    # check a(n) = sum C_i a(n-i) for n in (n0, N]  with a(n) for n>=1 (a(0)=0 convention: c[0]=0)
    ok=all(c[n]==sum(C[i]*c[n-i] for i in C) for n in range(max(n0+1,d+1),N+1))
    dataok=all(c[i+off]==data[i] for i in range(min(len(data),N+1-off)))
    print(a,'PROVED' if ok else 'FAIL','data',dataok,'n0',n0,'d',d,'N',N,flush=True)
