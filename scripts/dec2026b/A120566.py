# A120566: A = A(A) - x*A(A(A)), A(0)=0.  Claim: all terms odd (A == x/(1-x) mod 2).
N=40
def mul(a,b):
    c=[0]*(N+1)
    for i,x in enumerate(a):
        if x:
            for j in range(N+1-i): c[i+j]+=x*b[j]
    return c
def comp(f,g):  # f(g), g(0)=0
    res=[0]*(N+1); p=[1]+[0]*N
    for k in range(1,N+1):
        p=mul(p,g)
        if f[k]: res=[r+f[k]*q for r,q in zip(res,p)]
    return res
a=[0,1]+[0]*(N-1)
for n in range(2,N+1):
    # solve for a_n: equation at x^n is linear: a_n = 2a_n + P - Q  => a_n = Q - P
    a[n]=0
    AA=comp(a,a); AAA=comp(a,AA)
    P=AA[n]; Q=AAA[n-1]
    a[n]=Q-P
    AA=comp(a,a); AAA=comp(a,AA)
    assert a[n]==AA[n]-AAA[n-1]
assert a[1:12]==[1,1,1,3,7,33,109,643,2623,17929,85349], a[1:12]
assert all(x%2==1 for x in a[1:])
print("A120566: all terms odd for n <= %d"%N)
