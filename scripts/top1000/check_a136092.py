# A136092 (moments of tr in USp(6), even part): proof of Weiner's recurrence and sum formula.
import sympy as sp
from math import factorial
t, n, j = sp.symbols('t n j'); I0, I1 = sp.symbols('I0 I1')
data = [1,1,3,15,104,909,9449,112398,1489410,21562086,336086022,5577242292,97671172836,1792348213025,34268124834495,679376016769260,13911118850603610,293220749128031010]
ok = True
# (0) brute-force walks in chamber x>=y>=z>=0 with steps +-e_i (OMA's definition), lengths <= 12
from collections import Counter
cur = Counter({(0, 0, 0): 1}); walks = [1]
for m in range(1, 13):
    nxt = Counter()
    for (x, y, z), c in cur.items():
        for d in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):
            p = (x+d[0], y+d[1], z+d[2])
            if p[0] >= p[1] >= p[2] >= 0: nxt[p] += c
    cur = nxt; walks.append(cur[(0, 0, 0)])
ok &= walks[0::2] == data[:7] and all(w == 0 for w in walks[1::2])
# (1) e.g.f. = det[I_{|a-b|}(2t) - I_{a+b}(2t)]_{a,b=1..3}; I_n(2t) reduced to I0, I1
Ib = {0: I0, 1: I1}
for k in range(1, 8): Ib[k+1] = sp.expand(Ib[k-1] - sp.Rational(k)/t*Ib[k])
det = sp.expand(sp.Matrix(3, 3, lambda a, b: Ib[abs(a-b)] - Ib[a+b+2]).det())
def Iser(k, N): return sum(t**(2*i+k)/(sp.factorial(i)*sp.factorial(i+k)) for i in range(N))
ser = sp.series(det.subs({I0: Iser(0, 22), I1: Iser(1, 22)}), t, 0, 26).removeO()
ok &= [sp.factorial(2*m)*ser.coeff(t, 2*m) for m in range(13)] == data[:13]
# (2) ODE equivalent to Weiner's recurrence, applied to det with D t=1, D I0=2 I1, D I1 = 2 I0 - I1/t
D = lambda e: sp.expand(sp.diff(e, t) + sp.diff(e, I0)*2*I1 + sp.diff(e, I1)*(2*I0 - I1/t))
th = lambda e: sp.expand(t/2*D(e))
x6 = sp.expand(th(det) + 6*det); x5 = sp.expand(th(x6) + 5*x6); x3 = sp.expand(th(x5) + 3*x5)
y1 = sp.expand(th(det) + det); y2 = sp.expand(th(y1) + y1)
ok &= sp.simplify(sp.together(th(x3) - 2*t**2*(5*y2 + 22*y1 + 15*det) + 9*t**4*det)) == 0
# (3) Zeilberger certificate for Weiner's sum: order-3 recurrence R_Z with polynomial certificate x(j)
def ratio(i):  # F(n-i,j)/T(j), T(j) = 180 (2n)!(2j+2)!/(j!(j+1)!(j+2)!(j+4)!(n-j+1)!(n-j+3)!)
    return (2*(n-i) - 3*j + 2)*sp.prod([(n-j+1-k)*(n-j+3-k) for k in range(i)])/sp.prod([2*n-k for k in range(2*i)])
cZ = [(n+2)*(n+3)*(n+4)*(n+5)*(n+6), -2*(n+2)*(n+4)*(2*n-1)*(11*n**2+48*n+25),
      4*(n-1)*(2*n-3)*(2*n-1)*(19*n**2+78*n+68), -72*(n-2)*(n-1)*(2*n-5)*(2*n-3)*(2*n-1)]
P = sum(cZ[i]*ratio(i) for i in range(4))
xj = 9*j**4 - 36*j**3*n - 42*j**3 + 44*j**2*n**2 + 80*j**2*n + 2*j**2 - 16*j*n**3 + 6*j*n**2 + 180*j*n + 178*j - 32*n**3 - 168*n**2 - 268*n - 147
a_ = 2*(2*j+3)*(n-j+1)*(n-j+3); b_ = lambda jj: (jj+1)*(jj+3)*(jj+5)
# Gosper equation a(j) x(j+1) - b(j-1) x(j) = n * P(j), P(j) = sum_i cZ_i F(n-i,j)/T(j)
ok &= sp.simplify(sp.together(a_*xj.subs(j, j+1) - b_(j-1)*xj - n*P)) == 0
# (4) every solution of Weiner's R_W satisfies R_Z
A, A1, A2, A3 = sp.symbols('A A1 A2 A3')
RW = lambda m, u, v, w: (m+3)*(m+5)*(m+6)*u - 4*(2*m-1)*(5*m**2+22*m+15)*v + 36*(m-1)*(2*m-1)*(2*m-3)*w
an = sp.solve(RW(n, A, A1, A2), A)[0]; an1 = sp.solve(RW(n-1, A1, A2, A3), A1)[0]
ok &= sp.simplify(sp.together((cZ[0]*an + cZ[1]*A1 + cZ[2]*A2 + cZ[3]*A3).subs(A1, an1))) == 0
# (5) Weiner's sum = data
W = lambda m: sum(sp.Rational(180*factorial(2*m)*factorial(2*i+2)*(2*m-3*i+2), factorial(i)*factorial(i+1)*factorial(i+2)*factorial(i+4)*factorial(m-i+1)*factorial(m-i+3)) for i in range(m+2))
ok &= [W(m) for m in range(len(data))] == data
print('A136092 checks:', ok)
