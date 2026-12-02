# Checks for the A001250 note (Gladkovskii's continued fraction).
from fractions import Fraction as Fr
import sys; sys.path.insert(0, '/home/claude/run/scripts')
from sfrac import jfrac
from math import comb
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
one = [Fr(1)] + [Fr(0)]*(N-1)
def lin(c0, c1): v = [Fr(0)]*N; v[0] = Fr(c0); v[1] = Fr(c1); return v
# zigzag numbers E_n (A000111) via the Seidel-Entringer triangle
def zigzag(n):
    E = [1]; row = [1]
    for m in range(1, n+1):
        new = [0]
        for k in range(m): new.append(new[-1] + row[m-1-k])
        row = new; E.append(row[-1])
    return E
E = zigzag(N+2)
a = [1] + [1] + [2*E[n] for n in range(2, N+2)]       # A001250
print('A001250 data:', a[:14] == [1,1,2,4,10,32,122,544,2770,15872,101042,707584,5405530,44736512])
# Gladkovskii's T(k) with Q(k+1) read as T(k+1), truncated deep enough
T = one[:]
for k in range(N, -1, -1):
    u = [Fr(0)]*N; u[2] = Fr((k+1)*(k+2))
    v = mul(lin(2, -2*(k+1)), lin(1, -(k+2)))
    den = [p - r for p, r in zip(u, mul(v, inv(T)))]
    T = [p - r for p, r in zip(one, mul(u, inv(den)))]
G = [2*c for c in mul(T, inv(lin(1, -1)))]; G[0] -= 1
print('2T(0)/(1-x) - 1 = sum a(n+1) x^n (%d terms):' % N, G == [Fr(c) for c in a[1:N+1]])
print('2T(0)/(1-x) - 1 = sum a(n) x^n as printed?', G[:5] == [Fr(c) for c in a[:5]])
b, l = jfrac(E[1:N+1], N//2 - 1)
print('J-fraction of sum E_{n+1} x^n: b_n = n+1, lambda_n = n(n+1)/2 (%d levels):' % len(b),
      b == [n+1 for n in range(len(b))] and l == [Fr(n*(n+1), 2) for n in range(1, len(l)+1)])
# e.g.f. check: sum E_{n+1} z^n/n! = 1/(1 - sin z)
import sympy as sp
z = sp.symbols('z')
ser = sp.series(1/(1 - sp.sin(z)), z, 0, 25).removeO()
print('e.g.f. 1/(1 - sin z):', all(sp.factorial(n)*ser.coeff(z, n) == E[n+1] for n in range(25)))
# Meixner-Pollaczek (lambda=1, phi=pi/4) weight, reflected: w(x) = e^{pi x/2} x/sinh(pi x); moments = E_{n+1}
import mpmath as mp
mp.mp.dps = 30
w = lambda x: mp.e**(mp.pi*x/2)*(x/mp.sinh(mp.pi*x) if x != 0 else 1/mp.pi)
m0 = mp.quad(w, [-mp.inf, 0, mp.inf])
print('weight moments m_n/m_0 = E_{n+1} (n<10):', all(abs(mp.quad(lambda x: x**n*w(x), [-mp.inf, 0, mp.inf])/m0 - E[n+1]) < 1e-15*E[n+1] for n in range(10)))
