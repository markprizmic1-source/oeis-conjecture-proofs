# a(n) = perm(i^2+j^2) = sum_k k!(n-k)! e_k e_{n-k}, e_k = e_k(1^2..n^2)   (rank-2 permanent expansion)
from math import factorial
from sympy import isprime
from itertools import permutations
def ek(n):
    E=[1]+[0]*n
    for j in range(1,n+1):
        for k in range(j,0,-1): E[k]+=j*j*E[k-1]
    return E
def a(n):
    E=ek(n); return sum(factorial(k)*factorial(n-k)*E[k]*E[n-k] for k in range(n+1))
def perm(n):
    s=0
    for p in permutations(range(1,n+1)):
        t=1
        for i,j in enumerate(p,1): t*=i*i+j*j
        s+=t
    return s
assert [a(n) for n in range(1,8)]==[perm(n) for n in range(1,8)]
assert [a(n) for n in range(0,5)]==[1,2,41,3176,620964]
bad=[n for n in range(1,400) if not isprime(2*n+1) and a(n)%(2*n+1)]
print("composite 2n+1 with a(n) not divisible, n<400:",bad)
print("N=9:",a(4)%9,"N=25:",a(12)%25)
