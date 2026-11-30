"""Local densities of L = x^2+3y^2+6z^2 used in Lemma 5 (Siegel's formula):
beta_2 = 1 (N odd), beta_3 = 2 (N == 1 mod 3), beta_p = 1 - 1/p^2 (p || N), beta_p = 1 + chi_{-8N}(p)/p otherwise."""
import numpy as np, cypari2
pari = cypari2.Pari()
def dens(G, N, p, k):
    mod = p**k; v = np.arange(mod, dtype=np.int64); Y, Z = np.meshgrid(v, v, indexing='ij'); Y = Y.ravel(); Z = Z.ravel()
    base = (G[1]*Y*Y + G[2]*Z*Z) % mod
    return sum(int(np.count_nonzero((G[0]*x*x + base) % mod == N % mod)) for x in range(mod)) / p**(2*k)
L = (1, 3, 6)
print('beta_2:', [dens(L, r, 2, 6) for r in (1, 3, 5, 7)])
print('beta_3:', [dens(L, r, 3, 4) for r in (1, 4, 7)])
print('p || N:', all(abs(dens(L, N, p, 3) - (1 - p**-2)) < 1e-12 for p in (5, 7, 11) for N in (p, 13*p)))
print('generic:', all(abs(dens(L, N, p, 2) - (1 + int(pari.kronecker(-8*N, p))/p)) < 1e-12
                      for p in (5, 7, 11, 13) for N in (7, 13, 19, 31, 37, 43) if N % p))
