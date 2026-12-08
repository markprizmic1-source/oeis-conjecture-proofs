# abc ⇒ Erdős #935(i) for every ℓ, without Belyi maps

**Status:** argument checked on paper and the identity checked by computer for ℓ ≤ 9. Not yet formalized in Lean. The identity is elementary and may well be known (it is a Prouhet–Tarry–Escott-type identity); no priority is claimed for it.

## The identity

For ℓ ≥ 1, put

- A(x) = ∏_{i even, 0 ≤ i ≤ ℓ} (x + i)^{C(ℓ,i)},
- B(x) = ∏_{i odd, 0 ≤ i ≤ ℓ} (x + i)^{C(ℓ,i)},
- C(x) = A(x) − B(x).

Both A and B have degree D = 2^{ℓ−1}.

**Claim:** deg C = D − ℓ, and the leading coefficient of C is −(ℓ−1)!.

**Reason:** the power sums of the root multisets agree up to order ℓ − 1, because Σ_i (−1)^i C(ℓ,i) i^k = 0 for k < ℓ (an ℓ-th finite difference of a polynomial of degree < ℓ). By Newton's identities the elementary symmetric functions e_1, …, e_{ℓ−1} then agree too, so the top ℓ coefficients of A and B coincide.

Computer check (sympy) for ℓ = 1, …, 9: deg C = 2^{ℓ−1} − ℓ in every case. C is squarefree and coprime to P(x) = x(x+1)⋯(x+ℓ), and its leading coefficient is −(ℓ−1)!. For ℓ = 2 this is the family n(n+2) + 1 = (n+1)² already used for part (iii).

## From abc to #935(i)

1. **Bounded gcd.** A prime p dividing both A(n) and B(n) divides some difference j − i with 0 < j − i ≤ ℓ, so p ≤ ℓ. Its exponent in gcd(A(n), B(n)) is at most min over the opposite-parity factors of v_p(n + i) ≤ v_p(j − i) times C(ℓ, ·). Hence g = gcd(A(n), B(n)) ≤ G_ℓ, a constant depending only on ℓ.
2. **Apply abc** to the coprime triple A/g = B/g + C/g, with rad ≤ rad(P(n)) · |C(n)|:
   n^D ≪ g · K_ε · (rad P(n) · n^{D−ℓ})^{1+ε}.
   This gives rad P(n) ≫ n^{ℓ − δ}, with δ → 0 as ε → 0 (δ depends on D, which is fine since ℓ is fixed).
3. **Bound the powerful part.** Q₂(m) ≤ (m / rad m)², so Q₂(P(n)) ≤ (n^{ℓ+1+o(1)} / n^{ℓ−δ})² = n^{2 + 2δ + o(1)}.

So abc gives #935(i) for every ℓ through an explicit polynomial identity, with no Belyi maps or Riemann–Hurwitz. Combined with the existing Lean proof of (iii) and van Doorn's (ii), this would give a complete formal proof that abc resolves all of #935. The same identity gives Langevin's bound for P, hence #367(i) for all k.

## Lean plan

- Show that the power sums agree: Σ (−1)^i C(ℓ,i) i^k = 0 for k < ℓ. Mathlib has finite-difference and alternating-binomial-sum lemmas.
- Show that coefficients agree, via Newton's identities (`MvPolynomial` Newton identities, `Multiset.prod_X_add_C_coeff`). Alternatively bound |A(n) − B(n)| ≤ c·n^{D−ℓ} directly.
- Prove the bounded gcd.
- Apply abc and do the exponent bookkeeping, reusing the ℓ ≤ 2 code in `lean/erdos935/Erdos935.lean`.
