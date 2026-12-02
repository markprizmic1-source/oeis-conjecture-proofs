import sympy as sp, json, re
x=sp.symbols('x')
def gf(k):
    states=[(v,o) for v in range(k+1) for o in (0,1)]
    idx={s:i for i,s in enumerate(states)}
    S=len(states); M=sp.zeros(S,S)
    for (v,o) in states:
        for w in range(k+1):
            close = abs(w-v)<=1
            if not o and not close: continue
            M[idx[(v,o)], idx[(w,1 if close else 0)]] += 1
    u=sp.zeros(1,S); u[0,idx[(0,0)]]=1
    f=sp.zeros(S,1)
    for (v,o) in states:
        if o: f[idx[(v,o)],0]=1
    # sum_{n>=1} x^n u M^{n-1} f = x u (I - xM)^{-1} f
    G=sp.simplify((x*u*(sp.eye(S)-x*M).inv()*f)[0,0])
    return sp.factor(G)
for k,a in [(3,'A221678'),(4,'A221679'),(5,'A221680'),(6,'A221681'),(7,'A221682')]:
    d=json.load(open(f'/home/claude/oma/ent/{a}.json'));r=d[0] if isinstance(d,list) else d['results'][0]
    e=[c for c in r.get('formula',[]) if 'Empirical g.f.' in c][0]
    expr=e.split('g.f.:')[1].split('. -')[0].strip().rstrip('.')
    E=sp.sympify(expr.replace('^','**'))
    G=gf(k)
    print(a, sp.simplify(G-E)==0)
