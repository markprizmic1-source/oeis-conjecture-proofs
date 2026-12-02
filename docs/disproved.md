# Conjectures disproved

These are conjectures and "it appears that" claims recorded on OEIS pages that turn out to be **false**. For each one we give the smallest or simplest counterexample, a quick way to check it, and the statement that is actually true, with a proof in the linked write-up.

Only disproofs that are ours are listed here. Where someone else found the same failure first, they are credited and the entry is listed under [Found first by others](#found-first-by-others).

| # | Entry | The conjecture | Counterexample | Quick check | What is true (proved) | Write-up | Reported to OEIS |
|---|---|---|---|---|---|---|---|
| 1 | [A065126](https://oeis.org/A065126) | M. F. Hasler (2008): σ₂(m²) ≡ 3 (mod 10) iff some prime p ≡ ±1 (mod 10) divides m, and ≡ 1 otherwise. | **m = 121**: 11 divides 121, but σ₂(121²) ≡ 5 (mod 10). | PARI: `sigma(121^2,2)%10` gives 5. Also, 121 is missing from the sequence's own data. | σ₂(m²) ≡ ∏(2e+1) (mod 10), over p^e ∥ m with p ≡ ±1 (mod 10). | [note](../notes/dec2026/empirical_residue_batch.md) | submitted 2 Dec 2026 |
| 2 | [A373310](https://oeis.org/A373310) | a(n) is odd iff n = 2^j with j ∈ A279430. | **n = 2048 = 2¹¹**: a(2048) is odd, but 11 ∉ A279430. The two rules agree for every n < 2048, which covers all the published data. | [`A373310_additive_check.py`](../scripts/dec2026/A373310_additive_check.py) computes the parities to n = 4200. | a(n) is odd iff n = 1, or n = 2^j with j ≥ 2 and binary(j) beginning "10". | [note](../notes/dec2026/A273958_A376230_A373310_A027876.md) | queued |
| 3 | [A344409](https://oeis.org/A344409) | Conjecture 2: k ∈ A006832 iff k/4 is not a term. | **k = 1332**: 1332 is a term and 333 is not, yet 1332 ∉ A006832. There are 336 counterexamples below 199768. | PARI: `quadclassunit(1332).no` gives 3; `quadclassunit(333).no` gives 1. | A term k lies in A006832 iff k/m² is not a term for every m > 1. Conjecture 1 is also proved. | [note](../notes/dec2026/class_number_3.md) | — |
| 4 | [A376230](https://oeis.org/A376230) | a(n) is odd iff n = 4·A000695(k) + {0,1,2,3}. | **n = 4**: a(4) = 8 is even. | OEIS data: a(4) = 8. | a(n) is odd iff n = **8**·A000695(k) + {0,1,2,3}, since (1+A)³ = 1+x over F₂. | [note](../notes/dec2026/A273958_A376230_A373310_A027876.md) | — |
| 5 | [A385912](https://oeis.org/A385912) | Conjectures C.2 and C.3, on residues mod 3. | **n = 2**: the conjecture predicts residue 1, but a(2) = 8 ≡ 2. | OEIS data: a(2) = 8, a(3) = 49. | The same statements hold with residues 1 and 2 interchanged. Conjecture C.1 (parity) is also proved. | [note](../notes/dec2026/A385912_A396843.md) | — |
| 6 | [A362293](https://oeis.org/A362293), [A362300](https://oeis.org/A362300) | P. Bala: a(n) mod k is eventually periodic with period a multiple of k. | **k = 2**: every term of A362300 is odd, so its period mod 2 is 1. A362293 also fails for k = 4 and 8. | OEIS data: A362300 consists of odd numbers. | Both sequences are eventually periodic mod every k. | [note](../notes/dec2026/bala_eventual_periodicity_A362293_A362300.md) | — |
| 7 | [A276371](https://oeis.org/A276371), [A365782](https://oeis.org/A365782) | P. Bala: a(n) mod k is eventually periodic with period dividing φ(k). | **k = 4**: a(n+2) − a(n) ≡ 2 (mod 4) for all n, so the period mod 4 is exactly 4, which does not divide φ(4) = 2. | Reduce the data mod 4. | The conjecture holds for every k ≠ 4. | [paper](../paper/bala2_periodicity.pdf) | — |
| 8 | [A185095](https://oeis.org/A185095) | Conjecture 1: R_q(n) = 4ⁿ Σ_{j=1}^{n+1} cos^{2n}(jπ/(2q+1)). | **q = n = 1**: the right side is 2, but R₁(1) = 1. | Direct evaluation. | The formula is true with upper limit q in place of n+1. Conjectures 2 and 3 are proved. | [note](../notes/dec2026/a185095.md) | — |
| 9 | [A276469](https://oeis.org/A276469) | Conjecture 2: C_m(k) ≡ 1 (mod m) for k odd and ≡ 0 for k even, for cyclotomic values at m = 2^e. | **m = 4**: C₄(0) = 1 and C₄(1) = 2. It fails for every e ≥ 2. | Φ₄(x) = x² + 1. | Corrected version proved; all other conjectures in the entry are settled. | [note](../notes/top1000/a276469_cyclotomic_mod_n.md) | — |
| 10 | [A298826](https://oeis.org/A298826) | M. Granvik: c(n) = τ(n)μ(n) + [n ∈ 4·A056911]·λ(n)·2/3, with a = c ∗ τ. | **n = 4**: the formula gives −1/3, but a(4) = 1. No constant in place of 2/3 works. | [`check_a298826.py`](../scripts/top1000/check_a298826.py) | Closed form for a(n); the other six conjectures in the entry are proved. | [note](../notes/top1000/a298826_twin_prime_dirichlet.md) | — |
| 11 | [A184894](https://oeis.org/A184894) | a(m) ≡ 0 (mod 3) except when m = (3^j + 1)/2. | **m = 365 = (3⁶+1)/2**: an exceptional index, but a(365) ≡ 0 (mod 3). The same happens for j = 7 and 8. So the "only if" direction fails. | Lucas: `binomial(365,6)%3` gives 0. | The forward direction holds, with exact residue C(m, j) mod 3 at the exceptional indices. (A Lean proof of the forward direction already existed in open-math-agents.) | [note](../notes/dec2026/A184894.md) | — |

## Outside the OEIS

| Conjecture | Counterexample | Write-up |
|---|---|---|
| Wang–Zhu, Conjecture 5.2 (B-part): the ζ(2)-Apéry numbers B_n (A005258) form a Stieltjes moment sequence. | det[B_{i+j+1}]_{0≤i,j≤10} < 0 | [note](../notes/a228143_apery_hankel.md) |

## Found first by others

| Entry | Failure | Credit |
|---|---|---|
| [A365777](https://oeis.org/A365777), [A365794](https://oeis.org/A365794) | Bala's φ(k) periodicity fails at k = 4. | AttaQ, open-math-agents [#27983](https://github.com/lefttosolve2/open-math-agents/pull/27983), [#27885](https://github.com/lefttosolve2/open-math-agents/pull/27885). Our paper gives an independent proof. |
| [A380680](https://oeis.org/A380680) | The mod-4 residue pattern holds at n = 2m², not at the squares. | Disproved first in open-math-agents. The corrected statement and its proof are ours: [note](../notes/dec2026/A380680.md). |
| [A396843](https://oeis.org/A396843) | Conjecture 2 is false. | Asaria; noted in the entry. |

Misprints, where the intended statement is true once a typo is fixed, are listed separately in [errata.md](errata.md).
