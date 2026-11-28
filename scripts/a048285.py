N=30
def mul(a,b):
    r=[0]*N
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b[:N-i]): r[i+j]+=x*y
    return r
def inv(a):
    r=[0]*N; r[0]=1
    for n in range(1,N): r[n]=-sum(a[k]*r[n-k] for k in range(1,n+1))
    return r
G=[0]*N
for n in range(N):
    term=[0]*N; term[n]=1
    for m in range(1,n+1):
        c=[1]+[-1 if 1<=k<=m else 0 for k in range(1,N)]
        term=mul(term,inv(c))
    G=[g+t for g,t in zip(G,term)]
# Bala's original form
B=[0]*N
for n in range(N):
    num=[0]*N; num[0]=1
    for _ in range(n): num=mul(num,[0,1,-1]+[0]*(N-3))
    for i in range(2,n+2):
        c=[0]*N; c[0]=1; c[1]=-2
        if i<N: c[i]+=1
        num=mul(num,inv(c))
    B=[b+t for b,t in zip(B,num)]
# brute force count
def brute(n):
    cnt=0
    def rec(path,h,up,lastpeak,peaks_ok):
        pass
    from itertools import product
    import sys
    res=0
    def go(steps, h, ups, prev, lastpeak):
        nonlocal res
        if ups==n and h==0: res+=1; return
        if ups<n:
            go(steps+'U',h+1,ups+1,'U',lastpeak)
        if h>0:
            nl=lastpeak
            if prev=='U':
                if h<lastpeak: return_flag=True
                else: return_flag=False
                if return_flag: return
                nl=h
            go(steps+'D',h-1,ups,'D',nl)
    go('',0,0,'',0)
    return res
print('derived :',G[:16]); print('Bala    :',B[:16])
print('brute   :',[brute(n) for n in range(12)])
print('A048285 :',[1,1,2,4,9,21,51,126,316,800,2040,5230,13464,34773,90035,233590])
