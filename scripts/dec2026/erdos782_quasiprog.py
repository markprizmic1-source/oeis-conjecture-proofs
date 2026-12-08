"""Longest quasi-progressions of squares (Erdos #782(i)).

For each tolerance C <= CMAX, find the longest x_1 < ... < x_k, x_i = n_i^2 with n_i <= N,
such that all consecutive gaps lie in a window [d, d+C].  Depth-first search over chains,
tracking the min and max gap.  Usage: python3 erdos782_quasiprog.py [N] [CMAX]
"""
import math, sys

def longest(N, CMAX):
    best = {}
    for n1 in range(N):
        for n2 in range(n1 + 1, N):
            g = n2 * n2 - n1 * n1
            if g > 4 * N:
                break
            stack = [(n2, g, g, [n1, n2])]
            while stack:
                n, lo, hi, ch = stack.pop()
                w = hi - lo
                if len(ch) > best.get(w, (0,))[0]:
                    best[w] = (len(ch), ch[:])
                a, b = max(hi - CMAX, 1), lo + CMAX
                for m in range(math.isqrt(n * n + a - 1) + 1, math.isqrt(n * n + b) + 1):
                    gg = m * m - n * n
                    nlo, nhi = min(lo, gg), max(hi, gg)
                    if nhi - nlo <= CMAX:
                        stack.append((m, nlo, nhi, ch + [m]))
    return best

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
    CMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    best = longest(N, CMAX)
    cur = (0, None)
    for C in range(CMAX + 1):
        if C in best and best[C][0] > cur[0]:
            cur = best[C]
        print(C, cur[0], [x * x for x in cur[1]])
