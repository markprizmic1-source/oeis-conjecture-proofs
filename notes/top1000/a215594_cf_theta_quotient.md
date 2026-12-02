# A215594 — Bala's observations on the continued fractions of A(1/(2m))

**Status:** proved, for all four explicit claims (Peter Bala, Jun 10 2025). The general remark that these expansions "may be predictable" is made precise up to the 17th partial quotient.

## Statement

A(q) = f(−q,−q⁴)/f(q,q⁴) = Π_{k≥0} (1−q^{5k+1})(1−q^{5k+4})/((1+q^{5k+1})(1+q^{5k+4})) is the g.f. of A215594. Bala observed four things about the simple continued fraction of A(1/(2m)):

* the 4th partial denominator is 2m² − 1 (m ≥ 2);
* the 11th is 2(m² + m) (m ≥ 2);
* the 12th is 2(8m³ − 8m² + 6m − 3) (m ≥ 2);
* the 16th "becomes quasi-polynomial in m for m ≥ 5".

**Theorem.** For every integer m ≥ 2,

  A(1/(2m)) = [0; 1, m−1, 2, 2m²−1, 1, 1, m−1, 4m+2, m−1, 2, 2m(m+1), 2(8m³−8m²+6m−3), y₁₃], with y₁₃ > 1.

Moreover:

* for even m ≥ 6 the expansion continues m/2, 7, 1, (m−4)/2, 1, …;
* for odd m ≥ 5 it continues (m−1)/2, 1, 1, 1, 2, ….

In particular the 16th partial denominator is (m−4)/2 for even m ≥ 6 and 1 for odd m ≥ 5. This is a quasi-polynomial of period 2, as Bala predicted.

## Proof

A real number x has a continued fraction beginning [a₀; a₁, …, a_n] (with a₁, …, a_n positive integers) iff its complete quotient y_{n+1} = (p_{n−1} − q_{n−1}x)/(q_n x − p_n) satisfies y_{n+1} > 1; then the next quotient is ⌊y_{n+1}⌋. Here p_k, q_k are the convergents. They are polynomials in m because the claimed partial quotients are. So everything reduces to bounding y₁₃ (and, for the continuations, y₁₇).

1. **Coefficient bound.** On |q| = ½, |A| ≤ Π (1+2^{−a})/(1−2^{−a}) < 3.53 < 4, the product running over a ≡ 1, 4 (mod 5). So Cauchy gives |a_k| ≤ 4·2^k. With t = 1/(2m) this yields A(t) = Σ_{k<80} a_k t^k + R with |R| ≤ 8m^{−80}. The 80 coefficients are computed exactly.

2. **Small m (m ≤ 300).** For each m the interval [Σ − 8m^{−80}, Σ + 8m^{−80}] is mapped exactly, in rational arithmetic, to an interval for the complete quotient. In every case it lies in the required range: y₁₃ > 1; 1 < y₁₇ < 2 (even m ≥ 6); 2 < y₁₇ < 3 (odd m ≥ 5).

3. **Large m (m > 300).** Write N = p_{n−1} − q_{n−1}A and D = q_nA − p_n as Laurent series in t, multiplied by t^{deg}. Their coefficients below t⁸⁰ are exact; the rest are bounded by 8C(2t)⁸⁰ via |a_k| ≤ 4·2^k, where C is the coefficient sum of q. For t ≤ 1/602, the tail bounds that are monotone in t give:
   * y₁₃ = (1/(4t))·(1+θ₁)/(1+θ₂), with |θ₁| ≤ 8·10⁻¹² and |θ₂| ≤ 9·10⁻⁴. So y₁₃ ≈ m/2 > 1.
   * Even m: y₁₇ − 1 = (t²/2)(1+θ₁)/(1+θ₂), with |θ| ≤ 4·10⁻³. So 1 < y₁₇ < 2.
   * Odd m: y₁₇ − 2 = 4t(1+θ₁)/(1+θ₂), with |θ| ≤ 4·10⁻³. So 2 < y₁₇ < 3.

All the claimed partial quotients are positive integers in the stated ranges of m. ∎

The asymptotics also give a₁₃ = ⌊m/2⌋, since y₁₃ = m/2 + 1/4 + O(1/m).

## Verification

`scripts/top1000/check_a215594.py` carries out steps 1–3. It reports "ok" on all three ranges and prints the leading terms and the tail bounds quoted above.
