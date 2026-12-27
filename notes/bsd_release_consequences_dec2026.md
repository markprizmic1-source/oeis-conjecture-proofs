# OEIS entries made unconditional by the OpenAI BSD papers (December 2026)

Mark Vladimir Prizmic, 27 December 2026 · archived at [doi:10.5281/zenodo.25683034](https://doi.org/10.5281/zenodo.25683034)

OpenAI posted two sets of BSD papers in its `openai/math` repository:

- **19 December 2026 (family 386):** a proof of the rank part of the Birch and Swinnerton-Dyer conjecture ("weak BSD") for every elliptic curve over Q. [Paper](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf)
- **25 December 2026 (family 387):** a proof of the full leading-coefficient formula ("strong BSD") for every elliptic curve over Q, and for abelian varieties over number fields. [Paper](https://github.com/openai/math/blob/main/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026/paper.pdf)

Both come with Lean formalizations checked by Comparator. As of 27 December 2026 the papers are unrefereed. This note records the OEIS statements that were explicitly conditional on BSD and follow from these papers.

Notation: for a squarefree n ≥ 1, let E_n be the curve y² = x³ − n²x. Then n is congruent iff rank E_n(Q) > 0.

## 1. Congruent numbers: A003273, A006991, A072068–A072071, A273929, A274403

**Theorem (Tunnell's criterion, now unconditional).** Let n be squarefree.

- If n is odd, n is congruent iff #{2x²+y²+8z² = n} = 2·#{2x²+y²+32z² = n}.
- If n is even, n is congruent iff #{4x²+y²+8z² = n/2} = 2·#{4x²+y²+32z² = n/2}.

*Proof.* Tunnell (1983), via Waldspurger, proved that the count identity holds iff L(E_n, 1) = 0. Coates–Wiles proved that if L(E_n, 1) ≠ 0 then E_n(Q) is finite. The remaining direction is that L(E_n, 1) = 0 forces positive rank, and this is the case of weak BSD that OpenAI's 19 December paper covers. ∎

**Corollary.** Every squarefree n ≡ 5, 6, 7 (mod 8) is congruent.

*Proof.* For such n the root number of E_n is −1. So the analytic rank is odd and at least 1, and weak BSD gives positive rank. ∎

What this settles in the OEIS:

- **A003273, A006991:** the comments and Mathematica programs that say "assuming BSD" now compute the sequences exactly.
- **A072068–A072071:** the comment "Assuming BSD, 2n−1 (resp. 2n) is congruent iff …" is now a theorem.
- **A273929:** the inclusion A273929 ⊆ A006991 now holds unconditionally.
- **A274403:** the inclusion this comment assumes now holds, so the remaining issue is only the density statement itself.

(Formal Conjectures PR #11201 by Tariolle, opened 22 Dec 2026, records the two converses `Tunnell_odd_converse` and `Tunnell_even_converse` as solved. That PR has priority for the Lean entry. This note concerns the OEIS entries.)

## 2. A290349: the only values are 1, 2, 3, 5

A290349(n) is the least m ≥ 1 such that mn is a congruent number. Frank M. Jackson's comment says that, conditional on BSD, the only values are {1, 2, 3, 5}.

**Theorem.** A290349(n) ∈ {1, 2, 3, 5} for all n ≥ 1.

*Proof.* Whether mn is congruent depends only on the squarefree kernel s = core(mn). By the Corollary it is enough to show that for every squarefree s there is an m ∈ {1, 2, 3, 5} with core(ms) ≡ 5, 6, 7 (mod 8).

For a prime m and squarefree s, core(ms) is ms if m ∤ s and s/m if m | s. So the residue of core(ms) mod 8, for m = 1, 2, 3, 5, is fixed by:
- s mod 8,
- which of 2, 3, 5 divide s,
- s/2, s/3, s/5 mod 8 when those are integers.

These data take 32 possible values, and every one occurs among the squarefree s ≤ 200000. An exhaustive check over all squarefree s ≤ 200000 finds an admissible m ∈ {1, 2, 3, 5} in every case:

| Least admissible m | Number of squarefree s ≤ 200000 |
|---|---|
| 1 | 60799 |
| 2 | 30399 |
| 3 | 10126 |
| 5 | 20257 |

None is missing. So the least m with mn congruent is at most 5, and it is never 4, because 4n has the same squarefree kernel as n. ∎

## 3. Sha orders of Mordell curves: A179127–A179130, A179138–A179144

These entries (Artur Jasinski, 2010) list k by the order, or for A179144 the structure, of Ш for y² = x³ ± k. The values come from J. Gebel's tables, where #Ш is the analytic order: the value the BSD formula forces once the period, regulator, Tamagawa numbers and torsion are computed.

OpenAI's 25 December strong-BSD paper gives that formula for every E/Q. So the analytic order equals #Ш, and these entries no longer rest on BSD. A179144 states a group structure, not just an order. Strong BSD gives only the order; the structure 2×2×2×2 also needs the 2-part of Ш, which comes from descent. (Rigour still depends on the regulator and the L-value having been computed correctly in Gebel's tables.)

This is the only item in this note that needs the 25 December paper rather than the 19 December one.

## Lean formalization

Sections 1 and 2 are formalized in Lean 4 with Mathlib v4.36.0. The two converses of Tunnell's theorem are taken from formal-conjectures as explicit hypotheses. The formalization has no `sorry` outside the challenge file and uses only the axioms propext, Classical.choice and Quot.sound.

It proves three things:
- every squarefree n ≡ 5, 6, 7 (mod 8) is congruent;
- some m ∈ {1, 2, 3, 5} makes m·n congruent;
- A290349(n) ∈ {1, 2, 3, 5}.

The code is in [lean/a290349](../lean/a290349/) and in the repository [a290349-congruent-lean](https://github.com/markprizmic1-source/a290349-congruent-lean), commit 15f6ef9. That commit was submitted to the Palomar registry on 27 Dec 2026.

## Status

OEIS comments are queued: the submitting account is at its limit of pending edits.
