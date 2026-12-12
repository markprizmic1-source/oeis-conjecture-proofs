# Imaginary quadratic fields with class group of exponent 3, 4, 5 (complete) and 7

Mark Vladimir Prizmic, 13 December 2026.

**Lists.** |D| for the fundamental discriminants D < 0 whose class group Cl(D) has exponent exactly E:
- E = 3: 17 terms, largest 4027 — [b_exponent_3.txt](../../data/class_group_exponent/b_exponent_3.txt)
- E = 4: 203 terms, largest 435435 — [b_exponent_4.txt](../../data/class_group_exponent/b_exponent_4.txt)
- E = 5: 27 terms, largest 37363 — [b_exponent_5.txt](../../data/class_group_exponent/b_exponent_5.txt)
- E = 7: 33 terms, largest 118843 — [b_exponent_7.txt](../../data/class_group_exponent/b_exponent_7.txt)

**Completeness.** Elsenhans, Klüners and Nicolae (Acta Arith. 193 (2020), 217–233, arXiv:1803.02056) computed all D with |D| ≤ 3.1·10²⁰ and exponent ≤ 8 (Table 1: 17, 203, 27, 432, 33, 778 fields for E = 3, …, 8) and showed that these lists are complete for E ≤ 5 and E = 8 under ERH (for E | 8, only "no Siegel zeros" is needed). For an imaginary quadratic field K, ζ_K(s) = ζ(s)·L(s, (D|·)), so ERH for K is GRH for a quadratic Dirichlet L-function, proved in Lean by Levent Alpöge and certified by the Lean FRO and the Mathlib Initiative (21 Nov 2026). Hence **the lists for E = 3, 4, 5 (and 8) are complete**. For E = 6 and 7 the lists are complete only up to 3.1·10²⁰.

**Our recomputation.** [`scripts/class_group_exponent.py`](../../scripts/class_group_exponent.py) (PARI `quadclassunit`, which for these fields depends only on the same certified GRH) over all fundamental D with |D| ≤ 600000 reproduces EKN's counts and largest values for E = 3, 4, 5, 7 exactly; for each hit, the class number from `qfbclassno` equals the order of the computed group. The E = 8 list (778 fields, largest 430950520) was not recomputed.

**OEIS.** No OEIS entry holds these lists (data search, 13 Dec 2026; A006203, A046002 and A046004 are class numbers 3, 5, 7, which are sublists). Proposed new sequences: exponent 3 (keywords fini, full), exponent 4 (fini, full), exponent 5 (fini, full), exponent 7 (fini, more).
