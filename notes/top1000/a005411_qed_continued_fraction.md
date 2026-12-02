# A005411: the conjectured continued fraction is the odd part of the Stieltjes fraction

**Bonus item.** Rank 1313, outside the top 1000.

**Sequence.** A005411 counts the non-vanishing Feynman diagrams of order 2n for the electron or photon propagator in QED. By Cvitanović et al. (eq. 3.53), F(x) = A(x²) satisfies F = 1 + x³F′ + x²F², where A is the o.g.f.; this is equivalent to Somos's recurrence in the entry. Equivalently,

2x²A′ = −1 + A − xA².

**Conjecture (in the entry).** A(x) = 1 + x/(1 − 4x − 3²x²/(1 − 8x − 5²x²/(1 − 12x − 7²x²/(1 − 16x − ⋯)))).

**Status.** **Proved.** The ingredients are close to P. Bala's 2022 comment in the entry, which gives the Stieltjes fraction via Stokes's theorem and its even part. The conjectured fraction is its odd part. A self-contained derivation follows.

## Proof

**Lemma.** Let B be a power series with B(0) = 1 and 2x²B′ = −1 + (1 − px)B − qxB². Comparing coefficients of x gives B = 1 + (p + q)x + ⋯. Write B = 1/(1 − c·x·C) with c = p + q ≠ 0. Then C is a power series with C(0) = 1, and substituting gives

2x²C′ = −1 + (1 − (2 − p)x)C − (p + q)xC².

So the parameters move by (p, q) → (2 − p, p + q).

**The Stieltjes fraction.** The equation for A has (p, q) = (0, 1). Iterating the lemma gives
- (p, q) = (0, 1), (2, 1), (0, 3), (2, 3), (0, 5), …;
- c₁ = 1, and c_{2j} = c_{2j+1} = 2j + 1.

Every equation of this shape has a unique power-series solution with constant term 1, because its coefficients are determined recursively. Hence, as formal power series,

A = 1/(1 − c₁x/(1 − c₂x/(1 − c₃x/⋯))), with c = 1, 3, 3, 5, 5, 7, 7, …

**Odd contraction.** For any S-fraction one has the standard identity

1/(1 − c₁x/(1 − c₂x/⋯)) = 1 + c₁x/(1 − (c₁+c₂)x − c₂c₃x²/(1 − (c₃+c₄)x − c₄c₅x²/(1 − ⋯))).

Here c_{2m−1} + c_{2m} = 4m and c_{2m}c_{2m+1} = (2m+1)². This is exactly the conjectured fraction. ∎

## Check

`scripts/top1000/check_a005411.py` computes a(n) for n < 120 from Somos's recurrence, in exact arithmetic. It checks two things:
- the Riccati equation;
- the conjectured J-fraction, evaluated to depth 122.

## Suggested OEIS edit

Change "Conjectural o.g.f. A(x) as a continued fraction" to "O.g.f. as a continued fraction (the odd part of P. Bala's S-fraction below; see link)".
