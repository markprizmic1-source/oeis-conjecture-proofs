"""A286885: identify theta(f1) - theta(f2) (needs cypari2, numpy).
- c(N) = r1(N) - r2(N) lies in S_{3/2}(Gamma0(216), chi_8) with coordinates (2,0,6,0,0,2,0,0,0,0,0) in PARI's basis;
- it is a T(p^2)-eigenform with eigenvalue a_p(54b1) for p = 5,7,11,13 (exact linear algebra);
- Waldspurger: c(N)^2 = kappa sqrt(N) L(1, E x chi_{-8N}), kappa = 1.55174055369055590921..., q_E = 1728 N^2.
"""
import cypari2, numpy as np, math, json, itertools
pari = cypari2.Pari(); pari.allocatemem(2*10**9); pari.set_real_precision(40)
def counts(G, N):
    lam = min(np.linalg.eigvalsh(np.array(G, dtype=float))); R = int(math.isqrt(int(N/lam)) + 2)
    rng = np.arange(-R, R+1); X, Y = np.meshgrid(rng, rng, indexing='ij'); X = X.ravel(); Y = Y.ravel()
    out = np.zeros(N+1, dtype=np.int64)
    for z in range(-R, R+1):
        q = G[0][0]*X*X + G[1][1]*Y*Y + G[2][2]*z*z + 2*G[0][1]*X*Y + 2*G[0][2]*X*z + 2*G[1][2]*Y*z
        out += np.bincount(q[(q >= 0) & (q <= N)], minlength=N+1)
    return out
B = 3000
r1 = counts([[1,0,0],[0,3,0],[0,0,54]], B); r2 = counts([[3,0,0],[0,7,-3],[0,-3,9]], B); c = r1 - r2
pari('S=mfinit([216,3/2,8],1)')
pari('ser=[' + ','.join(str(int(v)) for v in c[:801]) + ']')
print('coordinates of c:', pari('mftobasis(S,ser)'))
pari('F=mflinear(mfbasis(S),mftobasis(S,ser))')
E = pari.ellinit([1,-1,1,1,-1])
for p in [5,7,11,13]:
    pari(f'T=mfhecke(S,F,{p*p})')
    print(f'T({p}^2) c == a_{p}(E) c :', bool(pari(f'mftobasis(S,T)=={int(pari.ellap(E,p))}*mftobasis(S,F)')))
for N in [7,31,37,43,61,73,79,1009,2011]:
    Ed = pari.ellinit(pari.elltwist(E, -8*N))
    print(N, 'N mod 8 =', N % 8, ' cond/N^2 =', int(pari.ellglobalred(Ed)[0])//(N*N),
          ' kappa =', int(c[N])**2/(pari.sqrt(N)*pari.lfun(Ed, 1)) if c[N] else '(c=0)')
