# Errata: misprints on OEIS pages

These formulas or statements on OEIS pages are wrong as printed, but the intended statement is true once a typo or an indexing slip is fixed. We prove the corrected statement in each case. Conjectures that are false in substance are in [disproved.md](disproved.md).

| Entry | Error as printed | Correction (proved) | Write-up |
|---|---|---|---|
| [A178894](https://oeis.org/A178894) | R. Israel's characterization uses (4·8^j + 2·8^k **+ 3**)/7, which is never an integer, since the numerator is ≡ 2 (mod 7). | a(n) = 8n − 1 iff n = (4·8^j + 2·8^k **+ 1**)/7 | [note](../notes/dec2026/A178894_A239446.md) |
| [A361047](https://oeis.org/A361047) | The mod-3 conjecture uses n = (3^k − 1)/2, which is correct only with 0-based indexing; the entry has offset 1. | n = (3^k + 1)/2 | [note](../notes/dec2026/A158119_A361047.md) |
| [A058265](https://oeis.org/A058265) | In Bala's product formula for the tribonacci constant, the sign and the parentheses of the exponents are wrong. | the exponents are exp(−π√11) and exp(−π/√11) | [note](../notes/a058265_tribonacci_weber.md) |
| [A132411](https://oeis.org/A132411) | Bala's series is Σ_{m≥1} q^{m²−1}, so the term a(1) = 1 is not an exponent. | corrected identity proved | [highlights](highlights.md) |
| [A026832](https://oeis.org/A026832) (via A097042) | A formula is false as printed: its constant terms are 1 and 0. | corrected identity proved | [note](../notes/top1000/a097042_fine_numbers_bala.md) |
| [A001250](https://oeis.org/A001250) | Gladkovskii's continued fraction refers to an undefined Q(k+1), and its offset is off by one. | corrected continued fraction proved | [note](../notes/top1000/a001250_gladkovskii_cf.md) |
| [A103905](https://oeis.org/A103905) | With the entry's indexing, Bala's formula gives 0 for k < n, yet T(2,1) = 6. | formula proved with corrected indexing | [note](../notes/top1000/a103905_vandermonde_sum.md) |
| [A281000](https://oeis.org/A281000) | Conjecture 2 is mis-indexed. | proved after correcting the indexing | [note](../notes/top1000/a281000_catalan_triangle.md) |
| [A208731](https://oeis.org/A208731) | The data term a(7) is listed as 11842303. | a(7) = 1184112303, as given by both the entry's own binomial-sum formula and the S-fraction; Bala's S-fraction proved | [note](../notes/top1000/a208730_a208731_a208732_torus_knot_sfractions.md) |
