# Peter Bala's q-series "exponent" conjectures (A039825, A054925, A132411, A165718, A174114, A266883, A268539)

Prepared 1 Dec 2026. Scripts: `verify.py` (computes every series to q^599), `check.py` (compares exponent sets with the sequences and checks the closed forms below coefficient by coefficient).

## Status

| A-number | Conjecture (Bala) | Status |
|---|---|---|
| A174114 | Σ_{n≥1} qⁿ ∏_{k≥2n}(1−q^k) has exponents = A174114, all coefficients +1 | **Proved here** (Thm 1) |
| A266883 | Σ_{n≥1} qⁿ ∏_{k≥2n−1}(1−q^k) has exponents = A266883, all coefficients +1 | **Proved here** (Thm 2) |
| A039825 | Σ_{n≥1} q^{3n} ∏_{k≥2n}(1−q^k): exponents = A039825 minus its first term | **Proved here** (Thm 3) |
| A054925 | Σ_{n≥0} q^{3n} ∏_{k≥2n+1}(1−q^k): exponents = A054925 minus its first term | **Proved here** (Thm 4); not on the original list, found by the grep |
| A132411 | Σ_{n≥0} q^{2n} ∏_{k≥2n+2}(1−(−q)^k) = 1 + q³ + q⁸ + … | **Proved here in corrected form** (Thm 5). The series equals Σ_{m≥1} q^{m²−1}. Its exponents are {0, 3, 8, 15, …}, so the literal statement fails for the term a(1) = 1. |
| A268539 | Σ_{n≥0} qⁿ/(−q;q)_{2n+1}: exponents = A268539 | **Not proved.** Verified to q^599; all coefficients ±1. |
| A165718 | x/(1+x) + Σ_{n≥1} (−1)ⁿ x^{2n−1}/∏_{k=1}^{n+1}(1+x^{2k−1}): exponents = A165718 | **Not proved.** Verified to x^599; reduced to a quadratic-exponent sum (§5). |

### Priority check
- I read the OEIS entries for all seven A-numbers (%C and %H, 1 Dec 2026). None marks the conjecture as proved, and none links a proof.
- In A268539 a separate %C gives the *true* theta identity Σ q^{2n(n+1)}(q^{2n+2};q)_∞ = f(q,q⁷)(q⁸;q⁸)_∞/(−q;q)_∞. It has the same exponent set as Bala's series but different signs, and it is not Bala's conjecture.
- I searched arXiv and the web for Lost Notebook / Andrews–Berndt (§9.3 false-theta identities with (−q;q)_{2n+1}), Andrews–Warnaar partial theta, Berndt–Kim–Yee (JCTA 2010), Su (arXiv:2609.07245) and Li–Wang (arXiv:2610.19956).
  - None of these states the A268539 or A165718 sums.
  - The Lost Notebook p. 13 identities have extra numerators such as (q;q²)ₙ.
- Theorems 1–5 are elementary consequences of Euler's and Gauss's identities. They are new as statements about these OEIS conjectures, but the method is classical, so the novelty is modest (value ~2).

## Tools

- **(E) Euler.** As formal power series, Σ_{m≥0} x^m/(q;q)_m = 1/(x;q)_∞. Hence

  Σ_{n≥0} x^{2n}/(q;q)_{2n} = ½[1/(x;q)_∞ + 1/(−x;q)_∞],  Σ_{n≥0} x^{2n+1}/(q;q)_{2n+1} = ½[1/(x;q)_∞ − 1/(−x;q)_∞].

- **(G) Gauss.**
  - ψ(p) := Σ_{m≥0} p^{T_m} = (p²;p²)_∞/(p;p²)_∞, where T_m = m(m+1)/2.
  - φ(−r) := (r;r)_∞/(−r;r)_∞ = 1 + 2Σ_{m≥1}(−1)^m r^{m²}.

Throughout, q = p², so (q;q)_∞ = (p²;p²)_∞ and (x;q)_∞ = (x;p²)_∞. All series are formal power series in p (or q), and every substitution used is legitimate for formal power series.

We also use (q^a;q)_∞ = (q;q)_∞/(q;q)_{a−1}, and write

E(p) = Σ_{T_m even} p^{T_m} = ½[ψ(p) + ψ(−p)],  O(p) = Σ_{T_m odd} p^{T_m} = ½[ψ(p) − ψ(−p)].

T_m is even iff m ≡ 0, 3 (mod 4).

From (G) with p² = q:
- (q;q)_∞/(±p;q)_∞ = ψ(±p);
- (q;q)_∞/(±p³;q)_∞ = (1 ∓ p)ψ(±p).

## Theorem 1 (A174114)

**Statement.** Σ_{n≥1} qⁿ(q^{2n};q)_∞ = Σ_{T_m odd} q^{(T_m+1)/2}.

**Proof.** Write qⁿ = p·p^{2n−1}. Then

LHS = (q;q)_∞ Σ_{n≥1} qⁿ/(q;q)_{2n−1} = p(q;q)_∞ · ½[1/(p;q)_∞ − 1/(−p;q)_∞] = p·O(p),

and p·p^{T} = q^{(T+1)/2}. ∎

**Consequence.** A000124(m) = T_m + 1, so (T_m+1)/2 runs exactly over the even central polygonal numbers divided by 2. The values are strictly increasing in m, so every coefficient is +1 and the exponent set is A174114.

## Theorem 2 (A266883)

**Statement.** Σ_{n≥1} qⁿ(q^{2n−1};q)_∞ = Σ_{T_m even} q^{1+T_m/2}.

**Proof.** LHS = q(q;q)_∞ Σ_{k≥0} p^{2k}/(q;q)_{2k} = q·E(p). ∎

