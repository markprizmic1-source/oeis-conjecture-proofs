# A298300: the algebraic equation for type-D Motzkin numbers

**Bonus item.** Rank 1080, outside the top 1000.

**Sequence.** A298300 lists the "Analog of Motzkin numbers for Coxeter type D" (F. Chapoton), from n = 2. The entry gives a(n) = A002426(n−1) + A290380(n), with A290380(2) = 0. Here:
- A002426 are the central trinomial coefficients;
- A290380(n) = Σ_{i=1..n/2} (n−2)/i·C(2i−2, i−1)·C(n−2, 2i−2), from Athanasiadis and Savvidou, Prop. 3.3.

**Conjecture (in the entry).** f(t) = Σ_{n≥2} a(n)t^{n−2} satisfies

3t + 2 + (3t² + 5t − 2)f + (3t³ − t²)f² = 0.

**Status.** **Proved.**

## Proof

**Step 1: simplify A290380.** Since C(2k, k)/(k+1) is the Catalan number Cat_k, A290380(n) = (n−2)·Σ_k C(n−2, 2k)·Cat_k = (n−2)·M_{n−2}, where M is the Motzkin sequence (A001006).

**Step 2: the g.f.** Let S = √(1 − 2t − 3t²). Using T(t) = Σ T_m t^m = 1/S and M(t) = (1 − t − S)/(2t²),

f(t) = t^{−2}(t(T(t) − 1) + t³M′(t)) = 1/(tS) − 1/t + t·M′(t).

**Step 3: the equation.** Substituting this expression and reducing with S² = 1 − 2t − 3t² gives the conjectured quadratic identically. ∎

## Check

`scripts/top1000/check_a298300.py` checks two things:
- the identity, symbolically;
- the expansion of f against both the defining formula and the entry's 28 terms.

## Suggested OEIS edit

Change "Conjectural algebraic equation" to "Algebraic equation", and add G.f.: 1/(t*sqrt(1-2t-3t^2)) - 1/t + t*M'(t), where M is the Motzkin g.f.
