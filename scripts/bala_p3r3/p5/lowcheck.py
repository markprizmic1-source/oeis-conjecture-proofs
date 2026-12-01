import pickle
r=pickle.load(open('low_K8.pkl','rb'))
def vfact(n): return sum(n//5**i for i in range(1,30))
K=8
ok=True
for nu in range(3,40):
    # A005258: denominator D_K(N)=5*prod_{c<K}(N-c), v = 1+v((K-1)!) since 5^nu > K-1
    vD=1+vfact(K-1)
    for s,vals in r['B'][0].items():
        m=min(v+k*nu for k,v in vals.items())-vD
        if m<3*nu+6: ok=False;print('B fail',s,nu,m)
    for s,vals in r['Bp'][0].items():
        need=3*nu+6-(nu if s=='M1p' else 0)   # v(M'_1)>=nu
        m=min(v+k*nu for k,v in vals.items())
        if m<need: ok=False;print('Bp fail',s,nu,m,need)
print('low part OK for 3<=nu<40 (linear in nu with slopes k-3>=0, k>=3; M1p: k>=2):',ok)
for w in r: print(w,r[w][0])
