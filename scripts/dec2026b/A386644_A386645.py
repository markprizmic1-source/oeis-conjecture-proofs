# Hanna e.g.f.s: A386644: A = sum_n (A^n + x)^n x^n/n!;  A386645: A = sum_n (A^n + log A)^n x^n/n!.
# Claims: a(n) mod 6 = [1,4,3,4,5,4] (A386644) resp. [1,4,3,4,5,0] (A386645) by n mod 6, for n > 6.
# Proof: for p = 2, 3 build the candidate G in the finite algebra HA(p, M) and check G == Phi(G) exactly.
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lib'))
from hurwitz_modp import HA, integrate, inverse_unit
from math import comb, factorial
from fractions import Fraction
data={4:[1,1,5,34,437,7996,191497,5679178,200959929,8269303384,388201586381,20486491855534,1201171090068325],
      5:[1,1,5,46,665,13416,350227,11254300,430093617,19067201056,962456078051,54518610032844,3425698051345561]}
pat={4:[1,4,3,4,5,4],5:[1,4,3,4,5,0]}
def phi(H,G,which):
    p=H.p; x=H.gx(1)
    if which==4: L=x
    else: L=integrate(H, H.mul(H.D(G), inverse_unit(H,G)))
    out={}
    for r in range(p):
        T={}
        for j in range(p):
            cj=comb(r,j)%p
            if cj==0: continue
            Lj=H.one()
            for _ in range(j): Lj=H.mul(Lj,L)
            T=H.add(T, H.scal(cj, H.mul(H.nilpow(G, r*(r-j)), Lj)))
        out=H.add(out, H.mul(T, H.sel(r,p)))
    return out
for which in (4,5):
    d=data[which]
    for p,M in ((2,8),(3,9)):
        H=HA(p,M)
        f=lambda n: (d[n] if n<=6 else pat[which][n%6])%p
        G=H.from_seq(f)
        P=phi(H,G,which)
        assert P==G, (which,p)
    print("A38664%d: candidate is the unique solution mod 2 and mod 3 -> claim holds for all n>=6"%which)
