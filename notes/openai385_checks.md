# Independent checks of OpenAI's Beal and Erdős–Mollin–Walsh preprints

Mark Vladimir Prizmic, 15 Dec 2026. Computer checks only; these are not proofs and add nothing to the theorems they test.

On 14 Dec 2026 OpenAI released four preprints ([openai/math](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints), commit d8a83e9), including *Beal's conjecture and primes of order three* and *The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions*. Neither is refereed. The Lean development covers Beal's conjecture and Fermat's Last Theorem only. Below are two numerical checks of statements that have no Lean proof.

Script: [scripts/openai385_checks.py](../scripts/openai385_checks.py). Output: [data/openai385](../data/openai385). Run time about 3 minutes (Python, gmpy2 2.3.2, sympy 1.14.0).

## 1. Repunits with a prime of order one or two (Beal paper, Theorem 8.1)

**Claim.** For integers x ≥ 2 and n ≥ 12, some prime divides N_n(x) = (xⁿ − 1)/(x − 1) exactly once or exactly twice. With earlier results this gives the paper's Corollary 8.2: the only solutions of N_n(x) = y^q with x, y > 1, n > 2, q ≥ 2 are 121, 400 and 343 (OEIS [A208242](https://oeis.org/A208242)).

**Checked.** All 2,475 pairs with 2 ≤ x ≤ 100 and 12 ≤ n ≤ 36. Each has such a prime.

| How the prime was found | Cases |
|---|---:|
| a prime ≤ 10⁵ with exponent 1 or 2 | 2,289 |
| a cyclotomic cofactor that is prime, or below 10¹⁵ | 64 |
| a cyclotomic cofactor factored completely (sympy) | 122 |

Method: strip primes ≤ 10⁵ and test their exponents. Otherwise use N_n(x) = ∏ Φ_d(x) over d | n, d > 1. A prime p > 10⁵ > n divides exactly one Φ_d(x), so a prime with exponent 1 or 2 in one cofactor has that exponent in N_n(x). Primality tests are BPSW, so primes above 2⁶⁴ are probable primes.

For context, below n = 12 (3 ≤ n ≤ 11, 2 ≤ x ≤ 100) the only N_n(x) whose prime exponents are all at least 3 is N_3(18) = 343 = 7³.

Per-case table: [data/openai385/thm81_cases.csv](../data/openai385/thm81_cases.csv).

## 2. No three powerful numbers with step 1 or 2 (EMW paper, Theorem 1.1)

**Claim.** If n − d, n, n + d are powerful with n > d > 0, then d ≥ 3. The case d = 1 is the Erdős–Mollin–Walsh conjecture (Erdős Problem #364).

**Checked.** All 21,663,503 powerful numbers up to 10¹⁴ (each written once as a²b³ with b squarefree). There are 24 pairs (n, n + 1) and no triple (n, n + 1, n + 2). There are 7 pairs (n, n + 2) and no triple (n, n + 2, n + 4).

The 7 smaller terms of the step-2 pairs are 25, 70225, 130576327, 189750625, 512706121225, 13837575261123 and 99612037019889. These match the terms of [A076445](https://oeis.org/A076445) below 10¹⁴.

This range is far smaller than earlier searches for step 1 (OEIS reports none below about 7.4 × 10²⁸). The check confirms that the code agrees with the known data. It is not new evidence for d = 1. The paper's gap bound d > n^(1 − 3/√10)/52 (Theorem 1.2) exceeds 2 only for n above about 2 × 10³⁹, so it cannot be tested in this range.
