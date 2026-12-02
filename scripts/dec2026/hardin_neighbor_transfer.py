import sympy as sp, json, sys
x=sp.symbols('x')
preds={'ge2':lambda a,b:abs(a-b)>=2,'ne1':lambda a,b:abs(a-b)!=1,'le1':lambda a,b:abs(a-b)<=1,'ne0':lambda a,b:a!=b}
def counts(k,P,start0,rg,N):
    from collections import defaultdict
    if rg: cur={(0,0,0):1}
    elif start0: cur={(0,0):1}
    else: cur={(v,0):1 for v in range(k+1)}
    out=[0]
    for n in range(1,N+1):
        out.append(sum(c for st,c in cur.items() if st[1]))
        nxt=defaultdict(int)
        for st,c in cur.items():
            v,s=st[0],st[1]
            cand=range(min(k,st[2]+1)+1) if rg else range(k+1)
            for w in cand:
                g=P(v,w)
                if not s and not g: continue
                ns=(w,1 if g else 0,max(st[2],w)) if rg else (w,1 if g else 0)
                nxt[ns]+=c
        cur=nxt
    return out, (3*(k+1)*(k+1) if rg else 2*(k+1))
def emp(a):
    d=json.load(open(f'/home/claude/oma/ent/{a}.json'));r=d[0] if isinstance(d,list) else d['results'][0]
    e=[c for c in r.get('formula',[]) if 'Empirical g.f.' in c][0]
    expr=e.split('g.f.:')[1].split('. -')[0].strip().rstrip('.')
    E=sp.sympify(expr.replace('^','**')); B,D=sp.fraction(sp.together(E))
    return E,sp.Poly(B,x).degree(),sp.Poly(D,x).degree(),[int(t) for t in r['data'].split(',')],int(r['offset'].split(',')[0])
jobs=[('A221510',3,'ge2',1),('A221511',4,'ge2',1),('A221512',5,'ge2',1),('A221513',6,'ge2',1),('A221514',7,'ge2',1),('A221519',3,'ge2',0),
('A221536',2,'ne1',1),('A221537',3,'ne1',1),('A221538',4,'ne1',1),('A221539',5,'ne1',1),('A221540',6,'ne1',1),('A221541',7,'ne1',1),('A221567',2,'ne1',0),('A221677',2,'le1',1),('A221454',3,'ne0','rg')]
for a,k,p,s0 in jobs:
    try: E,db,dd,data,off=emp(a)
    except Exception as ex: print(a,'parse fail',ex,flush=True); continue
    rg = s0=='rg'
    # state bound S
    _,S=counts(k,preds[p],s0==1,rg,1)
    N=S+max(db,dd)+3
    c,_=counts(k,preds[p],s0==1,rg,N)
    sE=sp.series(E,x,0,N+1).removeO()
    eE=[int(sE.coeff(x,i)) for i in range(N+1)]
    ok=c[:N+1]==eE
    dataok = all(c[i+off]==data[i] for i in range(min(len(data),N+1-off)))
    print(a,'PROVED' if ok else 'MISMATCH','| data match',dataok,'| N',N, '' if ok else (c[:10],eE[:10]),flush=True)
