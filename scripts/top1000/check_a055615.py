# A055615: F(t) = sum_{n>=1} n*mu(n)*exp(-n t). McGarvey conjectured F(t) -> -12 as t -> 0+ (Abel sum of n*mu(n)).
# Disproof: if F were bounded near 0, its Mellin transform Gamma(s)/zeta(s-1) would be analytic on Re s > 0,
# but zeta(rho)=0 at rho = 1/2 + 14.1347...i gives a pole at s = 1+rho.  Numerics below show the blow-up.
import numpy as np, mpmath as mp
N = 6_000_000
# Mobius function by a linear-time smallest-prime-factor sieve
spf = np.zeros(N+1, dtype=np.int32)
for p in range(2, int(N**0.5)+1):
    if spf[p] == 0:
        sl = spf[p*p::p]; sl[sl == 0] = p; spf[p*p::p] = sl
idx = np.arange(N+1); spf[spf == 0] = idx[spf == 0]          # primes (and 0,1) map to themselves
mu = np.zeros(N+1, dtype=np.int8); mu[1] = 1
for i in range(2, N+1):
    p = spf[i]; j = i // p
    mu[i] = 0 if j % p == 0 else -mu[j]
n = np.arange(N+1, dtype=np.float64)
for t in [1e-1, 3e-2, 1e-2, 3e-3, 1e-3, 3e-4, 1e-4, 3e-5, 1e-5, 5e-6]:
    w = np.exp(-n*t); F = float(np.sum(n*mu*w))
    print(f"t={t:<8g} F(t)={F: .6g}")
mp.mp.dps = 20
rho = mp.zetazero(1)
print('first zeta zero:', rho, ' |zeta(rho)| =', abs(mp.zeta(rho)), ' Gamma(1+rho) =', mp.gamma(1+rho))
