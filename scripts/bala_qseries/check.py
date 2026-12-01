# Compare exponent sets of the series (from verify.py -> series.json) with the OEIS sequences,
# and check the closed (theta) forms derived in proof.md coefficient-by-coefficient.
import json, math
N=600
S={k:dict(map(tuple,v)) for k,v in json.load(open('series.json')).items()}
T=lambda m:m*(m+1)//2
seq={
 'A039825':[ (n*n+n+8)//4 for n in range(1,200)][1:],          # apart from first term
 'A054925':[ -(-n*(n-1)//4) for n in range(0,200)][1:],         # apart from first term
 'A132411':[0,1]+[n*n-1 for n in range(2,50)],
 'A165718':sorted({k*(k+7)//6 for k in range(1,200) if k*(k+7)%6==0}),
 'A174114':sorted({(n*n+n+2)//2//2 for n in range(0,200) if (n*n+n+2)//2%2==0}),
 'A266883':sorted({m*(4*m+1)+1 for m in range(-100,100)}),
 'A268539':sorted({(s*s-25)//48 for s in range(1,400) if (s*s-25)%48==0 and s*s>=25}),
}
for k,v in seq.items():
    a=sorted(x for x in set(v) if x<N); b=sorted(S[k])
    print(k,'exponents == sequence terms (<%d):'%N, a==b, '' if a==b else (set(a)^set(b)))
# closed forms
def cf(name):
    c={}
    def add(e,s):
        if e<N: c[e]=c.get(e,0)+s
    for m in range(0,80):
        t=T(m)
        if name=='A174114' and t%2: add((t+1)//2,1)
        if name=='A266883' and t%2==0: add(t//2+1,1)
        if name=='A039825':
            if t%2: add((t+3)//2,1)
            else: add((t+4)//2,-1)
        if name=='A054925':
            if t%2==0: add(t//2,1)
            else: add((t+1)//2,-1)
        if name=='A132411' and m>=1: add(m*m-1,1)
    return {e:s for e,s in c.items() if s}
for k in ['A039825','A054925','A132411','A174114','A266883']:
    print(k,'closed form matches series:',cf(k)==S[k])
# A165718 reduction: sum q^{2n^2+3n}/(-q;q)_{2n+2} == 1 - q + sum_{m>=2} (q^{(3m^2-m)/2-1} - q^{(3m^2+m)/2-1})
M=300
def inv(a):
    b=[0]*M;b[0]=1
    for n in range(1,M): b[n]=-sum(a[k]*b[n-k] for k in range(1,n+1))
    return b
X=[0]*M; n=0
while 2*n*n+3*n<M:
    p=[0]*M;p[0]=1
    for k in range(1,2*n+3):
        p=[p[i]+(p[i-k] if i>=k else 0) for i in range(M)]
    d=inv(p); e=2*n*n+3*n
    for i in range(M-e): X[i+e]+=d[i]
    n+=1
R=[0]*M; R[0]+=1; R[1]-=1
for m in range(2,40):
    a=(3*m*m-m)//2-1; b=(3*m*m+m)//2-1
    if a<M: R[a]+=1
    if b<M: R[b]-=1
print('A165718 reduction verified to q^%d:'%M, X==R)
