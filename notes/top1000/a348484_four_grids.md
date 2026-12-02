# A348484: no two chosen squares two steps apart in a row or column

**Sequence.** a(n) is the maximum number of squares on an n × n board such that no two chosen squares are two steps apart horizontally or vertically.
Data: 1, 4, 5, 8, 13, 20, 25, 32, 41, 52.

**Conjectures (Yang Hong, 2021).**
- a(n) = n²/2 for n ≡ 0 (mod 4).
- a(n) = (n² + 1)/2 for n odd.
- a(n) = n²/2 + 2 for n ≡ 2 (mod 4).

**Status.** Proved below.

## Proof

Let G be the conflict graph: (i, j) is adjacent to (i ± 2, j) and (i, j ± 2). Then a(n) = α(G), the independence number of G.

**G splits into four grids.** Moving by ±2 preserves (i mod 2, j mod 2). So G is the disjoint union of four graphs, one for each parity class (s, t). Within a class, the map (i, j) ↦ ((i − s)/2, (j − t)/2) carries the class onto the grid graph P_{r_s} × P_{r_t}, where r₀ = ⌈n/2⌉ and r₁ = ⌊n/2⌋.

**α(P_r × P_c) = ⌈rc/2⌉.**
- Upper bound: the grid has a Hamiltonian (boustrophedon) path, hence a matching with ⌊rc/2⌋ edges. An independent set contains at most one end of each matching edge, so α ≤ rc − ⌊rc/2⌋.
- Lower bound: the larger colour class of the checkerboard 2-colouring is independent and has ⌈rc/2⌉ vertices.

**Summing over the four classes.**
- **n = 2m.** All four grids are m × m, so a(n) = 4⌈m²/2⌉. This is 2m² = n²/2 for m even, and 2m² + 2 = n²/2 + 2 for m odd.
- **n = 2m+1.** The grids are (m+1)², m(m+1) (twice), and m². Then
  a(n) = ⌈(m+1)²/2⌉ + m(m+1) + ⌈m²/2⌉ = ((m+1)² + m² + 1)/2 + m(m+1) = ((2m+1)² + 1)/2,
  because exactly one of (m+1)² and m² is odd. ∎

**Extension.** a(11..20) = 61, 72, 85, 100, 113, 128, 145, 164, 181, 200.

## Verification

`scripts/top1000/check_a348484.py` checks:
- the four-grid decomposition for n < 30;
- α(P_r × P_c) = ⌈rc/2⌉ by brute force for r, c ≤ 5;
- a(1..6) by brute force on the whole board;
- the closed form against all ten data terms.
