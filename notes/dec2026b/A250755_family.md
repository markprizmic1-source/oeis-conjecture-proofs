# Hardin's arrays with nondecreasing horizontal differences: A250755, A250812, A250853, A250877 and 57 related entries

## Claims

For q ∈ {3, 4}, consider the (n+1) × (k+1) arrays (x(i, j)) over {0, …, q−1} such that

- (A) x(i, j) − x(i, j−1) is nondecreasing in the row index i, and
- (B) for each row i ≥ 1, the following is nondecreasing in the column index j:
  - x(i, j) + x(i−1, j), in the *sum* family; or
  - min(x(i, j), x(i−1, j)), in the *min* family.

R. H. Hardin's four tables give the counts T(n, k), each with an empirical closed form:

| table | q | family | Hardin's empirical formula |
|---|---|---|---|
| A250755 | 3 | sum | (3(k+1)(5k+4)·3ⁿ − (8k²+8k)·2ⁿ + (5k²−7k))/4 |
| A250812 | 3 | min | (((5/12)k⁴ + (11/3)k³ + (157/12)k² + (95/6)k + 6)·3ⁿ − ((1/2)k⁴ + (7/2)k³ + (23/2)k² + (17/2)k)·2ⁿ + (1/4)k⁴ + k³ + (9/4)k² − (1/2)k)/2 |
| A250853 | 4 | min | a degree-6 polynomial combination of 4ⁿ, 3ⁿ, 2ⁿ, 1 |
| A250877 | 4 | sum | (((62/3)k³ + 52k² + (130/3)k + 12)·4ⁿ − ((45/2)k³ + (81/2)k² + 18k)·3ⁿ + (9k³ − 9k)·2ⁿ + ((5/6)k³ − (5/2)k² + (8/3)k))/3 |

Each table has its own entries for the diagonal, for columns k = 1 or 2 up to 7, and for rows n = 1 or 2 up to 7, 61 entries in all:

- **A250755 family:** diagonal A250748; columns A250749–A250754; rows A250756–A250762.
- **A250812 family:** diagonal A250805; columns A250806–A250811; rows A250813–A250819.
- **A250853 family:** diagonal A250845; columns A250846–A250852; rows A250854–A250859.
- **A250877 family:** diagonal A250869; columns A250870–A250876; rows A250878–A250884.

Every row and column entry states an empirical closed form, a recurrence or both. Colin Barker added empirical g.f.s in 2018. In total the 61 entries contain 192 such empirical statements. The four diagonal entries have no formula.

**Prior work.** 45 of the 61 entries already had proofs, each for one fixed number of rows or columns: Perez Fontelles and Moulinier's OEIS-Settled repository (September 2026) proves the row or column formulas of A250749–A250753, A250756–A250761, A250806–A250810, A250813–A250818, A250847, A250849, A250850, A250854–A250857, A250870–A250874 and A250878–A250881 with a transfer-matrix decision procedure, and open-math-agents has Lean proofs for A250756–A250762, A250813–A250819, A250846, A250854–A250859 and A250878–A250883. We found no earlier proof of the four table formulas (A250755, A250812, A250853, A250877), of the four diagonals (A250748, A250805, A250845, A250869), or of A250754, A250811, A250848, A250851, A250852, A250875, A250876 and A250884.

The binary min family is A250656 (q = 2), proved separately in [A250656.md](A250656.md). The method below includes it as the case q = 2.

## Status: PROVED (all 61 entries)

**Theorem.** For all n, k ≥ 1, T(n, k) equals Hardin's formula in each of the four tables. Consequently all 192 empirical statements hold, and the diagonals are T(n, n).

## Proof

Write C = k + 1. Read an array as rows r₀, r₁, …, r_n. Conditions (A) and (B) involve only consecutive rows, so T(n, k) counts walks r₀ → ⋯ → r_n in the directed graph whose edges r → s (r above s) satisfy (A) and (B). Put e = s − r.

**Lemma 1 (all rows after the first are nondecreasing).** Condition (A) for (r, s) says (s_j − s_{j−1}) ≥ (r_j − r_{j−1}), that is, e is nondecreasing.

- *Sum family:* t = r + s is nondecreasing by (B), and s = (t + e)/2.
- *Min family:* if e_j ≥ 0 then min(r_j, s_j) = r_j = s_j − e_j; otherwise min(r_j, s_j) = s_j. In both cases s_j = min(r_j, s_j) + max(e_j, 0), a sum of two nondecreasing sequences.

