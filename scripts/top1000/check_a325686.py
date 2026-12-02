# A325686: ordered triples of distinct positive integers x+y+z=n with x+y!=z and x!=y+z.
import sympy as sp
x = sp.symbols('x')
def brute(n):
    c = 0
    for a in range(1, n):
        for b in range(1, n - a):
            z = n - a - b
            if len({a, b, z}) == 3 and a + b != z and a != b + z: c += 1
    return c
def closed(n):
    p3 = ((n - 3)**2 + 6)//12 if n >= 3 else 0          # partitions of n-3 into exactly 3 parts = round((n-3)^2/12)
    e = (n//2 - 1 - (1 if n % 4 == 0 else 0)) if n % 2 == 0 and n >= 4 else 0
    return 6*p3 - 2*e
data = [0,0,0,0,0,0,2,6,8,18,16,30,34,48,48,72,72,96,98,126,128,162,160,198,202,240,240,288,288,336,338,390,392,450,448,510,514,576,576,648,648,720,722,798,800,882,880,966,970,1056,1056,1152,1152,1248,1250,1350,1352]
ok = all(brute(n) == data[n] == closed(n) for n in range(len(data)))
ok &= all(brute(n) == closed(n) for n in range(len(data), 200))
# g.f.: sum of the two pieces, computed exactly as rational functions
P3 = x**3/((1 - x)*(1 - x**2)*(1 - x**3))           # sum_m p(m, exactly 3 parts) x^m
G1 = 6*x**3*P3                                      # 6 * p(n-3, exactly 3)
# E(n) for even n>=4: n/2-1-[4|n]; with n=2m: m-1-[m even], m>=2
m = sp.symbols('m')
G2 = sum((mm - 1 - (1 if mm % 2 == 0 else 0))*x**(2*mm) for mm in range(2, 3))  # placeholder, replaced below
Em = x**4*(1/(1 - x**2)**2) - x**4*(1/(1 - x**4))   # sum_{m>=2} (m-1) x^{2m} - sum_{m>=2, m even} x^{2m}
G = sp.together(G1 - 2*Em)
barker = 2*x**6*(1 + 3*x + 3*x**2 + 5*x**3)/((1 - x)**3*(1 + x)**2*(1 + x**2)*(1 + x + x**2))
ok &= sp.simplify(G - barker) == 0
num = sp.Poly(sp.numer(sp.together(barker)), x).all_coeffs()[::-1]
den = sp.Poly(sp.denom(sp.together(barker)), x).all_coeffs()[::-1]
c = []
for n in range(400):  # power-series division, den[0] = +-1
    v = (num[n] if n < len(num) else 0) - sum(den[i]*c[n-i] for i in range(1, min(n, len(den)-1)+1))
    c.append(v // den[0])
ok &= all(c[n] == closed(n) for n in range(400))
print('A325686 checks:', ok)