**Consequence.**
- For m = 4j: 1 + T_m/2 = j(4j+1) + 1.
- For m = 4j+3: 1 + T_m/2 = (j+1)(4j+3) + 1 = μ(4μ+1) + 1 with μ = −(j+1).

So the exponents are {μ(4μ+1)+1 : μ ∈ ℤ} = A266883, each with coefficient +1.

## Theorem 3 (A039825)

**Statement.** Σ_{n≥1} q^{3n}(q^{2n};q)_∞ = Σ_{m≥2, T_m odd} q^{(T_m+3)/2} − Σ_{m≥2, T_m even} q^{(T_m+4)/2}.

**Proof.** Write q^{3n} = p³(p³)^{2n−1}. By (E) and (G),

LHS = p³ · ½[(1−p)ψ(p) − (1+p)ψ(−p)] = p³[O(p) − p·E(p)].

The m = 0 term of −p⁴E and the m = 1 term of p³O are −q² and +q², so they cancel. No other collision is possible: one would need T_i = T_j + 1 with T_i odd and T_j even, and consecutive triangular numbers differ by 1 only for (T_1, T_0). ∎

**Consequence.**
- For m ≡ 1, 2 (mod 4): (T_m+3)/2 = (m²+m+6)/4 = ⌊(m²+m+8)/4⌋.
- For m ≡ 0, 3 (mod 4): (T_m+4)/2 = (m²+m+8)/4.

So the exponents are {⌊(m²+m+8)/4⌋ : m ≥ 2} = {a(n) : n ≥ 2} for A039825 (offset 1). That is exactly "apart from the first term". The signs follow the pattern + − − + by m mod 4.

## Theorem 4 (A054925)

**Statement.** Σ_{n≥0} q^{3n}(q^{2n+1};q)_∞ = Σ_{T_m even} q^{T_m/2} − Σ_{T_m odd} q^{(T_m+1)/2}.

**Proof.** LHS = (q;q)_∞ Σ_n p^{6n}/(q;q)_{2n} = ½[(1−p)ψ(p) + (1+p)ψ(−p)] = E(p) − p·O(p). ∎

**Consequence.** The exponent is ⌈m(m+1)/4⌉ = A054925(m+1), which is strictly increasing for m ≥ 0, so there are no cancellations. The exponent set is A054925 without its duplicated first term a(0) = a(1) = 0.

## Theorem 5 (A132411, corrected)

**Statement.** Σ_{n≥0} q^{2n} ∏_{k≥2n+2}(1 − (−q)^k) = Σ_{m≥1} q^{m²−1}.

**Proof.** Put r = −q. The left side is R(r) = Σ_n r^{2n}(r^{2n+2};r)_∞. Then

R = (r;r)_∞ Σ_n r^{2n}/(r;r)_{2n+1} = r^{−1}(r;r)_∞ · ½[1/(r;r)_∞ − 1/(−r;r)_∞]   (by (E) with x = r)
 = (1/2r)[1 − φ(−r)] = −Σ_{m≥1}(−1)^m r^{m²−1}.

At r = −q the sign is (−1)^{m+1}(−1)^{m²−1} = (−1)^{m²+m} = +1. ∎

**Consequence.** The exponents are {0, 3, 8, 15, …} = {a(n) : n ≠ 1} for A132411. The data term a(1) = 1 does **not** occur, so the conjecture should read "apart from a(1) = 1".

## §5 The open two (A268539, A165718)

**A268539.**
- Verified: Σ_{n≥0} qⁿ/(−q;q)_{2n+1} = Σ_{s>0} χ(s) q^{(s²−25)/48}, where χ(s) = +1 for s ≡ 5, 11 (mod 24) and −1 for s ≡ 13, 19 (mod 24). Checked through q^599.
  - χ is odd under s ↦ −s, so this is a *false* theta function of Rogers type.
- G(z) := Σ zⁿ/(−q;q)_{2n+1} satisfies (1−z)G(z) = 2 − (1+q)G(zq²) − qG(zq⁴), and this equation determines G uniquely as a power series in z.
- G(q³) is also a ±1 series (1 − q + q² − q⁵ + q⁶ − q¹⁰ + …), but G(q^{2k+1}) for k ≥ 2 is not, so the plain uniqueness argument over z = q^{2k+1} has no ready closed form to compare against.
- Liu's ₃φ₂ transformation with (a, b, β) = (1, ∞, 0) gives inner sums with no closed form. A Bailey-pair search relative to a = q with β_n = 1/((q;q²)_n(−q;q)_{2n+1}) gives no closed-form α_n.

**A165718.**
- The series equals q^{−1}Σ_{n≥0}(−q²)ⁿ/(−q;q²)_{n+1} + (q−1)/q.
- Rogers–Fine (base q², a = 0, b = −q, t = −q²) turns Σ_{n≥0}(−q²)ⁿ/(−q;q²)_{n+1} into Σ_{n≥0} q^{2n²+3n}/(−q;q)_{2n+2}.
- The conjecture is therefore equivalent to

  Σ_{n≥0} q^{2n²+3n}/(−q;q)_{2n+2} = 1 − q + Σ_{m≥2} (q^{(3m²−m)/2−1} − q^{(3m²+m)/2−1}),

  a false theta of pentagonal type. This form belongs to the Lost Notebook (−q;q)_{2n+1} family, and a Liu/Andrews-transformation proof in the style of arXiv:1801.07956 is the natural next step.
- Exponents: k(k+7)/6 = (3m² ∓ m)/2 − 2 with m = j+1 (k = 3j or 3j−1). The sign is + on the (3m²−m)/2 branch and − on the (3m²+m)/2 branch, for every m ≥ 2. Verified through x^599.
