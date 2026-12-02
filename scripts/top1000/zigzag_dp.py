"""Independent check: P-Eulerian polynomial of the naturally labelled zig-zag poset Z_N
(p1 < p2 > p3 < p4 > ...), by dynamic programming over order ideals (no P-partition theory).
Labels: minimal elements (odd positions) get 1..ceil(N/2) left to right, maximal ones the rest."""
from functools import lru_cache
def W_dp(N):
    lower = [[] for _ in range(N)]           # lower covers of each element
    for i in range(N - 1):
        if i % 2 == 0: lower[i + 1].append(i)    # p_{i+1} < p_{i+2} (0-based i < i+1 when i even)
        else: lower[i].append(i + 1)             # p_{i+1} > p_{i+2}
    order = [i for i in range(N) if i % 2 == 0] + [i for i in range(N) if i % 2 == 1]
    lab = [0] * N
    for r, e in enumerate(order): lab[e] = r + 1
    full = (1 << N) - 1
    @lru_cache(maxsize=None)
    def go(ideal, last):
        if ideal == full: return (1,)
        res = {}
        for e in range(N):
            if not (ideal >> e) & 1 and all((ideal >> f) & 1 for f in lower[e]):
                d = 1 if last and lab[last - 1] > lab[e] else 0
                sub = go(ideal | (1 << e), e + 1)
                for k, c in enumerate(sub): res[k + d] = res.get(k + d, 0) + c
        return tuple(res.get(k, 0) for k in range(max(res) + 1))
    return list(go(0, 0))
if __name__ == '__main__':
    import sys
    exec(open('check_a205497_family.py').read().split("# palindromicity")[0])
    for N in range(1, 23):
        Wd = W_dp(N)
        Wt = [T(N, k) for k in range(len(Wd))]
        assert Wd == Wt, (N, Wd, Wt)
    print("ideal-DP linear-extension count = Stanley/transfer-matrix T(N,k) for all N <= 22")
    print("T(19,3) =", T(19, 3), " T(22,6) =", T(22, 6))
