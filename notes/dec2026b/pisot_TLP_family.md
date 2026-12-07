# Pisot sequences T, L and P: the recurrences conjectured in ten entries hold

## Claims

A Pisot sequence starts from a(0) = x < a(1) = y and continues by rounding y_n = a(n−1)²/a(n−2) to an integer. The OEIS (see A008776) uses four rounding rules:

| rule | a(n) | equivalent condition on δ(n) = a(n) − y_n |
|---|---|---|
| E(x, y) | ⌊y_n + 1/2⌋ | −1/2 < δ(n) ≤ 1/2 |
| T(x, y) | ⌊y_n⌋ | −1 < δ(n) ≤ 0 |
| L(x, y) | ⌈y_n⌉ | 0 ≤ δ(n) < 1 |
| P(x, y) | ⌈y_n − 1/2⌉ | −1/2 ≤ δ(n) < 1/2 |

Ten entries state a linear recurrence for a T, L or P sequence that "holds at least up to n = 1000 (for A020750: 40000) but is not known to hold in general" (A021001: "Appears to satisfy"). Two of them also carry an empirical g.f. by Colin Barker with the same denominator.

| entry | sequence | conjectured recurrence |
|---|---|---|
| A018914 | T(2,5) | a(n) = 3a(n−1) − 2a(n−2) + a(n−3) − a(n−6) |
| A018920 | T(3,10) | a(n) = 3a(n−1) + a(n−2) − a(n−4) − a(n−5) − a(n−6) |
| A020745 | T(3,5) | a(n) = 2a(n−1) − a(n−2) + a(n−3) − a(n−4); g.f. (3 − x + x² − 2x³)/((1 − x)(1 − x − x³)) |
| A020749 | T(5,8) | a(n) = 2a(n−1) − a(n−2) + a(n−3) − a(n−4) |
| A020750 | T(5,9) | a(n) = 2a(n−1) − 2a(n−4) + a(n−5) |
| A020736 | L(5,8) | a(n) = 3a(n−1) − 3a(n−2) + 2a(n−3) − a(n−4) |
| A048580 | L(3,10) | a(n) = 4a(n−1) − 2a(n−2); g.f. (3 − 2x)/(1 − 4x + 2x²) |
| A048587 | L(6,10) | a(n) = 3a(n−1) − 3a(n−2) + 2a(n−3) − a(n−4) |
| A048589 | L(7,9) | a(n) = 2a(n−1) − a(n−2) + a(n−3) − a(n−4) |
| A021001 | P(2,9) | a(n) = 4a(n−1) + 2a(n−2) |

The warning in A010925 applies: T(5,21) satisfies a fifth-order recurrence for 26 terms and then needs order 2048. So these recurrences need proofs.

## Status: PROVED (all ten)

**Prior work.** N. J. A. Sloane proved the recurrences of the E sequences in this range with the PtoRv program of Ekhad, Sloane and Zeilberger (arXiv:1609.05570, 2016); that program is written for the E rule, and the T, L and P entries above were left as unproved. D. W. Boyd's paper "Linear recurrence relations for some generalized Pisot sequences" (1993) is cited in A018914 and A018920; we could not access it, and the entries still describe the recurrences as unproved. open-math-agents has Lean proofs for other Pisot entries (A020746, A021004, A021008, A021011, A048590, A048625, A277088, A277089, A278681, A278692, A278764), not for these ten. Our earlier note [a020748_a048582_pisot.md](../top1000/a020748_a048582_pisot.md) uses the same method for A020748 and A048582. A010919 (T(4,13), a recurrence of order 36) is not treated here: Sloane writes there that Boyd has proved it.

## Method

Let b(n) be the sequence defined by the conjectured recurrence, with its first d terms (d the order) taken from the Pisot sequence. Put

  D(n) = b(n)·b(n−2) − b(n−1)²,  R(n) = D(n)/b(n−2) = b(n) − b(n−1)²/b(n−2).

If R(n) lies in the rule's interval (table above) for every n ≥ 2, then b(n) is the rounded value of b(n−1)²/b(n−2) at every step, so b is the Pisot sequence, by induction on n. We check this exactly, in integer arithmetic, for 2 ≤ n < 2000, and bound it analytically for n ≥ 2000.

**The tail.** The characteristic polynomial χ is squarefree in all ten cases, so b(n) = Σ cᵢθᵢⁿ over its roots, and

  D(n) = Σ_{i<j} cᵢcⱼ(θᵢθⱼ)^(n−2)(θᵢ − θⱼ)².

In every case χ has one real root θ₀ > 1; the root 1 (for the eight entries of order ≥ 4); and all other roots strictly inside the unit circle, except for A020750 (below). Dividing by b(n−2) = c₀θ₀^(n−2)(1 + ε(n)):

  R(n) = (L* + η(n)) / (1 + ε(n)),  L* = c₁(θ₀ − 1)²  (c₁ the coefficient of the root 1),

where |η(n)| and |ε(n)| are bounded by explicit sums of terms (|θᵢ|/θ₀)^(n−2), |θⱼ|^(n−2) and |θᵢθⱼ|^(n−2)/θ₀^(n−2), all decreasing in n. So R(n) → L*, and L* lies strictly inside the rule's interval with a wide margin.

