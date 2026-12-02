import sympy as sp
def triangle(N):
    T = {}
    T[(1,1)] = 1; T[(2,1)] = 1; T[(2,2)] = 2    # T(2,2) = T(2,1) + T(1,1)
    for n in range(3, N+1):
        for k in range(2, n): T[(n,k)] = T[(n-1,k)] + T[(n-1,k-1)]
        T[(n,1)] = T[(n-1,1)] + T[(n,2)]
        T[(n,n)] = T[(n,n-1)] + T[(n-1,n-1)]
    return T
T = triangle(60)
t = open('/home/claude/data/oeisdata/seq/A276/A276472.seq').read()
data = [int(v) for v in ''.join(l[11:].strip() for l in t.splitlines() if l[:2] in ('%S','%T','%U')).split(',') if v]
flat = [T[(n,k)] for n in range(1, 60) for k in range(1, n+1)]
assert flat[:len(data)] == data, (flat[:20], data[:20])
print('triangle reproduces', len(data), 'terms')
x, y = sp.symbols('x y')
P = (1 - 2*y + 2*y**2)/(1 - 3*y + y**2)
R = (1 - x)/(1 - 3*x + x**2)
A = sp.together(((1-y)*P + (1-x)*R - 1)/(1 - x - y))
A = sp.factor(A)
print('A(x,y) =', A)
# check coefficients U(i,j) = T(i+j+1, i+1)
ser = sp.series(sp.series(A, x, 0, 9).removeO(), y, 0, 9).removeO()
poly = sp.Poly(sp.expand(ser), x, y)
for i in range(8):
    for j in range(8 - i):
        assert poly.coeff_monomial(x**i * y**j) == T[(i+j+1, i+1)], (i, j)
print('bivariate g.f. checked on i+j<8')
