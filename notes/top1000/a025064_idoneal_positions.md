# A025064: the conditional formula a(n) = 3n² + 18n − 38 (n ≥ 22)

**Status:** Partial.

- R. Israel's implication is proved: if 1848 is the largest idoneal number, then a(n) = 3n² + 18n − 38 for every n ≥ 22.
- In fact the formula for all n ≥ 22 is *equivalent* to Euler's idoneal-number conjecture, which is open unconditionally. Any further idoneal number D would make a(n) = 3n² + 18n − 39 (or less) for all large n.
- Under GRH the formula holds for all n ≥ 22 (Weinberger 1973).
- Unconditionally it holds at least for 22 ≤ n ≤ 813, because there is no idoneal number between 1848 and 2·10⁶ (checked by the script).

The Open Math Agents (OMA) project formalizes the unconditional statement and has Lean reductions in progress (`reductions/oeis-a025064.R1*`).

Script: `scripts/top1000/check_a025064_a141229.py`.

## Statement

- A025060 is the list of numbers ij + jk + ki with 1 ≤ i < j < k.
- a(n) is the position in A025060 of the n-th number of the form 3m² that lies in A025060.
- The comment: *if A000926 (the idoneal numbers) ends at 1848, then a(n) = 3n² + 18n − 38 for all n ≥ 22.*

## Proof

1. **Complement of A025060.** A positive integer is not of the form ab + bc + ca with 0 < a < b < c exactly when it is idoneal. This is entry (6) of A000926, with Rains's proof linked there. The script confirms it up to 2·10⁶: the complement is exactly the 65 known idoneal numbers.

2. **Positions.** Assume the idoneal numbers are exactly the 65 known ones. For x > 1848, x is in A025060, and its position there is x − 65.

3. **Which 3m² are missing.** Among the numbers 3m², exactly three are idoneal: 3, 12 and 48 (m = 1, 2, 4). For m ≥ 25 we have 3m² > 1848, so 3m² is in A025060. It is the n-th such number with n = m − 3.

4. **The formula.** For m ≥ 25, i.e. n ≥ 22,

   a(n) = 3(n+3)² − 65 = 3n² + 18n − 38.

   For n = 21 (m = 24, 3m² = 1728 < 1848) the formula is off by one: a(21) = 1664, while the formula gives 1663. So 22 is the sharp starting point. ∎

## Unconditional status (equivalence with the idoneal conjecture)

- Weinberger (Acta Arith. 22, 1973) shows there are at most two further idoneal numbers, and none under GRH. (On "two" rather than "one", see Kani 2011.)
- Hence, under GRH, a(n) = 3n² + 18n − 38 for every n ≥ 22.
- Unconditionally, the formula holds at least up to n = 813, where 3(n+3)² ≤ 2·10⁶.
- An unknown idoneal number D would shift the formula by −1 for all n with 3(n+3)² > D, and by −2 if there were a second one. So "the formula holds for all n ≥ 22" is equivalent to "1848 is the largest idoneal number".

## Checks

The script checks the data and the formula for 22 ≤ n ≤ 813.