The roots of unity are found exactly as roots of the cyclotomic factors of χ (only the root 1 occurs). The other roots are located by mpmath.polyroots at 80 digits, with its error bound below 10⁻⁶⁰. The closed form is checked against b(n) near n = 2000.

**A020750 (Salem case).** Here χ = (x − 1)(x⁴ − x³ − x² − x + 1). The quartic is reciprocal and has the smallest Salem number of degree 4, θ₀ = 1.7220838…, as a root. Its roots are θ₀, 1/θ₀ and a pair z, z̄ on the unit circle: being reciprocal, a non-real root off the circle would bring four non-real roots. The pair contributes 2·Re(c_z z^(n−2)(θ₀ − z)²) to the limit. This term does not converge, since z is not a root of unity, but its absolute value is at most 2|c_z||θ₀ − z|² = 0.37813. With L* = −0.52141 from the root 1, R(n) stays in [−0.89954, −0.14327] ⊂ (−1, 0] for n ≥ 2000. Since the angle of z is an irrational multiple of π, R(n) comes arbitrarily close to both ends of this range. This explains why the recurrence holds so long and why a bound on the pair, not a limit, is needed.

**Second order (A048580, A021001).** For b(n) = r₁b(n−1) − q·b(n−2) one has D(n+1) = q·D(n), so D(n) = q^(n−2)·D(2) exactly.

- A048580 (L(3,10)): q = 2 and D(2) = 34·3 − 10² = 2, so R(n) = 2^(n−1)/b(n−2) > 0. It is below 1 for n < 2000 by the exact check, and tends to 0 because 2 < θ₀ = 2 + √2.
- A021001 (P(2,9)): q = −2 and D(2) = 40·2 − 9² = −1, so R(n) = −(−2)^(n−2)/b(n−2), with alternating sign. At n = 2, R(2) = −1/2: here 9²/2 = 40.5 is a tie, and the rule P rounds it down to 40, which the interval [−1/2, 1/2) allows. For n ≥ 3, |R(n)| = 2^(n−2)/b(n−2) < 1/2 (exactly for n < 2000, and because 2 < θ₀ = 2 + √6 beyond).

## Results

| entry | rule | θ₀ | other roots (max modulus) | limit of R(n) | R(n) for n ≥ 2000 | rule's interval |
|---|---|---|---|---|---|---|
| A018914 | T(2,5) | 2.3052239 | 1; 0.9701 | −0.425902 | −0.425902 ± 10⁻²⁶ | (−1, 0] |
| A018920 | T(3,10) | 3.2660004 | 1; 0.7469 | −0.513476 | −0.513476 ± 10⁻²⁵³ | (−1, 0] |
| A020745 | T(3,5) | 1.4655712 | 1; 0.8260 | −0.216757 | −0.216757 ± 10⁻¹⁶⁶ | (−1, 0] |
| A020749 | T(5,8) | 1.4655712 | 1; 0.8260 | −0.216757 | −0.216757 ± 10⁻¹⁶⁶ | (−1, 0] |
| A020750 | T(5,9) | 1.7220838 (Salem) | 1; e^(±iφ); 0.5807 | none (quasi-periodic) | [−0.899534, −0.143276] | (−1, 0] |
| A020736 | L(5,8) | 1.7548777 | 1; 0.7549 | 0.569840 | 0.569840 ± 10⁻²⁴⁴ | [0, 1) |
| A048580 | L(3,10) | 3.4142136 | 0.5858 | 0⁺ | (0, 10⁻⁴⁶⁴) | [0, 1) |
| A048587 | L(6,10) | 1.7548777 | 1; 0.7549 | 0.569840 | 0.569840 ± 10⁻²⁴⁴ | [0, 1) |
| A048589 | L(7,9) | 1.4655712 | 1; 0.8260 | 0.650270 | 0.650270 ± 10⁻¹⁶⁶ | [0, 1) |
| A021001 | P(2,9) | 4.4494897 | −0.4495 | 0, alternating | |R| < 10⁻⁶⁹⁴ | [−1/2, 1/2) |

In every case the exact check for 2 ≤ n < 2000 passes and the tail interval lies inside the rule's interval, so each conjectured recurrence holds for all n. Barker's g.f.s for A020745 and A048580 have the proved recurrence as denominator and match the first terms, so they hold too.

θ₀ = 1.4655712… (A020745, A020749, A048589) is the real root of x³ − x² − 1, and θ₀ = 1.7548777… (A020736, A048587) is the real root of x³ − 2x² + x − 1; in these cases χ = (x − 1)·(cubic).

## Verification

`scripts/dec2026b/pisot_TLP_family.py` computes the Pisot sequence and the recurrence sequence to n = 2000 and compares them exactly. It factors χ, locates its roots with error bounds, computes the coefficients cᵢ and the tail bounds at n = 2000, and checks that the resulting interval for R(n) lies inside the rule's interval. It treats the Salem pair of A020750 and the second-order cases as described above, and checks Barker's two g.f.s.
