# A181905 — Howroyd's multiplicative formula: proved

**Status:** independent proof; not counted as new. An Open Math Agents Lean proof of this conjecture landed at 10:10 UTC on 2 Dec, during this run but before this note was finished, so the entry is ledgered as prior art. The argument here is different: the cubic theta function b(q)³ is an Eisenstein series, shown with Sturm's bound in a two-dimensional space of modular forms, and the formula then follows immediately.
**Check:** `scripts/top1000/check_a181905.py` (all three statements through q^399).

## Claim (A. Howroyd, Aug 05 2018)

The coefficients a(n) of (b(q^3)^3 - b(q)^3)/9 form a multiplicative sequence with:
- a(3^e) = 0;
- a(p^e) = (p^(2e+2) - 1)/(p^2 - 1) for p ≡ 1 (mod 3);
- a(p^e) = (1 - (-p^2)^(e+1))/(p^2 + 1) for p ≡ 2 (mod 3).

Here b(q) = η(q)^3/η(q^3) is the cubic AGM theta function.

## Proof

Let χ = (-3/·), and put σ_χ(n) = Sum_{d|n} χ(d) d^2.

**Step 1: b(q)^3 = 1 - 9 Sum_{n>=1} σ_χ(n) q^n.** (This is the identity of Borwein–Borwein–Garvan.)

- **b(q)^3 is modular.** b(q)^3 = η(τ)^9/η(3τ)^3 is a holomorphic η-quotient of weight 3 on Γ0(3) with character χ. The Gordon–Hughes–Newman conditions hold: 1·9 + 3·(-3) = 0 ≡ 0 (mod 24), 3·9 + 1·(-3) = 24 ≡ 0 (mod 24), and the orders at the cusps 0 and ∞ are 8/24 and 0, both nonnegative.
- **The Eisenstein series is in the same space.** Because χ is primitive mod 3 and χ(-1) = -1 = (-1)^3, the series -B_{3,χ}/6 + Sum_n σ_χ(n) q^n lies in M_3(Γ0(3), χ). Here B_{3,χ} = 9(B_3(1/3) - B_3(2/3)) = 2/3. Multiplying by -9 gives E := 1 - 9 Sum_n σ_χ(n) q^n.
- **Sturm's bound.** For M_3(Γ0(3), χ) the bound is (3/12)·[SL_2(Z):Γ0(3)] = 1. Both b(q)^3 and E start 1 - 9q, so b(q)^3 = E.

**Step 2: the coefficients.** From Step 1,

    (b(q^3)^3 - b(q)^3)/9 = Sum_n σ_χ(n) q^n - Sum_m σ_χ(m) q^(3m).

The divisors of 3m that are prime to 3 are those of m, so σ_χ(3m) = σ_χ(m). Hence a(n) = σ_χ(n) for 3 ∤ n, and a(n) = 0 for 3 | n.

**Step 3: multiplicativity.** σ_χ is multiplicative, with σ_χ(p^e) = Sum_{i=0..e} (χ(p) p^2)^i. This gives the two geometric sums in the claim, and the factor [3 ∤ n] gives a(3^e) = 0. QED.
