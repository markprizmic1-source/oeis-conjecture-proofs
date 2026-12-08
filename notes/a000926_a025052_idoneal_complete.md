# A000926 and A025052: Euler's 65 idoneal numbers are all of them

Mark Vladimir Prizmic, 8 Dec 2026

## Priority

We found the following after this note was first written (8 Dec 2026).

- **The completeness of A000926 was first proved by Steven Enamakel, in Lean:** [senamakel/weinberger-grh](https://github.com/senamakel/weinberger-grh). His first commits are dated 24 Nov 2026 (`7e531a0`, "idoneal completeness under GRH"). The theorem `idoneal_completeness` proves the formal-conjectures statement `idoneal_numbers_completeness` with no `sorry`. GRH is supplied by the certified riemann-hypothesis repository, and the range n < 10^8 is checked with `native_decide`. His route replaces Weinberger's L(1, χ) and genus-theory argument with a GRH count of small split primes. The work is part of the [ChatAndBuild/conjectures](https://github.com/ChatAndBuild/conjectures) collection (rebuilt 24–25 Nov 2026).
- **Our derivation below is independent and is not the first proof.** It follows the classical route: Weinberger's Theorem 1, genus theory and the class number formula for orders. It serves as a cross-check that needs a much smaller computation: 1,980 pairs (d_K, f) instead of all n < 10^8. It is not formalized.
- **A025052:** Borwein and Choi (2000) proved the list complete under GRH, which is now a theorem. It also follows from the completeness of A000926 by the finite check in step 4 below.
- A preprint by Bhattacharjee and Bhattacharya (preprints.org 202606.1350, v6, 25 Nov 2026) also claims the completeness of Euler's list, as a consequence of its own claimed proofs of RH and GRH. We have not checked it.

## Result

**Theorem.** There are exactly 65 idoneal numbers, those listed in [A000926](https://oeis.org/A000926). There are exactly 18 positive integers that are not of the form xy + yz + zx with x, y, z ≥ 1, those listed in [A025052](https://oeis.org/A025052).

Both statements were known under the generalized Riemann hypothesis:
- A000926: Weinberger 1973; Kani 2011, Cor. 23.
- A025052: Borwein and Choi 2000.

The GRH they need is now a theorem. On 20 Nov 2026 Levent Alpöge released a Lean proof that every zero of every Dirichlet L-function in the strip 0 < Re s < 1 lies on Re s = 1/2 (`DirichletLZerosOnLine`). The Lean FRO and the Mathlib Initiative certified the statement and the proof on 21 Nov 2026. Nothing below uses more than this, and only for real quadratic characters.

To keep the argument self-contained, step 2 below does not rely on Kani's corollary: the passage from fundamental discriminants to the discriminants −4n is redone by exact arithmetic. Borwein and Choi's hypothesis is not needed either: A025052 is deduced from A000926.

## Proof

**1. Fundamental discriminants (Weinberger).**
- Let −d be a fundamental discriminant with d > 4. Let χ = (−d | ·), and let E(−d) be the exponent of the class group of Q(√−d).
- Weinberger, *Exponents of the class groups of complex quadratic fields*, Acta Arith. 22 (1973) 117–124, Theorem 1: there is at most one such field with d > 5460 and E(−d) = 2. Moreover, if L(s, χ) ≠ 0 for d ≥ d₁₁ > 2·10¹¹ and real s with 1 − 1/(4 log d) ≤ s < 1, then E(−d) = 2 implies d ≤ 5460.
- χ is a Dirichlet character mod d. For d ≥ d₁₁ every such s satisfies 1/2 < s < 1, so L(s, χ) ≠ 0 by Alpöge's theorem. Hence E(−d) = 2 implies d ≤ 5460.
- E(−d) = 1 means class number 1, so d ≤ 163 (Heegner, Baker, Stark).
- Altogether, every fundamental discriminant whose class group has exponent at most 2 satisfies |d| ≤ 5460. Exact computation finds 65 of them.

**2. From −4n to its fundamental discriminant.**
- n is idoneal exactly when the form class group C(−4n) has exponent at most 2 (Cox, *Primes of the form x² + ny²*, Thm. 3.22).
- Write −4n = f²d_K with d_K fundamental. The map C(f²d_K) → C(d_K) is onto, so C(d_K) also has exponent at most 2, and d_K is one of the 65 from step 1.
- Exponent at most 2 means h(−4n) = 2^(μ−1), the number of genera (Cox, Prop. 3.11).
- The class number formula for orders gives h(f²d_K) ≥ h(d_K) φ(f)/u, where u = [O_K^× : O^×] ≤ 3.
- Also 2^(μ−1) ≤ 2^(ω(n)+1) ≤ 2^(ω(f)+ω(d_K)+1). Hence

  ∏_{p^a ‖ f} φ(p^a)/2 = φ(f)/2^ω(f) ≤ u · 2^(ω(d_K)+1) / h(d_K).

- The left side is a product of factors (p−1)p^(a−1)/2, which grow with p. So for each d_K only finitely many f qualify. All of them are enumerated by the script: 1,980 pairs (d_K, f) in all.

**3. Exact check.**
- For each pair, h(f²d_K) is computed by the class number formula for orders, with h(d_K) counted from reduced forms, and compared with 2^(μ−1).
- The n that pass are exactly Euler's 65. The largest conductor that occurs is f = 8.

**4. A025052.**
- Rains' criterion (A000926, comment (6), with proof linked there): n is idoneal if and only if n is not ab + bc + ca with 0 < a < b < c.
- If n is not xy + yz + zx with x, y, z ≥ 1, then in particular it is not of that form with distinct values. So A025052 ⊆ A000926.
- Among the 65 idoneal numbers, those not of the form xy + yz + zx with 1 ≤ x ≤ y ≤ z are exactly the 18 terms of A025052.

## Checks

- [`scripts/a000926_a025052/derive.py`](../scripts/a000926_a025052/derive.py): plain Python, runs steps 1–4 and prints `True` for both lists.
- The genus criterion "exponent ≤ 2 ⇔ h = 2^(μ−1)" agreed with PARI's `quadclassunit` group structure for every n < 3000.
- The class number formula for orders agreed with direct form counts on 200 random discriminants.
- Rains' criterion agreed with the class-group criterion for every n ≤ 20000.

## Limits

- The deduction rests on Weinberger's Theorem 1 as published, including its unconditional part: the range 5460 < d < d₁₁, covered by D. H. Lehmer's sieve and Swift's table. That part was not recomputed here.
- It also rests on Alpöge's Lean theorem. The certification covers the Lean statement `DirichletLZerosOnLine`, which quantifies over all `DirichletCharacter ℂ N`, and the Kronecker symbol (−d | ·) is one of these.
- Nothing here is formalized in Lean.

## Draft OEIS comments

- A000926: "The list is complete. Weinberger (1973, Theorem 1) proved this assuming that L(s, (-d|.)) has no real zero in [1 - 1/(4 log d), 1) for large d, and this follows from GRH for Dirichlet L-functions, proved in Lean by Levent Alpöge and certified by the Lean FRO and the Mathlib Initiative on Nov 21 2026. A machine-checked proof of the completeness is in Steven Enamakel's weinberger-grh repository (Nov 2026); an independent derivation by the classical route (class numbers of orders) is in the Prizmic link. - _Mark Vladimir Prizmic_, Dec 08 2026"
- A025052: "The list is complete. Borwein and Choi (2000) proved this assuming GRH, which has since been proved (see A000926). It also follows from the completeness of A000926: every term is idoneal by Rains's criterion there, and the 18 terms are the idoneal numbers not of the form xy+yz+zx with x, y, z >= 1. - _Mark Vladimir Prizmic_, Dec 08 2026"

Links: https://github.com/senamakel/weinberger-grh and https://github.com/markprizmic1-source/oeis-conjecture-proofs/blob/main/notes/a000926_a025052_idoneal_complete.md
