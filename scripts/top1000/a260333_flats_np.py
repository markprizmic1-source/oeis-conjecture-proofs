"""Vertex denominators of P cap F for all flats F of the k-brook attack arrangement (numpy batch;
every reported vertex is re-verified exactly in integer arithmetic).  P = H^k, H = {|x|,|y|,|x+y|<=1}."""
import sys, itertools
import numpy as np
from math import lcm, comb

def run(k):
    m = 2*k
    def e(i, w):
        v = np.zeros(m, dtype=np.int64)
        for off, c in w: v[2*i+off] += c
        return v
    dirs = [((0, 1),), ((1, 1),), ((0, 1), (1, 1))]
    hyp = np.array([e(i, d) - e(j, d) for i, j in itertools.combinations(range(k), 2) for d in dirs])
    cons = np.array([e(i, d) for i in range(k) for d in dirs])
    rank = lambda A: 0 if len(A) == 0 else np.linalg.matrix_rank(A.astype(float))
    def closure(S):
        A = hyp[sorted(S)] if S else np.zeros((0, m))
        r = rank(A)
        return frozenset(h for h in range(len(hyp)) if rank(np.vstack([A, hyp[h:h+1]])) == r), r
    start, _ = closure(set())
    flats = {start: 0}; frontier = [start]
    while frontier:
        new = []
        for F in frontier:
            for h in range(len(hyp)):
                if h in F: continue
                G, r = closure(set(F) | {h})
                if G not in flats: flats[G] = r; new.append(G)
        frontier = new
    print(f"k={k}: {len(hyp)} hyperplanes, {len(flats)} flats", flush=True)
    D = 1; hist = {}
    nd = len(cons); maxdet = 0; maxerr = 0.0; worstgap = 9.0
    for F, r in flats.items():
        if r == 0: hist[1] = hist.get(1, 0) + 1; continue   # P itself: product of lattice hexagons
        # independent equality rows spanning F's annihilator
        rows = []
        for h in sorted(F):
            if rank(np.array(rows + [hyp[h]])) > len(rows): rows.append(hyp[h])
        E = np.array(rows); need = m - r
        best = 1
        combs = list(itertools.combinations(range(nd), need))
        signs = np.array(list(itertools.product((1, -1), repeat=need)), dtype=float)  # (2^need, need)
        for start_i in range(0, len(combs), 20000):
            chunk = combs[start_i:start_i+20000]
            M = np.array([np.vstack([E, cons[list(c)]]) for c in chunk], dtype=float)
            det = np.linalg.det(M)
            ok = np.abs(det) > 0.5
            if not ok.any(): continue
            M = M[ok]; Mint = np.rint(M).astype(np.int64); dets = np.rint(det[ok]).astype(np.int64)
            inv = np.linalg.inv(M)[:, :, r:]                     # columns acting on the sign part
            V = np.einsum('bij,sj->bsi', inv, signs)              # (B, 2^need, m)
            vals = np.einsum('ci,bsi->bsc', cons.astype(float), V)
            amax = np.abs(vals).max(axis=2)
            feas = amax <= 1 + 1e-9
            maxdet = max(maxdet, int(np.abs(dets).max()))
            maxerr = max(maxerr, float(np.abs(V * dets[:, None, None] - np.rint(V * dets[:, None, None])).max()))
            outside = amax[~feas]
            if outside.size: worstgap = min(worstgap, float(outside.min()) - 1)
            for b, s in zip(*np.nonzero(feas)):
                q = abs(int(dets[b]))
                w = np.rint(V[b, s] * q).astype(np.int64)
                rhs = np.concatenate([np.zeros(r, dtype=np.int64), np.rint(signs[s]).astype(np.int64) * q])
                assert (Mint[b] @ w == rhs).all()
                assert (np.abs(cons @ w) <= q).all()
                g = 0
                for x in w: g = np.gcd(g, int(x))
                g = np.gcd(g, q); best = lcm(best, q // int(g))
        hist[best] = hist.get(best, 0) + 1; D = lcm(D, best)
    print(f"k={k}: lcm of vertex denominators D = {D}; flats by denominator: {hist}", flush=True)
    print(f"exactness margins: max |det| = {maxdet}, max |det*v - round| = {maxerr:.2e}, "
          f"smallest excess over 1 among rejected points = {worstgap:.4f} (>= 1/max|det| = {1/maxdet:.4f})", flush=True)
    assert maxerr < 1e-6 and worstgap > 1/maxdet - 1e-6
    return D

if __name__ == '__main__':
    run(int(sys.argv[1]))
