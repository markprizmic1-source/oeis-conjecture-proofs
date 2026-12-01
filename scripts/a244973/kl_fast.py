# Verify KL_t: Phi(p^t) = p^2 H(p^{t+1}) - H(p^t) == 0 mod p^{t+3}, H(n)=sum_{k<=n} (-1)^k C(2k,k)/k^2
# using p-adic unit arithmetic mod p^K.
import sys
from sympy import primerange
def vp_int(x,p):
    v=0
    while x%p==0: x//=p; v+=1
    return v
def check(p,t,K=None):
    if K is None: K=t+3+4
    M=p**K
    N=p**(t+1)
    # unit factorial u(x) = prod_{j<=x, p\nmid j} j mod M ; and e(x)=v_p(x!)
    # C(2k,k)/k^2 = p^{e(2k)-2e(k)-2v(k)} * u2k/u_k^2 * (k/p^v)^-2
    # we need exact value mod p^? including negative valuations; collect as fraction p^E * unit
    # Phi = p^2*H(pn) - H(n): accumulate p^2*c(k) for k<=N and -c(j) for j<=N/p in Z_p (mod p^{t+3}); terms individually may have negative valuation (k multiple of p) but total is integral.
    # So work with scaled sum: multiply everything by p^S, S = 2(t+1) (max negative valuation of c(k) is -2v(k) >= -2(t+1)).
    S=2*(t+2)
    MM=p**(K+S)
    u=[1]*(2*N+1); e=[0]*(2*N+1)
    for x in range(1,2*N+1):
        y=x; v=0
        while y%p==0: y//=p; v+=1
        e[x]=e[x-1]+v
        u[x]=u[x-1]*(x if v==0 else 1)%MM
    # u(x) excludes multiples of p, but x!/ (p-part) also includes the cofactors of multiples of p: need full unit part of x!
    # unit part of x! = u(x) * unit part of floor(x/p)! (recursive)
    from functools import lru_cache
    @lru_cache(None)
    def U(x):
        if x==0: return 1
        return u[x]*U(x//p)%MM
    def c_scaled(k):  # p^S * C(2k,k)/k^2 mod p^{K+S}
        y=k; vk=0
        while y%p==0: y//=p; vk+=1
        E=e[2*k]-2*e[k]-2*vk+S
        assert E>=0
        unit=U(2*k)*pow(U(k)*U(k)%MM*y%MM*y%MM,-1,MM)%MM
        return pow(p,E,MM)*unit%MM
    tot=0
    for k in range(1,N+1):
        tot+= p*p*((-1)**k)*c_scaled(k)
    for j in range(1,N//p+1):
        tot-= ((-1)**j)*c_scaled(j)
    tot%=MM
    # tot = p^S*Phi mod p^{K+S}; valuation of Phi
    if tot==0: return K
    return vp_int(tot,p)-S
res=[]
t=int(sys.argv[1]); pmax=int(sys.argv[2])
for p in primerange(7,pmax):
    v=check(p,t)
    res.append((p,v))
    if v< t+3: print('FAIL',p,v)
print('t',t,'min excess',min(v-(t+3) for p,v in res),res[:6],'...',res[-3:])
