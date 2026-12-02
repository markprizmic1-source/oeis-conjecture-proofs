# A055615 — McGarvey's Abel-limit conjectures are false

**Conjectures (McGarvey, Sep 2004):** lim_{b→1+} Σ n μ(n) b^{−n} = −12 and lim_{b→1−} Σ n μ(n) b^n = −12.

**Status:** both are disproved. With x = 1/b and x = b respectively, the two conjectures say the same thing: F(t) := Σ_{n≥1} n μ(n) e^{−nt} → −12 as t → 0+. That limit does not exist. Open Math Agents has a Lean statement (`statements/oeis-a055615.lean`) but no proof.

## Proof

1. **The Mellin transform.** For t > 0 the series converges absolutely, and F(t) = O(e^{−t}) as t → ∞. For Re s > 2, Tonelli's theorem justifies swapping sum and integral, and

   M(s) := ∫_0^∞ F(t) t^{s−1} dt = Γ(s) Σ μ(n) n^{1−s} = Γ(s)/ζ(s−1).

2. **What a finite limit would give.** Suppose F(t) → L, finite, as t → 0+. Then F is bounded on (0, 1], so ∫_0^1 F(t)t^{s−1}dt converges absolutely and is analytic on Re s > 0. The part ∫_1^∞ is entire. Hence M(s) is analytic on Re s > 0. By the identity theorem, Γ(s)/ζ(s−1) would then be analytic on all of Re s > 0.

3. **The contradiction.** Let ρ = 1/2 + 14.13472…i be the first non-trivial zero of ζ. At s = 1 + ρ, which has Re s = 3/2 > 0, the factor 1/ζ(s−1) has a pole, while Γ(1+ρ) ≈ 7.73·10⁻⁹ − 2.32·10⁻⁹i is non-zero. So Γ(s)/ζ(s−1) has a pole there, contradicting step 2. ∎

The value −12 = 1/ζ(−1) is the residue of Γ(s)/ζ(s−1) at s = 0. Each zero ρ adds an oscillating term Γ(1+ρ)t^{−1−ρ}/ζ′(ρ) of size about t^{−3/2}. These terms are tiny for moderate t, which is why the conjecture looked right numerically. They dominate as t → 0.

## Numerics

`scripts/top1000/check_a055615.py` uses n ≤ 6·10⁶:

| t | F(t) |
|---|---|
| 10⁻² | −10.70 |
| 10⁻³ | −11.80 |
| 10⁻⁴ | −11.98 |
| 3·10⁻⁵ | −12.07 |
| 10⁻⁵ | −11.69 |
| 5·10⁻⁶ | −13.38 |

The departure from −12 for t ≲ 3·10⁻⁵ is the zero contribution. The script also prints the first zeta zero and Γ(1+ρ).
