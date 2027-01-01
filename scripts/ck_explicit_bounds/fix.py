# Exact check of BCL's Hilbert-series lemmas, with the sign of Lemma 2.12 corrected.
import importlib.util
spec=importlib.util.spec_from_file_location("ck","ck_min_m.py");ck=importlib.util.module_from_spec(spec);spec.loader.exec_module(ck)
def HSR_sign(g,n,n1,N,sign):
    F=ck.rat([1,0,-2*g,0,-(n-1)],ck.pmul([1,0,sign*(n1-1)],[1,-2*g,-(n-1)]),N);R=[1]
    for i in range(1,N):
        p=sum(F[i-2*j]*R[j] for j in range(i//2+1));v=p-sum(R[j]*R[i-j] for j in range(1,i))
        if v%2: return None
        R.append(v//2)
    return R
def direct(g,n,n1,N):
    full=ck.rat([1],[1,-2*g,-(n-1)],N);dv=ck.dims(full,N);sg=ck.rat([1],[1,0,n1-1],N);plus=[0]*N;H=sg[:]
    for k in range(1,N):
        tr=H[k];a=(dv[k]+tr)//2;b=dv[k]-a
        assert (dv[k]+tr)%2==0 and 0<=a<=dv[k],(g,n,n1,k)
        plus[k]=a;H=ck.onefactor(H,k,a,N)
        H=ck.plusfactor(H,k,b,N)
    R=[1]+[0]*(N-1)
    for k in range(1,N):R=ck.onefactor(R,k,-plus[k],N)
    return R
N=12;bad_paper=0
cases=[(g,n,n1) for g in range(0,4) for n in range(0,6) for n1 in range(n%2,n+1,2) if 2*g+n>2 and (g>0 or n>=3)]
for c in cases:
    d=direct(*c,N)
    assert HSR_sign(*c,N,+1)==d, c
    if HSR_sign(*c,N,-1)!=d: bad_paper+=1
print(len(cases),"cases: corrected sign (1+(n1-1)t^2) matches the direct computation in all;",bad_paper,"differ from the printed sign")
# corrected Lemma 3.2 with constant 2: 2*(1-gt)/Q(t) - (1-gt)^2(1+(n1-1)t^2)/(Q(t)Q(t^2)) >= 0 ?
N=80
for c in cases:
    g,n,n1=c
    Q=[1,-2*g,-(n-1)];Q2=[1,0,-2*g,0,-(n-1)]
    lhs=ck.rat(ck.pmul(ck.pmul([1,-g],[1,-g]),[1,0,n1-1]),ck.pmul(Q,Q2),N)
    rhs=[2*x for x in ck.rat([1,-g],Q,N)]
    neg=[i for i in range(N) if rhs[i]<lhs[i]]
    if neg: print("corrected Lemma 3.2 FAILS for (g,n,n1)=",c,"first at t^%d"%neg[0], "ratio at t^%d:"%(N-2), round(lhs[N-2]/max(1,rhs[N-2]/2),2))
# the repaired constant: K=2 unless g=0 and n1=n, where K=4
bad=0
for c in cases:
    g,n,n1=c; K=4 if (g==0 and n1==n) else 2
    Q=[1,-2*g,-(n-1)];Q2=[1,0,-2*g,0,-(n-1)]
    lhs=ck.rat(ck.pmul(ck.pmul([1,-g],[1,-g]),[1,0,n1-1]),ck.pmul(Q,Q2),N)
    rhs=[K*x for x in ck.rat([1,-g],Q,N)]
    if any(rhs[i]<lhs[i] for i in range(N)): bad+=1; print("K fails",c)
print("repaired Lemma 3.2 (K=2, or K=4 when g=0 and n1=n) holds through t^%d in all %d cases; failures: %d"%(N-1,len(cases),bad))
