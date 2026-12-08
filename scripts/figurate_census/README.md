# Census of solid and plane figurate coincidences

`census.py` solves f(n) = g(m) for every pair of 23 solid (cubic) and 20 plane (quadratic) figurate families: 460 pairs. Each pair is turned into an integral Weierstrass model, and all integral points are computed from a proven Mordell–Weil basis. Four pairs are singular (genus 0); the other 456 are elliptic curves of rank 0 to 5.

- `figurate_sweep.jsonl`: one record per pair. Each record gives the model, the minimal model, the conductor, the rank, the generators, the number of integral points, all integer solutions (n, m) and the common values (n, m ≥ 0).
- `figurate_census.csv`: the same as a table.
- `census_matrix.tex`: the count of common values > 1 per pair (Table 3 of the paper).

Requirements: passagemath 10.5.49 (`pip install passagemath-schemes passagemath-eclib passagemath-pari passagemath-flint passagemath-symbolics`). Running time: about 4 minutes on one core.

Checks:
- The LMFDB integral points agree for 43.a1, 2304.a2, 900.d2, 6011.a1 and 20160.f2.
- A direct search over n ≤ 2·10⁶ agrees for ten pairs.
- The census reproduces the classical results (Euler, Meyl, Watson, Ljunggren, Avanesov) and the thirteen OEIS lists already proved complete.

Paper: [`paper/figurate_coincidences.pdf`](../../paper/figurate_coincidences.pdf).
