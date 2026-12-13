# Lower bound M(K) >= n0/f for the real cyclic quartic field K of prime conductor f.
# For xi = a/beta (M = (beta) the prime above f), every gamma has N(a - gamma*beta) = +-a^4 mod f, coprime to f,
# and it is the norm of an integral ideal; so |N(xi - gamma)| >= n_min(a)/f, where n_min(a) is the least ideal norm n
# coprime to f with n = +-a^4 mod f. Ideal norms coprime to f: q^e with e arbitrary if chi(q)=1, e even if chi(q)=-1,
# 4 | e if chi(q)=+-i  (chi a quartic character mod f).  Output: max over a of n_min(a)/f.
from fractions import Fraction
from sympy import primitive_root, factorint
def bound(f):
    g=primitive_root(f); ind={pow(g,k,f):k for k in range(f-1)}
    order=lambda q: 4//__import__('math').gcd(ind[q%f],4)   # order of chi(q) in {1,2,4}
    def is_norm(n):
        for q,e in factorint(n).items():
            if q==f: return False
            if e%order(q): return False
        return True
    best=(0,None)
    for a in range(1,f):
        r=pow(a,4,f); n=1
        while not ((n%f in (r,(-r)%f)) and is_norm(n)): n+=1
        if n>best[0]: best=(n,a)
    return Fraction(best[0],f),best[1]
for f in (17,41,73,89,113):
    b,a=bound(f); print(f"f={f}: M(K) >= {b}  (a={a})")
