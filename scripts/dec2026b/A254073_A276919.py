from math import gcd
from sympy import totient, factorint, isprime
def N3(n):
    cubes=[pow(x,3,n) for x in range(n)]
    from collections import Counter
    C=Counter(cubes); tot=0
    for a,ca in C.items():
        for b,cb in C.items():
            c=(1-a-b)%n; tot+=ca*cb*C.get(c,0)
    return tot
def N4(n):
    from collections import Counter
    C=Counter(pow(x,3,n) for x in range(n))
    S2=Counter()
    for a,ca in C.items():
        for b,cb in C.items(): S2[(a+b)%n]+=ca*cb
    return sum(v*S2[(1-s)%n] for s,v in S2.items())
data=[1,4,9,16,25,36,90,64,162,100,121,144,252,360,225,256,289,648,468,400,810,484,529,576,625,1008,1458,1440,841,900]
assert [N3(n) for n in range(1,31)]==data
for n in range(1,400):
    good=totient(n)%3!=0
    assert (N3(n)==n*n)==good,n
    if n<160: assert (not good) or N4(n)==n**3
# local facts used in the proof
for p in [p for p in range(7,800) if isprime(p) and p%3==1]:
    d=N3(p)-p*p-6*p
    assert N3(p)>p*p and d*d<=4*p
for e in range(2,6): assert N3(3**e)==2*9**e
print("A254073 / A276919: claims and local facts verified")
