# Checks for the A005321 / A289314 / A289315 note (Bala's two continued fractions, general q).
import sympy as sp
from fractions import Fraction as Fr
import sys; sys.path.insert(0, '/home/claude/run/scripts')
from sfrac import sfrac
q, z, Q, R, X = sp.symbols('q z Q R X')
br = lambda T: (T - 1)/(q - 1)
# (1) three-term recurrences for P_n = sum_j c_{n,j} (X)_j, c_{n,j} = (-z)^{n-j} q^{C(n-j,2)} [n choose j]_q [n+s]!/[j+s]!
def residual(s, b, lam):
    S = q**s
    r_up = (-z)*(Q/R)*br(q*Q)/br(q*Q/R)*br(q*Q*S)
    r_left = (-z)*(Q/R)*br(R)/br(q*Q/R)*br(R*S)
    r_down = 1/((-z)*(Q/(q*R))*br(Q)/br(Q/R)*br(Q*S))
    return sp.simplify(sp.together(r_left + (br(R*S) - b) - lam*r_down - r_up))
b0 = br(Q)*(Q*z + 1) + Q*br(q*Q)*z;           l0 = (Q/q)*br(Q)**2*z*(Q*z + 1)
b1 = br(q*Q)*(q*Q*z + Q*z + 1);                l1 = Q*z*br(Q)*br(q*Q)*(Q*z + 1)
print('recurrence, family s=0:', residual(0, b0, l0) == 0, '; family s=1:', residual(1, b1, l1) == 0)
# (2) L(P_n) = 0 for n >= 1 (q-binomial theorem), checked symbolically for n <= 8, both families
def qint(n): return sum(q**i for i in range(n))
def qfac(n): return sp.prod([qint(i) for i in range(1, n+1)])
def qbin(n, j): return sp.cancel(qfac(n)/(qfac(j)*qfac(n-j)))
ok = True
for s in (0, 1):
    for n in range(1, 9):
        val = sum((-z)**(n-j)*q**((n-j)*(n-j-1)//2)*qbin(n, j)*qfac(n+s)/qfac(j+s)*qfac(j+s)*z**(j+s) for j in range(n+1))
        ok &= sp.simplify(val) == 0
print('L(P_n) = 0 for 1 <= n <= 8 (both families):', ok)
# (3) moments: L(X^k) = F_k(z) = sum_m S_q(k,m)[m]! z^m and G_c(x) = sum_k F_k(-1/c) (-c(q-1)x)^k ; check for numeric q, c and the data
def series_G(qv, c, N):
    from fractions import Fraction as F
    tot = [F(0)]*N
    for n in range(N):
        cc = F(1)
        for i in range(1, n+1): cc *= (qv**i - 1)
        ser = [F(1)] + [F(0)]*(N-1)
        for i in range(1, n+1):
            g = [F(-c*(qv**i - 1))**k for k in range(N)]
            new = [F(0)]*N
            for a in range(N):
                if ser[a]:
                    for bb in range(N-a): new[a+bb] += ser[a]*g[bb]
            ser = new
        for k in range(N-n): tot[n+k] += cc*ser[k]
    return tot
data = {2: [1,1,2,10,122,3346,196082,23869210,5939193962,2992674197026],
        3: [1,2,12,264,19632,4606752,3311447232,7202118117504,47151987852663552],
        4: [1,3,36,2052,505764,511718148,2088275673636,34176650317115652]}
N = 24
for qv in (2, 3, 4):
    G = series_G(qv, 1, N)
    a1 = sfrac(G, N-2)
    want1 = [Fr(qv**((k+1)//2 - 1)*(qv**((k+1)//2) - 1)) if k % 2 else Fr((qv**(k//2) - 1)**2) for k in range(1, len(a1)+1)]
    H = [Fr(v, qv - 1) for v in G[1:]]                     # (G-1)/x divided by (q-1)
    a2 = sfrac(H, N-3)
    want2 = [Fr(qv**((k+1)//2)*(qv**((k+1)//2) - 1)) if k % 2 else Fr((qv**(k//2 + 1) - 1)*(qv**(k//2) - 1)) for k in range(1, len(a2)+1)]
    print('q=%d: g.f. matches data: %s; first CF (%d levels): %s; second CF (%d levels): %s' %
          (qv, [int(v) for v in G[:len(data[qv])]] == data[qv], len(a1), a1 == want1, len(a2), a2 == want2))
# general c (family A) for q = 3, c = 2/7: alpha_{2n-1} = q^{n-1}(q^n-1), alpha_{2n} = (q^n-1)(q^n-c)
cv = Fr(2, 7); G = series_G(3, cv, 20); a = sfrac(G, 18)
print('family A, q=3, c=2/7:', a == [Fr(3**((k+1)//2 - 1)*(3**((k+1)//2) - 1)) if k % 2 else (3**(k//2) - 1)*(3**(k//2) - cv) for k in range(1, len(a)+1)])
