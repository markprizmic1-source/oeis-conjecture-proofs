# Checks for the A341920 note (exact arithmetic).
from fractions import Fraction as Fr
from math import factorial as F, comb
import sympy as sp
N = 40
def mul(a, b):
    c = [Fr(0)]*N
    for i, u in enumerate(a):
        if u:
            for j in range(N-i):
                if b[j]: c[i+j] += u*b[j]
    return c
def inv(a):
    b = [Fr(0)]*N; b[0] = 1/Fr(a[0])
    for n in range(1, N): b[n] = -sum(a[k]*b[n-k] for k in range(1, n+1))/a[0]
    return b
# Tutte's census formula (A341856) for column m, and the A341917 closed form for m = 2
def T(n, m):
    if m == 0: return Fr(2*F(4*n+1), F(3*n+2)*F(n+1))
    s = sum(Fr(F(4*n+3*m-j+1)*(m+j+2)*(m-3*j), F(j)*F(j+1)*F(m-j)*F(m-j+2)*F(n-j-1)) for j in range(0, min(m, n-1)+1))
    return Fr(3*F(m+2)*F(m-1), F(3*n+3*m+3))*s
print('A341917 formula = Tutte census column m=2 (n<80):', all(T(n, 2) == Fr(60*(13*n+9)*F(4*n+5), F(3*n+9)*F(n-1)) for n in range(1, 80)))
g = [T(n, 0) for n in range(N)]
B2 = [Fr(0)] + [T(n, 2) for n in range(1, N)]
X = mul([Fr(0), Fr(1)] + [Fr(0)]*(N-2), mul(g, g))          # X = x g(x)^2
target = mul(B2, inv(mul(g, mul(g, g))))                       # B2 / g^3
r, rem, Xp = [Fr(0)]*N, target[:], [Fr(1)] + [Fr(0)]*(N-1)
for k in range(N):
    r[k] = rem[k]/Xp[k]
    rem = [a - r[k]*b for a, b in zip(rem, Xp)]
    Xp = mul(Xp, X)
bala = [Fr(5*(5*n-3)*comb(3*n, n), (n+1)*(2*n+1)*(2*n+3)) for n in range(N)]
data = [1,5,20,85,385,1836,9120,46805,246675,1328925,7292688,40652780]
print('substitution R2(xg^2) = B2/g^3 gives the A341920 data:', [int(v) for v in r[1:13]] == data)
print('Bala closed form = R2 coefficients, 1 <= n <', N, ':', r[1:] == bala[1:])
# the three Lagrange-inversion simplifications, symbolically (valid for n >= 4; small n checked numerically above)
n = sp.symbols('n', integer=True, positive=True)
b = sp.binomial
e1 = b(4*n+3, n) - 6*b(4*n+2, n-1) + 8*b(4*n+1, n-2)
e2 = b(4*n+8, n-1) - 6*b(4*n+7, n-2) + 4*b(4*n+6, n-3) + 16*b(4*n+5, n-4)
e3 = b(3*n+2, n-1) - 3*b(3*n+1, n-2) - 5*b(3*n, n-3) + 15*b(3*n-1, n-4)
print('g coefficients:', sp.simplify(sp.combsimp(e1/(2*sp.factorial(4*n+1)/(sp.factorial(3*n+2)*sp.factorial(n+1)))))==1)
print('B2 coefficients:', sp.simplify(sp.combsimp(e2/(60*(13*n+9)*sp.factorial(4*n+5)/(sp.factorial(3*n+9)*sp.factorial(n-1)))))==1)
print('R2 coefficients:', sp.simplify(sp.combsimp(e3/(5*(5*n-3)*b(3*n, n)/((n+1)*(2*n+1)*(2*n+3)))))==1)
for nv in range(1, 8):
    assert e1.subs(n, nv) == 2*F(4*nv+1)//(F(3*nv+2)*F(nv+1))
    assert e2.subs(n, nv) == T(nv, 2)
    assert e3.subs(n, nv) == bala[nv]
print('small n (1..7) checked directly: True')
