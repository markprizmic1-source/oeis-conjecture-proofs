# Independent check: dim V_k^sigma via Lyndon words (n>=1) or explicit quotient algebra (n=0)
import itertools, sys
from fractions import Fraction
def lyndon_counts(letters, K):
    # letters: list of (weight, sign)
    L=len(letters); cnt={}
    def is_lyndon(w):
        n=len(w)
        return all(w < w[i:]+w[:i] for i in range(1,n))
    def rec(w,wt):
        if w and is_lyndon(tuple(w)):
            sg=1
            for x in w: sg*=letters[x][1]
            cnt[(wt,sg)]=cnt.get((wt,sg),0)+1
        for x in range(L):
            nw=wt+letters[x][0]
            if nw<=K: rec(w+[x],nw)
    rec([],0)
    return [cnt.get((k,1),0) for k in range(K+1)],[cnt.get((k,-1),0) for k in range(K+1)]
def ser_mul(a,b,N):
    c=[0]*N
    for i in range(N):
        if a[i]:
            for j in range(N-i): c[i+j]+=a[i]*b[j]
    return c
def pow_one_minus(k,e,N):  # (1-t^k)^(-e), e>=0
    c=[0]*N; c[0]=1
    # binomial
    coef=1; j=0
    while k*j<N:
        c[k*j]=coef; coef=coef*(e+j)//(j+1); j+=1
    return c
def HSR_from(plus,N):
    R=[1]+[0]*(N-1)
    for k in range(1,N):
        if plus[k]: R=ser_mul(R,pow_one_minus(k,plus[k],N),N)
    return R
def HSR_fe(g,n,n1,N,sgn):
    # solve R^2 = F R(t^2)
    def rat(num,den):
        out=[]
        for i in range(N):
            v=num[i] if i<len(num) else 0
            for j in range(1,min(i,len(den)-1)+1): v-=den[j]*out[i-j]
            out.append(v)
        return out
    def pm(a,b):
        o=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b): o[i+j]+=x*y
        return o
    F=rat([1,0,-2*g,0,-(n-1)],pm([1,0,sgn*(n1-1)],[1,-2*g,-(n-1)]))
    R=[Fraction(1)]
    for i in range(1,N):
        p=sum(F[i-2*j]*R[j] for j in range(i//2+1)); v=p-sum(R[j]*R[i-j] for j in range(1,i))
        R.append(Fraction(v,2))
    return R
K=int(sys.argv[1]) if len(sys.argv)>1 else 8
for (g,n,n1) in [(0,3,3),(0,3,1),(0,4,4),(0,4,2),(0,4,0),(1,1,1),(1,2,0),(1,2,2),(1,3,3),(1,3,1),(2,1,1),(0,5,5)]:
    n2=(n-n1)//2
    letters=[(1,1)]*g+[(1,-1)]*g+[(2,1)]*n2+[(2,-1)]*(n1+n2-1)
    p,m=lyndon_counts(letters,K)
    R=HSR_from(p,K+1)
    c=HSR_fe(g,n,n1,K+1,+1); pr=HSR_fe(g,n,n1,K+1,-1)
    print((g,n,n1),"plus dims",p[1:],"corr ok",R==[int(x) for x in c] , "printed ok", R==pr)
