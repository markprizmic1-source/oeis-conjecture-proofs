# Check (*): 5*alpha/p - 2*beta + gamma - 2*w == 0 mod p, fast modular arithmetic.
import sys
from sympy import primerange
def check(p):
    P2=p*p
    h=(p-1)//2
    inv2=[0]*(2*p)  # inverses mod p^2 of 1..2p-1 (skip p)
    for s in range(1,2*p):
        if s%p: inv2[s]=pow(s,-1,P2)
    # alpha mod p^2: sum_{i<=h} (-1)^i C(2i,i)/i^2
    c=1; alpha=0; beta=0
    Hs=[0]*(2*p)  # harmonic mod p (for indices <p)
    for s in range(1,p): Hs[s]=(Hs[s-1]+pow(s,-1,p))%p
    for i in range(1,h+1):
        c=c*(2*i)*(2*i-1)%P2*inv2[i]%P2*inv2[i]%P2
        term=(-1)**i*c*inv2[i]%P2*inv2[i]%P2
        alpha=(alpha+term)%P2
        hb=(2*(Hs[2*i]-Hs[i])-2*pow(i,-1,p))%p   # 2i<p so H_{2i} fine
        beta=(beta+term*hb)%p
    assert alpha%p==0
    a_p=(alpha//p)%p
    # gamma = 2 sum_{u<=h} (-1)^u/(u^3 C(2u,u)) mod p
    c=1; gamma=0
    for u in range(1,h+1):
        c=c*(2*u)*(2*u-1)%p*pow(u*u,-1,p)%p
        gamma=(gamma+(-1)**u*pow(u**3*c,-1,p))%p
    gamma=2*gamma%p
    # w = (C(2p-1,p-1)-1)/p^3 mod p : compute C(2p-1,p-1) mod p^4
    P4=p**4; num=1
    for s in range(1,p):
        num=num*(p+s)%P4*pow(s,-1,P4)%P4
    w=((num-1)%P4)//p**3 %p
    return (5*a_p-2*beta+gamma-2*w)%p
pmax=int(sys.argv[1])
bad=[p for p in primerange(7,pmax) if check(p)]
print('primes 7..',pmax,'failures:',bad)
