# A355151: phi(A)=x/(1+x), phi(y)=sum_{n>=1} (-1)^(n+1) y^(n^2)  [from (1-x)/(1+x)=theta4(A)]
# A354651: 1/(1-x) = sum_{n>=1} (-1)^(n-1) A^(n^2)  => phi(A) = x/(1-x)?? check: sum_{n>=1}(-1)^(n-1)A^{n^2} = phi(A); 1/(1-x) has constant 1 -> uses n>=0? compute directly
N=200
def solve(rhs, sign):
    # find A=sum a_n x^n, a_1=1, with phi(A)=rhs where phi(y)=sum_{n>=1} sign(n) y^{n^2}
    a=[0]*(N+1)
    import math
    for n in range(1,N+1):
        a[n]=0
        # compute phi(A) up to x^n with a[n]=0, then set a[n]=rhs[n]-that (coefficient of a[n] in phi(A) is 1 from y^1 term)
        A=a[:]
        tot=[0]*(N+1)
        pw=A[:]  # A^1
        k=1; cur_exp=1
        # accumulate A^{m} for m=1..n (only squares used)
        powA=[0]*(N+1); powA[0]=1
        m=0
        for sq in range(1,int(math.isqrt(n))+1):
            e=sq*sq
            while m<e:
                new=[0]*(n+1)
                for i,x in enumerate(powA[:n+1]):
                    if x:
                        for j in range(1,n+1-i):
                            if A[j]: new[i+j]+=x*A[j]
                powA=new+[0]*(N-n); m+=1
            for i in range(n+1): tot[i]+=sign(sq)*powA[i]
        a[n]=rhs[n]-tot[n]
    return a
import sys
r1=[0]+[(-1)**(k+1) for k in range(1,N+1)]      # x/(1+x)
a1=solve(r1, lambda s:(-1)**(s+1))
print('A355151',a1[1:13])
