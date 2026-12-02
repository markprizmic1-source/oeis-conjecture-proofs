# Corrections: OEIS statements that are false as written

Each entry below records a statement on an OEIS page that we found to be false, misprinted or mis-indexed. In each case the write-up gives a counterexample that can be checked directly and proves a corrected statement.

The last column records whether the correction has been submitted to the OEIS. Edits are submitted one at a time, in line with the OEIS policy on AI-assisted contributions.

## Counterexamples to conjectures

| Entry | What fails | Corrected statement (proved) | Write-up | OEIS |
|---|---|---|---|---|
| [A065126](https://oeis.org/A065126) | Hasler (2008): σ₂(m²) ≡ 3 (mod 10) iff a prime p ≡ ±1 (mod 10) divides m. Fails at m = 121: σ₂(121²) ≡ 5. | σ₂(m²) ≡ ∏(2e+1) (mod 10), over p^e ∥ m with p ≡ ±1 (mod 10) | [note](../notes/dec2026/empirical_residue_batch.md) | proposed 2 Dec 2026 |
| [A373310](https://oeis.org/A373310) | a(n) odd iff n = 2^j with j ∈ A279430. Fails first at n = 2048: a(2048) is odd, but 11 ∉ A279430. | a(n) odd iff n = 1, or n = 2^j with j ≥ 2 and binary(j) beginning 10 | [note](../notes/dec2026/A273958_A376230_A373310_A027876.md) | queued |
| [A344409](https://oeis.org/A344409) | Conjecture 2 fails at k = 1332. | corrected version proved; conjecture 1 also proved | [note](../notes/dec2026/class_number_3.md) | — |
| [A185095](https://oeis.org/A185095) | Conjecture 1 is false as stated. | the limit should be q; conjectures 2 and 3 proved | [note](../notes/dec2026/a185095.md) | — |
| [A362293](https://oeis.org/A362293), [A362300](https://oeis.org/A362300) | Bala: the period mod k is a multiple of k. Fails for k = 2. | eventually periodic mod every k | [note](../notes/dec2026/bala_eventual_periodicity_A362293_A362300.md) | — |
| [A276371](https://oeis.org/A276371), [A365777](https://oeis.org/A365777), [A365782](https://oeis.org/A365782), [A365794](https://oeis.org/A365794) | Bala: the period mod k divides φ(k). Fails for k = 4, since a(n+2) − a(n) ≡ 2 (mod 4). The case k = 4 for A365777 and A365794 was found first by AttaQ (open-math-agents). | true for every k ≠ 4 | [paper](../paper/bala2_periodicity.pdf) | — |
| [A184894](https://oeis.org/A184894) | The converse direction fails at m = 365. | a(m) ≡ 0 (mod 3) except at m = (3ⁿ+1)/2, with exact residue C(n, j) | [note](../notes/dec2026/A184894.md) | — |
| [A298826](https://oeis.org/A298826) | Granvik's formula for c(n) gives −1/3 at n = 4, but a(4) = 1. | closed form; the other six conjectures proved | [note](../notes/top1000/a298826_twin_prime_dirichlet.md) | — |
| [A276469](https://oeis.org/A276469) | Conjecture 2 is false as stated. | corrected version proved; all other conjectures settled | [note](../notes/top1000/a276469_cyclotomic_mod_n.md) | — |

## Wrong constants, residues or signs

| Entry | Error | Write-up | OEIS |
|---|---|---|---|
| [A376230](https://oeis.org/A376230) | The parity rule should use 8·MdB, not 4·MdB. | [note](../notes/dec2026/A273958_A376230_A373310_A027876.md) | — |
| [A385912](https://oeis.org/A385912) | The mod-3 conjectures C.2/C.3 have residues 1 and 2 swapped. | [note](../notes/dec2026/A385912_A396843.md) | — |
| [A178894](https://oeis.org/A178894) | The formula's "+3" is impossible; the correct constant is "+1". | [note](../notes/dec2026/A178894_A239446.md) | — |
| [A380680](https://oeis.org/A380680) | The residue pattern holds at n = 2m², not at the squares. open-math-agents disproved the statement first; the corrected version is ours. | [note](../notes/dec2026/A380680.md) | — |
| [A058265](https://oeis.org/A058265) | In Bala's product formula, the sign and parentheses of the exponents are wrong. | [note](../notes/a058265_tribonacci_weber.md) | — |
| [A132411](https://oeis.org/A132411) | The series is Σ_{m≥1} q^{m²−1}, so a(1) = 1 is not an exponent. | [highlights](highlights.md) | — |
| [A097042](https://oeis.org/A097042) | The related formula in A026832 is false as printed: its constant terms are 1 and 0. | [note](../notes/top1000/a097042_fine_numbers_bala.md) | — |

## Indexing and transcription errors

| Entry | Error | Write-up | OEIS |
|---|---|---|---|
| [A361047](https://oeis.org/A361047) | The conjecture has an off-by-one index. | [note](../notes/dec2026/A158119_A361047.md) | — |
| [A001250](https://oeis.org/A001250) | Gladkovskii's continued fraction refers to an undefined Q(k+1), and its offset is off by one. | [note](../notes/top1000/a001250_gladkovskii_cf.md) | — |
| [A103905](https://oeis.org/A103905) | With the entry's indexing the formula gives 0 for k < n, yet T(2,1) = 6. | [note](../notes/top1000/a103905_vandermonde_sum.md) | — |
| [A281000](https://oeis.org/A281000) | Conjecture 2 holds only after its indexing is corrected. | [note](../notes/top1000/a281000_catalan_triangle.md) | — |
| [A208731](https://oeis.org/A208731) | The data term a(7) contains a typo. | [note](../notes/top1000/a208730_a208731_a208732_torus_knot_sfractions.md) | — |

## Outside the OEIS

- **Wang–Zhu, Conjecture 5.2 (B-part):** det[B_{i+j+1}]_{0..10} < 0, so the ζ(2)-Apéry numbers are not a Stieltjes moment sequence. See [highlights](highlights.md).
