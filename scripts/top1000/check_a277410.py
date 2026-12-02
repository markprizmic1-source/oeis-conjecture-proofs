# A277410: Hanna's column-g.f. conjecture.  A(x,y) = sum T(n,k) y^k x^n/n!.
import sympy as sp
from fractions import Fraction as Fr
from math import factorial, comb
from itertools import product as iprod
x, y, t = sp.symbols('x y t')
N = 14
# --- (1) Hanna's iteration A <- x + G(yA + (1-y)x), truncated at x^N, exact rationals ---
def mul(a, b):
    c = {}
    for (i, j), u in a.items():
        for (k, l), v in b.items():
            if i + k <= N:
                c[(i+k, j+l)] = c.get((i+k, j+l), 0) + u*v
    return {k: v for k, v in c.items() if v != 0}
def add(a, b):
    c = dict(a)
    for k, v in b.items(): c[k] = c.get(k, 0) + v
    return {k: v for k, v in c.items() if v != 0}
A = {(1, 0): Fr(1)}
for it in range(N):
    G = {(i+1, j): v/(i+1) for (i, j), v in A.items() if i + 1 <= N}
    z = add(mul({(0, 1): Fr(1)}, A), {(1, 0): Fr(1), (1, 1): Fr(-1)})   # yA + (1-y)x
    res, zp = {}, {(0, 0): Fr(1)}
    for i in range(0, N+1):
        gi = {(0, j): v for (ii, j), v in G.items() if ii == i}
        if gi: res = add(res, mul(gi, zp))
        zp = mul(zp, z)
    A = add({(1, 0): Fr(1)}, res)
T = lambda n, k: A.get((n, k), 0)*factorial(n)
data = [1,1,0,1,3,0,1,13,15,0,1,38,165,105,0,1,94,1033,2310,945,0,1,213,4953,26229,36330,10395,0]
ok = [T(n, k) for n in range(1, 8) for k in range(n)] == data
# --- (2) recursion from Lagrange inversion: A_k = G_k + R_k, R_k = sum_{n>=2} D^{n-1}[ [y^{k-n+1}] G^n ]/n! ---
K = 5
Ak, Gk = [sp.exp(x) - 1], [sp.exp(x) - 1 - x]
for k in range(1, K+1):
    R = 0
    for n in range(2, k+2):
        s = 0
        for js in iprod(range(k-n+2), repeat=n):
            if sum(js) == k-n+1:
                s += sp.prod([Gk[j] for j in js])
        R += sp.diff(sp.expand(s), x, n-1)/sp.factorial(n)
    R = sp.expand(R)
    a = sp.expand(sp.exp(x)*(R.subs(x, 0) + sp.integrate(sp.expand(sp.exp(-t)*sp.diff(R, x).subs(x, t)), (t, 0, x))))
    Ak.append(a); Gk.append(sp.expand(sp.integrate(a.subs(x, t), (t, 0, x))))
def profile(expr):
    prof = {}
    for term in sp.Add.make_args(sp.expand(sp.powsimp(expr))):
        c, rest = term.as_independent(x)
        L, d = 0, 0
        for f in sp.Mul.make_args(rest):
            if f.func == sp.exp: L += sp.simplify(f.args[0]/x)
            elif f == x: d += 1
            elif f.is_Pow and f.base == x: d += int(f.exp)
        prof[L] = max(prof.get(L, 0), d)
    return prof
for k in range(K+1):
    pr = profile(Ak[k])
    ok &= set(pr) == set(range(k+2)) and pr[0] == 0 and all(pr[l] <= 2*(k+1-l) for l in range(1, k+2))
    ok &= sp.expand(Ak[k]).subs(sp.exp(x), 0).subs(x, 0) == -1          # c_k = -1
    ser = sp.series(Ak[k], x, 0, N+1).removeO()
    ok &= all(sp.factorial(n)*ser.coeff(x, n) == T(n, k) for n in range(1, N+1))
# --- (3) column o.g.f. * denominator is a polynomial of degree (k+1)^2 with x^(k+2) | it (k>=1) ---
def Tclosed(k, n):  # n! [x^n] of the exponential polynomial A_k (valid n>=1)
    tot = 0
    for term in sp.Add.make_args(sp.expand(sp.powsimp(Ak[k]))):
        c, rest = term.as_independent(x)
        L, d = 0, 0
        for f in sp.Mul.make_args(rest):
            if f.func == sp.exp: L += sp.simplify(f.args[0]/x)
            elif f == x: d += 1
            elif f.is_Pow and f.base == x: d += int(f.exp)
        if L == 0:
            tot += c*(1 if (d == n) else 0)*factorial(n) if d == n else 0
        else:
            tot += c*(sp.ff(n, d) if n >= d else 0)*sp.Integer(L)**(n-d)
    return tot
A059332 = lambda m: sp.prod([factorial(i)*factorial(i+1) for i in range(m)])
Pk = {1: 3*x - 2*x**2, 2: 15*x - 45*x**2 - 2*x**3 + 106*x**4 - 92*x**5 + 24*x**6,
      3: 105*x - 840*x**2 + 504*x**3 + 16321*x**4 - 75880*x**5 + 154483*x**6 - 152077*x**7 + 39208*x**8 + 59000*x**9 - 60336*x**10 + 23328*x**11 - 3456*x**12}
for k in range(0, 5):
    M = (k+1)**2 + 12
    col = sum(Tclosed(k, n)*x**n for n in range(1, M+1))
    den = sp.expand(sp.prod([(1 - (j+1)*x)**(2*(k-j)+1) for j in range(k+1)]))
    num = sp.expand(col*den)
    num = sum(num.coeff(x, i)*x**i for i in range(M+1))
    ok &= sp.degree(num, x) == (k+1)**2 and all(num.coeff(x, i) == 0 for i in range(0, k+2 if k else 1))
    P = sp.expand(sp.cancel(num/x**(k+1)))
    ok &= sp.degree(P, x) == k*(k+1) and P.coeff(x, k*(k+1)) == (-1)**k*A059332(k+1)
    if k in Pk: ok &= sp.expand(P - Pk[k]) == 0
print('A277410 checks:', ok)
