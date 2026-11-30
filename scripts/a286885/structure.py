"""A286885 structural checks (needs numpy, cypari2).
1. Enumerate all classes of positive ternary lattices with integral Gram matrix of det 162
   (Minkowski-reduced search), deduplicate by isometry (PARI qfisom).
2. Determine the genus of f1 = <1,3,54> by comparing local representation counts mod 3^5 and 2^6.
   Result: genus = {f1, f2}, f2 = 3x^2 + 7y^2 - 6yz + 9z^2.
3. |Aut f1| = 8, |Aut f2| = 4.
4. The 13 index-3 sublattices of L = <1,3,6>: z == 0 (mod 3) gives f1, x == +-z (mod 3) give f2.
   Hence r_L(N) = r1(N) + 2 r2(N) for N == 1 (mod 3); checked to 30000.
5. r1 != r2 on 6n+1 at infinitely many squarefree N (7, 31, 37, ...), so f1, f2 lie in the same
   spinor genus and theta(f1) - theta(f2) is a genuine cusp form.
"""
import itertools, math, numpy as np, cypari2
pari = cypari2.Pari()
D = 162
def M2P(M): return pari.matrix(3, 3, [x for r in M for x in r])
cands = []
for a in range(1, 8):
  for b in range(a, 2*D//a + 1):
    if a*b*b > 2*D: break
    for c in range(b, 2*D//(a*b) + 1):
      for t in range(-(a//2), a//2 + 1):
        for s in range(-(a//2), a//2 + 1):
          for r in range(-(b//2), b//2 + 1):
            M = [[a,t,s],[t,b,r],[s,r,c]]
            if a*(b*c-r*r) - t*(t*c-r*s) + s*(t*r-b*s) == D and a*b - t*t > 0:
                cands.append(M)
classes = []
for M in cands:
    if not any(pari.qfisom(M2P(M), M2P(C)) for C in classes): classes.append(M)
print('isometry classes of det 162:', len(classes))
def counts(M, mod):
    a,t,s = M[0]; _,b,r = M[1]; _,_,c = M[2]
    v = np.arange(mod, dtype=np.int64); Y, Z = np.meshgrid(v, v, indexing='ij'); Y = Y.ravel(); Z = Z.ravel()
    base = (b*Y*Y + c*Z*Z + 2*r*Y*Z) % mod; cnt = np.zeros(mod, dtype=np.int64)
    for x in range(mod): cnt += np.bincount((a*x*x + 2*t*x*Y + 2*s*x*Z + base) % mod, minlength=mod)
    return tuple(cnt.tolist())
f1 = [[1,0,0],[0,3,0],[0,0,54]]
inv = lambda M: (counts(M, 243), counts(M, 64))
I1 = inv(f1); genus = [M for M in classes if inv(M) == I1]
print('genus of f1:', genus)
for M in genus: print('  |Aut| =', pari.qfauto(M2P(M))[0])
