# Gap conjectures a(n) - a(n-1) in S for positions of a letter t in the {u->2}-transform y of the Fibonacci word
# F = A003849 (fixed point of 0->01, 1->0); the transform replaces occurrences of u greedily from left to right.
#
# Rigorous finite check.  Call q a synchronizing position of a factor v of F if no occurrence of u in v starts in
# [q-|u|+1, q-1] (no occurrence straddles q).  Any left-to-right greedy parse, started anywhere before q, arrives at q
# exactly, so between two synchronizing positions of v the parse of v equals the true parse of F.  Every factor of F of
# length W (computed exactly by closing under the W-block substitution) is parsed between its first and last
# synchronizing positions; every gap of y lies inside such a stretch once W exceeds the gap length times |u| plus
# twice the maximal distance between synchronizing positions (both checked below).  The initial part of y is
# computed directly from the start of F.
import json, sys
sys.path.insert(0, '/home/claude/run/scripts')
from kimberling_batch import data
from run_halving_limits import factors_closure

S = {'0': '01', '1': '0'}

def fib(n):
    w = '0'
    while len(w) < n: w = ''.join(S[c] for c in w)
    return w[:n]

def greedy(v, u, i0=0, i1=None):
    i1 = len(v) if i1 is None else i1
    out = []; i = i0
    while i < i1:
        if v.startswith(u, i) and i + len(u) <= i1: out.append('2'); i += len(u)
        else: out.append(v[i]); i += 1
    return ''.join(out)

def syncs(v, u):
    occ = [i for i in range(len(v) - len(u) + 1) if v.startswith(u, i)]
    bad = set()
    for o in occ:
        for q in range(o + 1, o + len(u)): bad.add(q)
    # positions too close to the ends cannot be certified (an occurrence may cross the edge)
    return [q for q in range(len(u), len(v) - len(u) + 1) if q not in bad]

def gaps_of(y, t):
    p = [i for i, c in enumerate(y) if c == t]
    return {p[i + 1] - p[i] for i in range(len(p) - 1)}

def main():
    rows = [('A285678', 'A285677', '0010', '0', {2, 3, 4, 5}), ('A285681', 'A285680', '1010', '0', {1, 2}),
            ('A285682', 'A285680', '1010', '1', {5, 7})]
    out = {}
    F = fib(1 << 20)
    for a, B, u, t, claim in rows:
        y = greedy(F, u)
        assert [int(c) for c in y[:len(data(B))]] == data(B), (a, 'base mismatch')
        pos = [i + 1 for i, c in enumerate(y) if c == t]
        assert pos[:len(data(a))] == data(a), (a, 'positions mismatch')
        # (1) a priori bound: every trusted stretch of every factor of length W1 contains a t, so the F-span of any
        #     gap of y is at most W1 (a longer gap would contain the trusted stretch of the factor starting after it).
        W1 = 80
        facs1 = factors_closure(S, '0', W1); assert len(facs1) == W1 + 1      # Sturmian complexity n+1
        maxsync = 0
        for v in facs1:
            q = syncs(v, u)
            maxsync = max(maxsync, max(q[i + 1] - q[i] for i in range(len(q) - 1)), q[0], len(v) - q[-1])
            assert t in greedy(v, u, q[0], q[-1]), (a, 'trusted stretch without t')
        # (2) every gap lies in the trusted stretch of some factor of length W2 >= W1 + 2*maxsync + 2|u|
        W = W1 + 2 * maxsync + 2 * len(u) + 10
        facs = factors_closure(S, '0', W); assert len(facs) == W + 1
        G = set()
        for v in facs:
            q = syncs(v, u)
            maxsync = max(maxsync, max(q[i + 1] - q[i] for i in range(len(q) - 1)), q[0], len(v) - q[-1])
            G |= gaps_of(greedy(v, u, q[0], q[-1]), t)
        assert W >= W1 + 2 * maxsync + 2 * len(u), (a, 'window too short')
        G0 = gaps_of(y[:4000], t)   # start of y (no left context); covers F-positions far beyond W
        allg = sorted(G | G0)
        out[a] = dict(u=u, t=t, claimed=sorted(claim), gaps=allg, status='proved' if set(allg) <= claim else 'disproved',
                      W=W, max_sync_distance=maxsync, observed_1e6=sorted(gaps_of(y[:-50], t)))
        print(a, out[a], flush=True)
    json.dump(out, open('/home/claude/run/scratch/fib_gaps.json', 'w'), indent=1)

if __name__ == '__main__':
    main()
