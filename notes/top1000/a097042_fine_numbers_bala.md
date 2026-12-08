# A097042 — Bala's conjectural g.f. for twice Fine's numbers L(n)

**Status:** proved (Peter Bala's conjecture of Feb 19 2021). It follows from two formulas that the OEIS already lists without proof (V. Jovovic's g.f. for A026832, and the comment a(n) = 2·A026832(n), which is Fine's identity); this note proves both from classical identities (Euler, Rogers–Fine, Watson). The "[Fine]" formula printed in A026832 is wrong as stated; the correct form is given at the end.

## Statement

Write (x;q)_n for the q-Pochhammer symbol and

* φ(−q) = 1 + 2 Σ_{m≥1} (−1)^m q^{m²} = (q;q)_∞/(−q;q)_∞,
* J(q) = Σ_{n≥1} (−1)^n q^{n(3n+1)/2}/(1+q^n), the g.f. of A096661 (Fine's numbers J(n)),
* f(q) = Σ_{n≥0} q^{n²}/(−q;q)_n², Ramanujan's third-order mock theta function.

A097042 is defined by the g.f. (1 + 4J(q))/φ(−q). Bala conjectured that this equals

  B(q) = 1 + 2 Σ_{n≥1} q^{n(n+1)/2} / ((1+q^n)(q;q)_n).

**Theorem.** B(q) = (−q;q)_∞ f(q) = (1 + 4J(q))/φ(−q). Moreover B(q) = 1 + 2 Σ_{n≥1} L(n) qⁿ, where L(n) = A026832(n) is the number of partitions of n into distinct parts with odd least part.

## Proof

**Step 1 (an entire function).** Let g_k = 2(−1)^k q^{k(k+1)/2}/((q;q)_k (1+q^k)) and G(t) = Σ_{k≥0} g_k t^k. For |q| < 1 this is entire in t. Euler's identity (tq;q)_∞ = Σ_k (−1)^k q^{k(k+1)/2} t^k/(q;q)_k gives, coefficient by coefficient,

  G(t) + G(tq) = 2 (tq;q)_∞.                                   (1)

Since g_0 = 1, B(q) = G(−1).

**Step 2 (G at t = −q).** For |t| < 1 put V(t) = Σ_{n≥0} tⁿ/(−q;q)_n. Because 1/(−q;q)_{n−1} = (1+qⁿ)/(−q;q)_n, we get (1−t)V(t) = 2 − V(tq). So H(t) = (t;q)_∞ V(t), analytic for |t| < 1, also satisfies H(t) + H(tq) = 2(tq;q)_∞. Equation (1) fixes every Taylor coefficient (h_k (1+q^k) = 2\[t^k](tq;q)_∞), so H = G on |t| < 1. At t = −q:

  G(−q) = (−q;q)_∞ W,  where W = V(−q) = Σ_{n≥0} (−1)ⁿ qⁿ/(−q;q)_n.

**Step 3 (W + f = 2).** The Rogers–Fine identity with a = 0 reads Σ tⁿ/(bq;q)_n = Σ bⁿ tⁿ q^{n²}/((bq;q)_n (t;q)_{n+1}). With b = −1 and t = −q it gives

  W = Σ_{n≥0} b_n,  b_n = q^{n²+n}/((−q;q)_n (−q;q)_{n+1}).

Let a_n = q^{n²}/(−q;q)_n² (so f = Σ a_n) and T_n = q^{n²}(1+qⁿ)/(−q;q)_n². Then

  T_n − T_{n+1} = a_n [(1+qⁿ) − q^{2n+1}/(1+q^{n+1})] = a_n (1+qⁿ+q^{n+1})/(1+q^{n+1}) = a_n + b_n.

The sum telescopes; T_0 = 2 and T_n → 0, so f + W = 2.

**Step 4.** Put t = −1 in (1): B = G(−1) = 2(−q;q)_∞ − G(−q) = (−q;q)_∞ (2 − W) = (−q;q)_∞ f(q).

**Step 5 (Watson).** Watson's identity (the rank generating function at x = −1) gives

  f(q) = (2/(q;q)_∞) Σ_{n∈ℤ} (−1)ⁿ q^{n(3n+1)/2}/(1+qⁿ).

The terms for n and −n are equal, and the n = 0 term is 1/2. So the sum is 1/2 + 2J(q), and (q;q)_∞ f(q) = 1 + 4J(q). Hence

  B = (−q;q)_∞ (1 + 4J)/(q;q)_∞ = (1 + 4J)/φ(−q). ∎

**Combinatorial form.** Let E and O be the g.f.s of nonempty partitions into distinct parts with even and with odd least part. Then

  (−q;q)_∞ W = Σ_n (−1)ⁿ qⁿ (−q^{n+1};q)_∞ = (−q;q)_∞ + (E − O) = 1 + 2E,

because (−q;q)_∞ = 1 + E + O. Therefore B = 2(1 + E + O) − (1 + 2E) = 1 + 2O. This proves the comment a(n) = 2·A026832(n) (n ≥ 1) in A097042 and Jovovic's g.f. Σ_{k≥1} x^{k(k+1)/2}/((1+x^k)(x;x)_k) for A026832.

## Correction for A026832

The formula labelled "[Fine]" in A026832 reads

  (1 + Σ_{n≥1} a(n)qⁿ)(1 + 2Σ_{m≥1}(−1)^m q^{m²}) = Σ_{n≥1} (−1)ⁿ q^{(3n²+n)/2}/(1+qⁿ).

Its constant terms are 1 and 0, so it is false as printed. The correct identity (the theorem above) is

  (1 + 2Σ_{n≥1} a(n)qⁿ)(1 + 2Σ_{m≥1}(−1)^m q^{m²}) = 1 + 4Σ_{n≥1} (−1)ⁿ q^{(3n²+n)/2}/(1+qⁿ).

## Verification

`scripts/top1000/check_a097042.py` checks each step exactly modulo q^160: the Rogers–Fine specialisation, f + W = 2, Watson's identity, B = (−q;q)_∞ f, B·φ(−q) = 1 + 4J, agreement with the 56 listed terms of A097042, B = 1 + 2·(g.f. of A026832), and that the printed A026832 formula fails while the corrected one holds.

## References

* N. J. Fine, *Basic Hypergeometric Series and Applications*, AMS Math. Surveys 27 (1988): the Rogers–Fine identity, and Fine's numbers L(n), J(n).
* G. N. Watson, The final problem: an account of the mock theta functions, J. London Math. Soc. 11 (1936), 55–80.
