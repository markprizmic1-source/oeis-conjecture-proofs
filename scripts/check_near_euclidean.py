"""Numerical checks for paper/near_euclidean_colorings.tex (lemmas on multipliers). Needs numpy, mpmath.
These test the stated constants on samples; they are not part of any proof."""
import mpmath as mp, numpy as np
mp.mp.dps = 20
rng = np.random.default_rng(1)

# Mehler-Dirichlet kernels: sphere and hyperbolic plane
a = mp.mpf('0.7')
c = mp.sqrt(2)/mp.pi
end = mp.pi/2 - mp.mpf(10)**-6
for n in (0, 1, 5, 12):
    v = mp.quad(lambda u: c*a*mp.cos(u)*mp.cos((n+.5)*a*mp.sin(u))/mp.sqrt(mp.cos(a*mp.sin(u))-mp.cos(a)), [0, mp.pi/4, end])
    assert abs(v - mp.legendre(n, mp.cos(a))) < 1e-5
for lam in (0, 1.3, 7):
    v = mp.quad(lambda u: c*a*mp.cos(u)*mp.cos(lam*a*mp.sin(u))/mp.sqrt(mp.cosh(a)-mp.cosh(a*mp.sin(u))), [0, mp.pi/4, end])
    assert abs(v - mp.re(mp.legenp(-.5+1j*lam, 0, mp.cosh(a), type=3))) < 1e-5

w = 0
for _ in range(400):
    b = rng.uniform(.01, 1); x = b*(1-10**rng.uniform(-4, 0)*.999); n = int(10**rng.uniform(0, 3))
    w = max(w, abs(mp.legendre(n, mp.cos(x))-mp.legendre(n, mp.cos(b)))/mp.sqrt(1-x/b))
print('sphere lemma, largest ratio (bound 3):', mp.nstr(w, 5)); assert w <= 3
w = 0
for _ in range(300):
    b = rng.uniform(.05, 1); x = b*(1-10**rng.uniform(-4, 0)*.999); l = 10**rng.uniform(-1, 2)
    f = lambda s: mp.re(mp.legenp(-.5+1j*l, 0, mp.cosh(s), type=3))
    w = max(w, abs(f(x)-f(b))/(2*mp.sqrt(1-x/b)+b*b/6))
print('hyperbolic lemma, largest ratio (bound 1):', mp.nstr(w, 5)); assert w <= 1

# Regular 2k-gon norms: sup over frequencies of |nu^ - sigma^|
th = np.linspace(0, 2*np.pi, 200001)[:-1]
U = np.stack([np.cos(th), np.sin(th)], 1)
for k in (6, 12, 24, 48):
    ang = np.arange(2*k)*np.pi/k
    N = (U @ np.stack([np.cos(ang), np.sin(ang)])).max(1)
    P = U/N[:, None]; best = 0
    for e in np.linspace(0, np.pi/k, 5):
        x = P @ np.array([np.cos(e), np.sin(e)])
        for t in np.concatenate([np.linspace(0, 60, 61), np.geomspace(60, 3000, 60)]):
            best = max(best, abs(np.exp(1j*t*x).mean() - float(mp.besselj(0, t))))
    print(f'{2*k}-gon norm: distortion {1-N.min():.5f}, sup multiplier difference {best:.4f}')
