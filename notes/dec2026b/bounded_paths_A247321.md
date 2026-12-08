# Kimberling's bounded lattice paths (A247321–A247355): recurrences proved, three g.f. misprints

**Setting.** The entries count paths with steps (1, 1), (1, 2) and (1, −1) whose vertices (i, k) stay in 0 ≤ k ≤ 3. They start at (0, 0) (A247321–A247326) or at (0, 1) (A247352–A247355).

- The arrays A247321 and A247352 state that "the four rows and the column sums all empirically satisfy the linear recurrence r(n) = 3r(n−2) + 2r(n−3) − r(n−4)".
- The single sequences each state that recurrence together with a g.f. p(x)/(1 − 3x² − 2x³ + x⁴).

**Proof.** Let T be the 4×4 transfer matrix on the heights 0, …, 3, with T[h, h'] = 1 when h' − h ∈ {1, 2, −1}. The number of paths from height h₀ to height h₁ in n steps is (Tⁿ)[h₀, h₁]. We have det(I − xT) = 1 − 3x² − 2x³ + x⁴. So, by Cayley–Hamilton, T⁴ = 3T² + 2T − I. Every entry of Tⁿ, and every row sum, therefore satisfies r(n) = 3r(n−2) + 2r(n−3) − r(n−4). The generating functions are the entries and row sums of (I − xT)⁻¹.

| Entry | Paths | True g.f. (denominator 1 − 3x² − 2x³ + x⁴) | Printed numerator |
|---|---|---|---|
| A247322 | (0,0) to the line x = n | (1 + x)(1 + x + x²) | 1 + 2x + 2x² + x³ ✓ |
| A247323 | (0,0) to (n,0) | (1 + x)(1 − x − x²) = 1 − 2x² − x³ | **1 + 2x² − x³** ✗ |
| A247325 | (0,0) to (n,2) | x(1 + x + x²) | x + x² + x³ ✓ |
| A247326 | (0,0) to (n,3) | 2x²(1 + x) = 2x² + 2x³ | **2x² + x³** ✗ |
| A247353 | (0,1) to the line x = n | (1 + x)(1 + 2x) | 1 + 3x + 2x² ✓ |
| A247354 | (0,1) to (n,0) | x(1 − x²) | x − x³ ✓ |
| A247355 | (0,1) to (n,2) | x(1 + 2x) = x + 2x² | **x + 2x³** ✗ |

**Status:**

- All the recurrence claims are PROVED, including those for the arrays A247321 and A247352.
- The g.f.s of A247322, A247325, A247353 and A247354 are PROVED.
- The printed g.f.s of A247323, A247326 and A247355 do not reproduce the entries' own terms. For example, A247323's printed g.f. gives 1, 0, 5, 1, 14, … against the data 1, 0, 1, 1, 2, 5, …. Each has a one-coefficient misprint in the numerator; the corrected g.f.s in the table are proved.

**Verification.** `scripts/dec2026b/bounded_paths_A247321.py` builds T, checks the characteristic polynomial and Cayley–Hamilton, compares each g.f. with the listed terms, and identifies the three misprints.
