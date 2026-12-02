# A082582: maximal graphs without weakly nesting edges

**Bonus item.** Rank 2834, outside the top 1000.

**Sequence.** A082582 has g.f. (1 + x² − √(1 − 4x + 2x² + x⁴))/(2x): Dyck paths with no UUDD, bargraphs, and so on.

**Conjecture (G. Wiseman, 2019).** a(n) is also the number of maximal simple graphs on {1..n} with no two weakly nesting edges. Edges {a<b} and {c<d} are weakly nesting if a ≤ c < d ≤ b or c ≤ a < b ≤ d.

**Status.** **Proved.** The proof also establishes A. Heinz's comment that a(n) counts the lattice paths from (0,0) to (n,n) with steps (1,k) and (k,1), k ≥ 1, that stay on one side of the diagonal.

## Proof

**Step 1: antichains of intervals.** View an edge {a<b} as the interval [a, b]. Weak nesting is comparability under containment. So the graphs in question are exactly the maximal antichains of intervals.

Sort an antichain by left endpoint. Both endpoints must then be strictly increasing: (a₁, b₁), …, (a_k, b_k) with a_i < a_{i+1} and b_i < b_{i+1}.

**Step 2: when is the antichain maximal?** An interval (a, b) is incomparable with all members exactly when, for some t,
- a_t < a < a_{t+1} and b_t < b < b_{t+1},
- with the conventions a₀ = b₀ = −∞ and a_{k+1} = b_{k+1} = +∞.

So the antichain is maximal if and only if:
- a₁ = 1;
- b_k = n;
- every step has a_{t+1} = a_t + 1 or b_{t+1} = b_t + 1.

**Step 3: the bijection with paths.**
- Add the virtual points (0, 1) and (n, n+1), and lower every b by 1.
- The result is a lattice path from (0,0) to (n,n) with steps (1, j) and (i, 1), i, j ≥ 1, staying on the closed side b ≥ a of the diagonal.
- Conversely, such a path must start with a (1, j) step and end with an (i, 1) step, so every path arises exactly once.

**Step 4: counting the paths.** Track the distance d from the diagonal, weighting each step by t^{Δa} (reflect the path so that it stays in d ≥ 0).
- The step (1,1) keeps d and has weight t.
- The steps (k,1), k ≥ 2, raise d by k − 1 and have weight t^k.
- The steps (1,k), k ≥ 2, lower d by k − 1 and have weight t; they must not go below 0.

Let A(u) = Σ_paths t^a u^d over paths that start at 0 and stay in d ≥ 0. Then

A(u) = 1 + tA(u) + t²u/(1 − tu)·A(u) + t·(A(u) − A(1))/(u − 1).

Multiplying by (u − 1)(1 − tu) gives the kernel K(u) = −tu² + (1 + t²)u − 1.
- Its power-series root is u₀ = (1 + t² − √(1 − 4t + 2t² + t⁴))/(2t).
- Setting u = u₀ gives A(1) = (u₀ − 1)/t.
- Setting u = 0, where K(0) = −1, gives A(0) = 1 + tA(1) = u₀.

A(0) counts the paths that return to the diagonal, and its g.f. u₀ is the g.f. of A082582. ∎

## Check

`scripts/top1000/check_a082582.py` checks the following:
- brute-force enumeration of maximal non-nesting graphs for n ≤ 7;
- the characterization in Step 2 and the path count for n ≤ 15;
- the series of u₀ and K(u₀) = 0, all against the entry's data.

## Suggested OEIS edit

Change Wiseman's "Conjecture: Also the number of maximal simple graphs ..." to a statement, with the bijection to Heinz's lattice paths and the kernel-method derivation (link).
