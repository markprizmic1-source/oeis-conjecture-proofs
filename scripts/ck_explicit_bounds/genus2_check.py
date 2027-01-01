# g=2, n=0: U = T(a1,a2,b1,b2)/(r), r=[a1,b1]+[a2,b2]; sigma: a->+1, b->-1. Compute sigma-graded dims of U_k.
import itertools, numpy as np
P=1000003
letters=4; sign=[1,1,-1,-1]
def idx(w):
    v=0
    for x in w: v=v*4+x
    return v
r={ (0,2):1,(2,0):-1,(1,3):1,(3,1):-1 }
K=6
Udims=[]
for k in range(K+1):
    words=list(itertools.product(range(4),repeat=k))
    if k<2:
        tr=sum(np.prod([sign[x] for x in w]) if w else 1 for w in words); Udims.append(((len(words)+tr)//2,(len(words)-tr)//2)); continue
    rows=[]
    for i in range(k-1):
        for u in itertools.product(range(4),repeat=i):
            for v in itertools.product(range(4),repeat=k-2-i):
                vec={}
                for (x,y),c in r.items():
                    vec[idx(u+(x,y)+v)]=c
                rows.append(vec)
    # split by parity of b-count
    res=[]
    for par in (1,-1):
        cols=[j for j,w in enumerate(words) if np.prod([sign[x] for x in w])==par]
        cm={j:i for i,j in enumerate(cols)}
        R=[r_ for r_ in rows if next(iter(r_)) in cm]
        M=np.zeros((len(R),len(cols)),dtype=np.int64)
        for i,r_ in enumerate(R):
            for j,c in r_.items(): M[i,cm[j]]=c%P
        # rank mod P
        M=M%P; rank=0; rows_,cols_=M.shape
        for c in range(cols_):
            piv=None
            for i in range(rank,rows_):
                if M[i,c]: piv=i;break
            if piv is None: continue
            M[[rank,piv]]=M[[piv,rank]]
            inv=pow(int(M[rank,c]),P-2,P); M[rank]=(M[rank]*inv)%P
            nz=np.nonzero(M[:,c])[0]
            for i in nz:
                if i!=rank: M[i]=(M[i]-M[i,c]*M[rank])%P
            rank+=1
        res.append(len(cols)-rank)
    Udims.append(tuple(res))
print("U dims (+,-):",Udims)
# PBW: prod_k (1-t^k)^{-[V_k]} with sigma grading; use dim and trace series
N=K+1
dimU=[a+b for a,b in Udims]; trU=[a-b for a,b in Udims]
from fractions import Fraction
# extract a_k=dim V_k^+, b_k=dim V_k^- : dim series = prod (1-t^k)^{-(a+b)}, trace series = prod (1-t^k)^{-a}(1+t^k)^{-b}
def mulf(A,k,e,plus=False):
    B=[0]*N; c=1; j=0
    while k*j<N:
        cc=c if not plus else c
        for i in range(N-k*j): B[i+k*j]+=(c*(1 if not plus else 1))*A[i]
        j+=1
        c=c*(e+j-1)//j if not plus else c*(-(e+j-1))//j
    return B
# simpler: brute force iterative
D=dimU[:]; T=trU[:]; a=[0]*N; b=[0]*N
def times(A,k,e,s):  # A*(1 - s t^k)^{e}, general integer e
    B=[0]*N; c=1; j=0
    while k*j<N:
        for i in range(N-k*j): B[i+k*j]+=c*(s**j)*A[i]
        c=c*(e-j)//(j+1)*(-1); j+=1
    return B
for k in range(1,N):
    d=D[k]; tr=T[k]; a[k]=(d+tr)//2; b[k]=(d-tr)//2
    D=times(D,k,d,1); T=times(times(T,k,a[k],1),k,b[k],-1)
print("dim V_k^+:",a[1:]," dim V_k^-:",b[1:])
R=[1]+[0]*(N-1)
for k in range(1,N): R=times(R,k,-a[k],1)
print("HS_R:",R)
