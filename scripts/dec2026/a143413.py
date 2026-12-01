from math import comb, factorial
def a(n):
    if n==0: return -1
    s=sum((-1)**k*comb(n+1,k)*factorial(2*n-k) for k in range(n+2)); return s//factorial(n-1)
def b(n):
    s=sum(comb(n-1,k)*factorial(2*n-k) for k in range(n)); return s//factorial(n+1)
badA=[(n,m) for m in range(1,40) for n in range(0,60) if (a(n+m)-(-1)**m*a(n))%m]
badB=[(n,m) for m in range(1,40) for n in range(1,60) if (b(n+m)-b(n))%m]
print("a(n+m) == (-1)^m a(n) mod m failures:",badA[:5]," b(n+m)==b(n) mod m failures (n>=1):",badB[:5])