**Lemma 2 (edges between nondecreasing rows).** If r and s are both nondecreasing, condition (B) holds automatically: the sum or the min of two nondecreasing sequences is nondecreasing. So r → s exactly when Δs ≥ Δr componentwise, where Δw = (w₁ − w₀, …, w_{C−1} − w_{C−2}). The same rule holds in both families.

**Walks among nondecreasing rows.** A nondecreasing word w is determined by its first letter and its increment vector D = Δw. The span |D| = w_{C−1} − w₀ is at most q − 1, and for a given D the first letter has q − |D| choices.

Let W_m(d) be the number of walks of m steps starting from a nondecreasing word of span d. Write D′ = D + X with X ≥ 0. There are C(x + C − 2, x) vectors X with |X| = x, and this does not depend on D. So by induction W depends only on the span, and

  W_m(d) = Σ_{x=0}^{q−1−d} C(x + C − 2, x)·(q − d − x)·W_{m−1}(d + x),  W₀(d) = 1.

The recursion is triangular, and its solution satisfies W^{(q)}_m(d) = W^{(q−d)}_m(0), where:

| q − d | W_m |
|---|---|
| 1 | 1 |
| 2 | C·2^m − (C − 1) |
| 3 | (C(5C−1)/4)·3^m − 2C(C−1)·2^m + (C−1)(3C−4)/4 |
| 4 | (C(31C²−15C+2)/18)·4^m − (3C(C−1)(5C−1)/4)·3^m + (C(C−1)(5C−6)/2)·2^m − (C−1)(17C²−49C+36)/36 |

**The first row.** By Lemma 1,

  T(n, k) = Σ_{d=0}^{q−1} W_{n−1}(d)·M_d(C),

where M_d(C) is the number of pairs (r₀, s) with r₀ → s and s of span d.

Such pairs are walks of C − 1 steps in a finite automaton. Its states are the column pairs (r₀_j, s_j) ∈ {0, …, q−1}², and its moves are the column-to-column conditions: s nondecreasing, e nondecreasing, and (B) for the pair of rows. Hence each M_d(C) is a fixed linear combination of the entries of A^{C−1}, where A is a q² × q² matrix. So M_d satisfies a linear recurrence in C of order at most q².

Any polynomial P of degree at most 2q − 2 satisfies the recurrence with characteristic polynomial (x−1)^{2q−1}. So M_d − P satisfies a recurrence of order at most q² + 2q − 1. If M_d(C) = P(C) for C = 1, …, q² + 2q − 1, then the two agree for all C. Computing M_d(C) for C ≤ q² + 2q + 2 gives:

| q, family | M₀ | M₁ | M₂ | M₃ |
|---|---|---|---|---|
| 3, sum | 9 | 14(C−1) | (C−1)(17C−16)/2 | — |
| 3, min | (C²+5C+12)/2 | (C−1)(C²+6C+12)/2 | (C−1)(C³+5C²+6C−4)/4 | — |
| 4, sum | 16 | 30(C−1) | 2(C−1)(13C−12) | 2(C−1)(17C²−31C+18)/3 |
| 4, min | (C³+9C²+26C+60)/6 | (C−1)(C³+10C²+33C+72)/6 | (C−1)(C⁴+11C³+34C²+60C−36)/12 | C(C−1)(C⁴+10C³+32C²+47C−30)/36 |

For q = 2 the min family gives M₀ = C + 3 and M₁ = (C−1)(C+2), which is the count in [A250656.md](A250656.md).

**Conclusion.** Substituting the tables into T(n, k) = Σ_d W_{n−1}(d)·M_d(k+1) and expanding gives exactly Hardin's four formulas. Each column k is then a combination of qⁿ, …, 2ⁿ, 1, so it satisfies the recurrence with characteristic polynomial Π_{j=1}^{q}(x − j). For k = 1 in the q = 4 sum family the 2ⁿ term vanishes, which gives the shorter recurrence a(n) = 8a(n−1) − 19a(n−2) + 12a(n−3) stated in A250870. Each row is a polynomial in k of degree at most 2q − 2. ∎

## Verification

`scripts/dec2026b/A250755_family.py` checks:

- Lemmas 1 and 2 exhaustively, for all pairs of words with q = 2 (C ≤ 7), q = 3 (C ≤ 5) and q = 4 (C ≤ 4);
- the closed forms of W against the recursion;
- the polynomials M_d against the automaton for C ≤ q² + 2q + 2;
- T(n, k) against brute-force transfer-matrix counts (n ≤ 6, and C ≤ 5 for q = 3, C ≤ 4 for q = 4);
- Hardin's four table formulas, as symbolic identities;
- the listed terms of all 61 entries;
- all 192 empirical recurrences, closed forms and g.f.s stated in the 61 entries, each parsed from the entry text.
