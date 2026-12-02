import sympy as sp
from a276472_diag import Dd, w, t, kap
# --- A026725 directly from its definition, to confirm the walk-model g.f.s
def A026725(N):
    T = {}
    for n in range(N+1):
        for k in range(n+1):
            if k == 0 or k == n: T[(n,k)] = 1
            else:
                v = T[(n-1,k-1)] + T[(n-1,k)]
                if n % 2 == 1 and k == (n-1)//2: v += T[(n-2,k-1)]
                T[(n,k)] = v
    return T
TT = A026725(40)
a26 = [TT[(2*n,n)] for n in range(20)]
a32 = [sum(TT[(n,k)] for k in range(n+1)) for n in range(40)]
z = sp.symbols('z')
wz = sp.sqrt(1 - 4*z**2)
G26 = (1/w)*(1 + kap**2/(w - t))                         # in t
F32 = (1/(1 - 2*z))*(1 + ((1 - wz)/2)*z/(wz - z**2))      # in z
def ser_t(e, N):
    q = sp.symbols('q'); s = sp.series(e.subs(w, sp.sqrt(1 - 4*q)), q, 0, N).removeO()
    return [s.coeff(q, i) for i in range(N)]
assert ser_t(G26, 20) == a26, (ser_t(G26, 8), a26[:8])
s32 = sp.series(F32, z, 0, 40).removeO()
assert [s32.coeff(z, i) for i in range(40)] == a32
print('walk-model g.f.s reproduce A026726 (20 terms) and A026732 (40 terms) from the A026725 recurrence')
D0, D1, Dm1, Dm3 = Dd(0), Dd(1), Dd(-1), Dd(-3)
A054441 = t/(w*(w - t)); A026671 = 1/(w - t)
print('rel 5 :', sp.simplify(D0 - 1 - 3*A054441))
print('rel 8*:', sp.simplify(t*D1 - Dm1 - (t + t**2*A026671)))          # = 1 at n=1, A026671(n-2) for n>=2
print('rel 9 :', sp.simplify((Dm3/t - Dm1 + t) - 2*t*(G26 - 1)))
lhs10 = (Dm1 - t*D0) + z*(D0 - 1 - Dm1)
lhs10 = lhs10.subs(w, wz).subs(t, z**2)
print('rel 10:', sp.simplify(lhs10 - 2*z**3*F32))
