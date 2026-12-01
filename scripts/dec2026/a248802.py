from sympy import primerange, n_order
from math import lcm
def divides(q,m):  # q | 2^(2^m+2)+3 ?
    o=n_order(2,q)
    e=(pow(2,m,o)+2)%o
    return (pow(2,e,q)+3)%q==0
def per(q):
    o=n_order(2,q); v=0; oo=o
    while oo%2==0: oo//=2; v+=1
    return (n_order(2,oo) if oo>1 else 1), v
def check(target, mod, res, bad):  # m == res (mod mod), m>=res, excluding m with bad(m)
    ok=True
    # target divides on the class
    p,v=per(target); L=lcm(mod,p,180)
    for m in range(res, res+L*2, mod):
        if bad(m): continue
        if not divides(target,m): print('target fails at m',m); return False
    for q in primerange(5,target):
        p,v=per(q); L=lcm(mod,p,180)
        for m in range(res, res+2*L+mod*(v+1), mod):
            if bad(m): continue
            if divides(q,m): print('smaller prime',q,'divides at m',m); return False
    return True
# Conj 2: a(36n+16)=271 for n>=0, n != 1 mod 5   -> m=36n+16, exclude n%5==1
print('Conj2:',check(271,36,16,lambda m: ((m-16)//36)%5==1))
# Conj 3: a(84n+22)=523 for n>=0, n != 0 mod 5
print('Conj3:',check(523,84,22,lambda m: ((m-22)//84)%5==0))
# also primes 2,3 excluded trivially (number odd, not divisible by 3)
