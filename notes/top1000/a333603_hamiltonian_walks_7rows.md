# A333603: Mathar's order-18 recurrence for Hamiltonian walks in the 7 × (2n+1) grid

**Bonus item.** Rank 2253, outside the top 1000.

**Status:** Proved. R. J. Mathar's conjectured recurrence (2023) is exactly the minimal linear recurrence of the sequence, so it holds for all n ≥ 18.

Script: `scripts/top1000/check_a333603.py`.

## Statement

a(n) counts directed Hamiltonian walks from the NW corner to the SW corner of the 7 × (2n+1) grid graph.

Mathar conjectured that

a(n) = 85a(n−1) − 1932a(n−2) + ⋯ + 1728a(n−17) + 144a(n−18).

## Proof

**1. Exact transfer matrix.** The script counts the walks with a broken-profile (plug) dynamic program that sweeps the grid column by column and cell by cell.

- Each frontier plug is labelled ( or ) for the two ends of a partial path segment, or 3 for a segment that already ends at one of the two corner endpoints.
- At every cell the degree must be 2, or 1 at NW and SW.
- No closed loops are allowed.
- The two endpoint segments may join only at the very last cell, which completes the walk.

The DP reproduces all 8 data terms.

**2. Finite state space.** The column-boundary states reachable after an even number of columns form a set of size S = 70. Let M be the 70 × 70 matrix of the two-column transfer on these states. Then a(n) = uᵀ·Mⁿ·v for fixed vectors u and v, where v encodes the final column, which must complete the walk. Hence the sequence satisfies a linear recurrence of order at most 70.

**3. Exact minimal recurrence.** Berlekamp–Massey, run in exact rational arithmetic on 251 ≥ 2·70 terms, returns the unique minimal recurrence. It has order 18, and its characteristic polynomial is

1 − 85x + 1932x² − 20403x³ + 116734x⁴ − 386724x⁵ + 815141x⁶ − 1251439x⁷ + 1690670x⁸ − 2681994x⁹ + 4008954x¹⁰ − 3390877x¹¹ + 1036420x¹² + 178842x¹³ − 92790x¹⁴ − 17732x¹⁵ + 5972x¹⁶ − 1728x¹⁷ − 144x¹⁸.

This is exactly Mathar's recurrence, which is therefore valid for every n ≥ 18. ∎

## Checks

- The DP matches the data a(0..7) = 1, 32, 1584, 88418, 4999752, 283163450, 16039767268, 908585449166.
- It extends the sequence with a(8) = 51467614908516 and a(9) = 2915428131919456.
- The recurrence is verified directly on 233 consecutive terms.
