"""Simulate Jim Conant's basket-weave dissection (A328078).  Integer grid N = 2^J."""
import sys
import numpy as np
def simulate(G, record=False):
    J = (G + 1) // 2
    N = 2 ** J
    vert = {}   # X -> bool array over unit edges in y
    hor = {}    # Y -> bool array over unit edges in x
    counts = [1]; segs_total = 0; hist = []
    for g in range(1, G + 1):
        if g % 2 == 1:
            j = (g + 1) // 2; step = N >> j
            for X in range(step, N, 2 * step):
                cross = [Y for Y, arr in hor.items() if arr[X - 1]]
                ys = [0] + sorted(cross) + [N]
                arr = np.zeros(N, dtype=bool); nseg = 0
                for t in range(0, len(ys) - 1, 2):
                    arr[ys[t]:ys[t + 1]] = True; nseg += 1
                vert[X] = arr; segs_total += nseg
                if record: hist.append((g, X, len(cross)))
        else:
            j = g // 2; step = N >> j
            for Y in range(step, N, 2 * step):
                cross = [X for X, arr in vert.items() if arr[Y - 1]]
                xs = [0] + sorted(cross) + [N]
                arr = np.zeros(N, dtype=bool); nseg = 0
                for t in range(0, len(xs) - 1, 2):
                    arr[xs[t]:xs[t + 1]] = True; nseg += 1
                hor[Y] = arr; segs_total += nseg
                if record: hist.append((g, Y, len(cross)))
        counts.append(1 + segs_total)
    return counts, vert, hor, N, hist
if __name__ == '__main__':
    G = int(sys.argv[1])
    c, *_ = simulate(G)
    data = [1,2,3,5,9,15,27,48,91,169,325,618,1201,2319,4527,8804,17227,33649,65929,129046,252997,495779,972339,1906520,3739775,7335029,14389629,28227578]
    print(c)
    print(all(a == b for a, b in zip(c, data)), len(c))
