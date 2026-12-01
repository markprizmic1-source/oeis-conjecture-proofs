# A058265: Bala's product formula for the tribonacci constant

Status: **proved** (1 Dec 2026). The proof is short and rests on classical facts about Weber modular functions. Scripts in this folder: `num.py` (numerical check, 220 digits) and `exact.py` (exact resultants, sympy).

## Statement

Peter Bala's conjecture on OEIS A058265 (30 May 2026) is written as "( A(exp(Pi*sqrt(11))*A(exp(Pi/sqrt(11))) )/sqrt(2)". Here A(x) = ∏_{n≥0}(1+x^{2n+1})/(1−x^{2n+1}) is the g.f. of A080054.

A(x) only converges for |x| < 1, so the arguments must be read as e^{−π√11} and e^{−π/√11}; the parentheses on the OEIS page are also misplaced. In this reading the identity holds to 219 digits (`num.py`). With the corrected exponents:

**Theorem.** Let t = 1.839286755… be the real root of t³ = t² + t + 1. Then

  A(e^{−π√11}) · A(e^{−π/√11}) / √2 = t.

Moreover, both sides equal 𝔣(√−11)³/2, where 𝔣 is Weber's function and 𝔣(√−11) = 1.5436890126… is the real root of x³ − 2x² + 2x − 2.

## Notation (Weber)

Let q = e^{2πiτ}, Im τ > 0. Weber's three functions are

- 𝔣(τ) = q^{−1/48} ∏_{n≥1}(1 + q^{n−1/2}),
- 𝔣₁(τ) = q^{−1/48} ∏_{n≥1}(1 − q^{n−1/2}),
- 𝔣₂(τ) = √2 q^{1/24} ∏_{n≥1}(1 + qⁿ).

We use these standard facts (Weber, *Lehrbuch der Algebra* III, §34; Yui–Zagier, Math. Comp. 66 (1997), §1):

- **(W1)** 𝔣𝔣₁𝔣₂ = √2.
- **(W2)** 𝔣(−1/τ) = 𝔣(τ) and 𝔣₁(−1/τ) = 𝔣₂(τ).
- **(W3)** 𝔣(τ+1) = ζ₄₈^{−1}𝔣₁(τ), where ζ₄₈ = e^{2πi/48}. This follows at once from the product: q^{1/2} ↦ −q^{1/2}.
- **(W4)** 𝔣₁(2τ)𝔣₂(τ) = √2. This is immediate from the products and Euler's identity ∏(1+qⁿ)∏(1−q^{2n−1}) = 1.
- **(W5)** j(τ) = (𝔣₂(τ)²⁴ + 16)³ / 𝔣₂(τ)²⁴.
- **(H)** j((1+√−11)/2) = −32³ = −2¹⁵. This is classical, since Q(√−11) has class number 1.

## Proof

**Step 1: reduce the product to 𝔣(√−11).** Put τ = √−11, so e^{πiτ} = e^{−π√11} = q^{1/2}. Then

  A(e^{−π√11}) = ∏(1+q^{n−1/2})/(1−q^{n−1/2}) = 𝔣(τ)/𝔣₁(τ).

Similarly, e^{−π/√11} = e^{πiτ′} with τ′ = i/√11 = −1/τ. So

  A(e^{−π/√11}) = 𝔣(τ′)/𝔣₁(τ′) = 𝔣(τ)/𝔣₂(τ),  by (W2).

Multiplying and using (W1):

  A(e^{−π√11}) A(e^{−π/√11}) = 𝔣(τ)² / (𝔣₁(τ)𝔣₂(τ)) = 𝔣(τ)³/√2.

Hence the left side of the Theorem equals **𝔣(√−11)³/2**.

**Step 2: the 24th power of 𝔣(√−11) is algebraic.** Let τ₀ = (−1+√−11)/2, so √−11 = 2τ₀ + 1. By (W3) and then (W4),

  𝔣(√−11) = ζ₄₈^{−1}𝔣₁(2τ₀) = ζ₄₈^{−1}√2 / 𝔣₂(τ₀).

Taking 24th powers, and using ζ₄₈^{−24} = −1:

  𝔣(√−11)²⁴ = −2¹² / X,  where X := 𝔣₂(τ₀)²⁴.

By (W5) and (H), since j(τ₀) = j(τ₀ + 1), X satisfies (X+16)³ + 2¹⁵X = 0. Substituting X = −2¹²/Y and clearing denominators shows that Y := 𝔣(√−11)²⁴ is a root of

  P(Y) = (Y − 256)³ − 2¹⁵Y² = Y³ − 33536Y² + 196608Y − 16777216.

**Step 3: identify the root.** Let W(x) = x³ − 2x² + 2x − 2. The exact resultant computation (`exact.py`) gives

  Res_x(W(x), Y − x²⁴) = P(Y).

So the roots of P are exactly x_i²⁴, where x_i runs over the three roots of W. Now:

- P has exactly one real root, Y₀ = 33530.151….
- W has exactly one real root, x₀ = 1.5436890127…. Since x₀²⁴ is real, x₀²⁴ = Y₀.
- 𝔣(√−11) is a convergent product of positive reals, so it is real and positive, and its 24th power is a real root of P. Hence 𝔣(√−11)²⁴ = Y₀ = x₀²⁴.
- Since both are positive, 𝔣(√−11) = x₀.

(The numerical value 𝔣(√−11)²⁴ = 33530.1513… agrees, as a sanity check only.)

**Step 4: tribonacci.** The exact computation also gives Res_x(W(x), 2y − x³) = 8(y³ − y² − y − 1). So x₀³/2 is a root of the tribonacci cubic, and it is real, so it equals t.

Combining Steps 1–4: A(e^{−π√11})A(e^{−π/√11})/√2 = 𝔣(√−11)³/2 = x₀³/2 = t. ∎

## Remarks
- **Hidden structure.** In effect the identity says 𝔣(√−11)³ = 2t. Here 𝔣(√−11) generates the ring class field of discriminant −44 (h(−44) = 3), and x³ − 2x² + 2x − 2 is the Weber class polynomial for D = −44. Wikipedia's "Tribonacci constant" article already notes that a cubic tied to t is the Weber class polynomial for this discriminant and mentions the related j-invariant near-identity. So the identity is a repackaging of a classical class-invariant value, and the proof above is routine.
- **Equivalent forms.**
  - In Ramanujan's notation G_n = 2^{−1/4}𝔣(√−n), so t = 2^{−1/4}G₁₁³.
  - Via the eta product, t = (1/2)(e^{π√11/24} ∏_{n≥1}(1 + e^{−π√11(2n−1)}))³.
- **The OEIS statement needs correcting:** use exp(−Pi*sqrt(11)) and exp(−Pi/sqrt(11)), and fix the parentheses.

## Priority check (1 Dec 2026)
- The OEIS page marks this as a conjecture, with no proof link. None of its 24 %H links concern modular functions. The Piezas link ("Tribonacci constant and Pi") is the most likely to contain an equivalent η/𝔣 formula, but I could not fetch it, because further page fetches were blocked pending approval.
- **Assessment:** the exact product identity is probably not stated anywhere. The equivalent fact 𝔣(√−11)³ = 2t is almost certainly known in substance (Weber's tables, Ramanujan's G₁₁, and Wikipedia's class-polynomial remark).
- **Value: about 1.5/10.** The proof is complete and rigorous, modulo the cited classical facts (W1)–(W5) and (H).
