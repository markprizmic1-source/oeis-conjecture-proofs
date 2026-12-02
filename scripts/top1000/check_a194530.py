# Check script for the A194530 note.
# (1) a(n) = [y^n z^2] W, W the unique solution of W = z + z(W(y, y+z+yz) - W(y,z)) (the OEIS Maple iteration);
# (2) W = sum_{k>=1} (a;t)_k with a = 1/(1+z), t = 1/(1+y);
# (3) Bala's forms 1) and 2);  (4) the Andrews-Jelinek identity F1 = F3 to the working order.
from fractions import Fraction as Fr
NY = 14            # y-precision
NZ = NY + 3        # z-precision (substitution z -> y+z+yz moves z^j into y^j z^0, so keep high z-degrees)
def mul(A, B, nz=NZ):
    C = {}
    for (i, j), u in A.items():
        for (k, l), v in B.items():
            if i + k < NY and j + l < nz:
                C[(i+k, j+l)] = C.get((i+k, j+l), 0) + u*v
    return {k: v for k, v in C.items() if v}
def add(A, B, s=1):
    C = dict(A)
    for k, v in B.items(): C[k] = C.get(k, 0) + s*v
    return {k: v for k, v in C.items() if v}
ONE = {(0, 0): Fr(1)}; Y = {(1, 0): Fr(1)}; Z = {(0, 1): Fr(1)}
def power(A, e, nz=NZ):
    R = ONE
    for _ in range(e): R = mul(R, A, nz)
    return R
def compose_sigma(W):   # W(y, y+z+yz)
    sig = add(add(Y, Z), mul(Y, Z))
    out = {}; pw = ONE
    maxj = max([j for (_, j) in W] + [0])
    pows = [ONE]
    for j in range(1, maxj + 1): pows.append(mul(pows[-1], sig))
    for (i, j), c in W.items():
        term = mul({(i, 0): c}, pows[j])
        out = add(out, term)
    return out
# (1) OEIS iteration W <- z + z(W o sigma - W), W0 = 1
W = dict(ONE)
for it in range(NY + NZ + 2):
    W = add(Z, mul(Z, add(compose_sigma(W), W, -1)))
a_oeis = [W.get((n, 2), 0) for n in range(NY)]
data = [0,1,3,9,32,132,623,3314,19628,128126,914005,7074517,59050739]
assert a_oeis[:13] == data, a_oeis
# series helpers in one variable
def inv1(c, n):   # 1/(1+x)^c as list up to n  (c integer >= 0)
    from math import comb
    return [Fr((-1)**k * comb(c + k - 1, k)) if c > 0 else Fr(int(k == 0)) for k in range(n)]
def T_pow(j):   # t^j = (1+y)^(-j)
    return {(k, 0): v for k, v in enumerate(inv1(j, NY)) if v}
def A_pow(j):   # a^j = (1+z)^(-j)
    return {(0, k): v for k, v in enumerate(inv1(j, NZ)) if v}
def Ainv_pow(j):  # (1+z)^j
    from math import comb
    return {(0, k): Fr(comb(j, k)) for k in range(min(j, NZ - 1) + 1)}
# (2) W = sum_{k>=1} (a;t)_k
S = {}; P = dict(ONE)
for k in range(1, NY + NZ + 2):
    P = mul(P, add(ONE, mul(A_pow(1), T_pow(k - 1)), -1))
    S = add(S, P)
assert S == W
# (3) Bala's forms: 1) sum n (t;t)_n ; 2) (1/2) sum n(n+1) t^(n+1) (t;t)_n
f1 = {}; f2 = {}; D = dict(ONE)
for n in range(0, NY + 2):
    f1 = add(f1, {k: n*v for k, v in D.items()})
    f2 = add(f2, {k: Fr(n*(n+1), 2)*v for k, v in mul(D, T_pow(n + 1)).items()})
    D = mul(D, add(ONE, T_pow(n + 1), -1))
assert [f1.get((n, 0), 0) for n in range(NY)] == a_oeis == [f2.get((n, 0), 0) for n in range(NY)]
# (4) Andrews-Jelinek F1 = F3: sum_{n>=0} (a;t)_n = sum_{n>=0} (t/a)^(n+1) (t;t)_n
F3 = {}; D = dict(ONE)
for n in range(0, NY + NZ + 2):
    F3 = add(F3, mul(mul(T_pow(n + 1), Ainv_pow(n + 1)), D))
    D = mul(D, add(ONE, T_pow(n + 1), -1))
assert add(F3, ONE, -1) == W
print('A194530: all checks passed (coefficients y^n z^j, n < %d, j < %d)' % (NY, NZ))
