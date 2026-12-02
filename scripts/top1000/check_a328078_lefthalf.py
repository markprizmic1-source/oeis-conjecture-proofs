"""A328078 (Conant gasket): the left half of the dissection at generation n is the image of the whole
dissection at generation n-1 under phi(x, y) = (y/2, x).  Exact check on the dyadic grid for n <= 18,
plus the region counts a(n) = 1 + (number of drawn segments) against the entry's data."""
from conant_sim import simulate
import numpy as np
data = [1,2,3,5,9,15,27,48,91,169,325,618,1201,2319,4527,8804,17227,33649,65929]
G = 18
for n in range(2, G + 1):
    c1, V1, H1, N1, _ = simulate(n)          # generation n, grid N1
    c0, V0, H0, N0, _ = simulate(n - 1)      # generation n-1, grid N0
    # put both on a common grid of size N = max(N1, 2*N0)
    N = max(N1, 2 * N0)
    def edges(V, H, Nk, scale):
        E = set()
        for X, arr in V.items():
            for Y in np.nonzero(arr)[0]:
                E.add(('v', X * scale, Y * scale, (Y + 1) * scale))
        for Y, arr in H.items():
            for X in np.nonzero(arr)[0]:
                E.add(('h', Y * scale, X * scale, (X + 1) * scale))
        return E
    def refine(E, s):   # split edges into unit edges of the common grid
        out = set()
        for t, c, a, b in E:
            for u in range(a, b): out.add((t, c, u))
        return out
    E1 = refine(edges(V1, H1, N1, N // N1), 1)
    left = {e for e in E1 if (e[0] == 'v' and e[1] < N // 2) or (e[0] == 'h' and e[2] < N // 2)}
    E0 = refine(edges(V0, H0, N0, N // N0), 1)
    # phi: vertical edge at x', y'-cell u  -> horizontal edge at y = x', x-cells of [u/2, (u+1)/2]
    img = set()
    for t, c, u in E0:
        if t == 'v':   # vertical line x'=c (in units of N), cell u in y'
            # maps to horizontal line at height c, x-range [u/2, (u+1)/2] -> needs grid N: cell u/2 if u even...
            img.add(('h2', c, u))
        else:
            img.add(('v2', c, u))
    left2 = set()
    for t, c, u in left:
        if t == 'h':   # horizontal at y=c, x-cell u in [0, N/2): corresponds to y'-cells 2u, 2u+1 of a vertical line x'=c
            left2.add(('h2', c, 2 * u)); left2.add(('h2', c, 2 * u + 1))
        else:          # vertical at x=c < N/2 (x = y'/2 -> y' = 2c), y-cell u -> horizontal y'=2c, x'-cell u
            left2.add(('v2', 2 * c, u))
    assert left2 == img, n
    assert c1[n] == data[n]
print("left half at generation n = phi(whole at generation n-1) for 2 <= n <= 18; counts match A328078")
