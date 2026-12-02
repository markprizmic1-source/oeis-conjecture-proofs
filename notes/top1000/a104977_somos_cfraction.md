# A104977 — Somos's continued fraction with coefficients (−1)^{A090678(n+1)}

**Status:** proved (Michael Somos's conjecture, Jan 03 2013).

## Statement

Let F(x) = Σ A104977(n)xⁿ = 1/(1 + Σ_{k≥1} x^{2^k−1}) = x/S(x), where S(x) = Σ_{k≥0} x^{2^k}.

**Theorem.** F(x) = 1 + b₁x/(1 + b₂x/(1 + b₃x/(1 + ⋯))), with b(n) = (−1)^{A090678(n+1)}. The coefficients are determined by

  b₁ = −1,  b_{2j} = b₁b₂⋯b_{j−1},  b_{2j+1} = −b₁b₂⋯b_j  (j ≥ 1).

## Proof

**Step 1 (functional equation).** S(x) = x + S(x²) gives F(x²) = x²/(S(x) − x). Hence F(x) = F(x²)/(x + F(x²)) = 1 − x/(F(x²) + x). The equation Φ(x) = 1 − x/(Φ(x²) + x) has exactly one solution with Φ(0) = 1, because the coefficient of xⁿ is determined by lower ones.

**Step 2 (C-fraction of Φ(x²) + x).** Let b be the ±1 sequence defined by the recursion above, and let Φ be its C-fraction. Write K_j = 1 + b_{j+1}x²/(1 + b_{j+2}x²/⋯), so that Φ(x²) = 1 + b₁x²/K₁. For c = ±1 put H(c, j) = 1 + cx + b_j x²/K_j. Then exactly

  H(c,j) = 1 + c x/(1 − (b_j c)x/H(b_j c, j+1)).

To check this, note that cx/(1 − (b_jc)x/H′) with H′ = 1 + b_jcx + b_{j+1}x²/K_{j+1} simplifies to cx + b_jx²/K_j, using K_j = 1 + b_{j+1}x²/K_{j+1} and c² = 1.

Iterating from H(1,1) = Φ(x²) + x, the C-fraction coefficients of Φ(x²) + x are c₁, −b₁c₁, c₂, −b₂c₂, …, with c₁ = 1 and c_{j+1} = b_jc_j. Thus c_j = b₁⋯b_{j−1}. By the recursion these are exactly b₂, b₃, b₄, b₅, …. So Φ(x²) + x = 1 + b₂x/(1 + b₃x/⋯), and

  Φ(x) = 1 + b₁x/(Φ(x²) + x) = 1 − x/(Φ(x²) + x).

**Step 3.** By Step 1, Φ = F. C-fractions are unique, so F has coefficients b.

**Step 4 (matching A090678).** The recursion gives b_{2j+2} = b_{2j}b_j and b_{2j+1} = −b_{2j}b_j for j ≥ 1, with b₁ = −1 and b₂ = 1. Put s(m) = b_{m−1}. Then s(2) = −1, s(3) = 1, s(2j+2) = −s(2j+1)s(j+1) and s(2j+3) = s(2j+1)s(j+1).

A090678 = A088567 mod 2, and A088567 satisfies Sloane–Sellers' recurrences a(2m) = a(2m−1) + a(m) − 1 and a(2m+1) = a(2m) + 1 (m ≥ 1), with a(0) = a(1) = 1. So σ(m) = (−1)^{A090678(m)} satisfies σ(2m) = −σ(2m−1)σ(m) and σ(2m+1) = −σ(2m) = σ(2m−1)σ(m). Moreover σ(2) = −1 and σ(3) = 1, since A088567(2) = 1 and A088567(3) = 2. These are the same recurrences and initial values, so s(m) = σ(m) for all m ≥ 2, i.e. b(n) = (−1)^{A090678(n+1)}. ∎

## Verification

`scripts/top1000/check_a104977.py` checks:

* the g.f. against the data;
* that all 295 computed C-fraction coefficients are ±1 and obey the recursion;
* that they equal (−1)^{A090678(n+1)}, using the A088567 recurrences.

## Reference

N. J. A. Sloane and J. A. Sellers, On non-squashing partitions, Discrete Math. 294 (2005) 259–274 (the recurrences for A088567).
