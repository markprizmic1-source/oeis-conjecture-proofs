# A194530: rigid interval posets with 2 maximal elements

**Sequence.** a(n) = [yⁿ z²] W(y,z), where W is defined by

  W(y,z) = z + z·(W(y, y+z+yz) − W(y,z)).

Data: 0, 1, 3, 9, 32, 132, 623, 3314, …

**Conjectures (P. Bala, Aug 2023).** With t = 1/(1+x) and (t;t)_n = Π_{i=1}^n (1 − t^i), the g.f. A(x) = Σ a(n) xⁿ equals

1) Σ_{n≥0} n·(t;t)_n, and
2) (1/2)·Σ_{n≥0} n(n+1)·t^{n+1}·(t;t)_n.

**Status.** Both forms are proved below. The proof combines a short functional-equation computation with the identity F₁ = F₃ of Andrews–Jelínek ("On q-series identities related to interval orders", Theorem 2.1, arXiv:1309.6669). That identity is the Kitaev–Remmel / Levande / Yan / Zagier g.f. for interval orders by number of maximal elements. In the variables a = 1 − y, t = 1 − x it reads, as formal power series,

  (AJ)  Σ_{n≥0} (a;t)_n = Σ_{n≥0} (t/a)^{n+1}·(t;t)_n.

## Proof

**Step 1: solving the functional equation.** Put u = 1 + z, a = 1/u, t = 1/(1+y), and σ(z) = y + z + yz, so that 1 + σ(z) = (1+y)(1+z). The equation reads

  W(y,z) = (1 − a)·(1 + W(y, σ(z))).

The map W ↦ (1 − a)(1 + W∘σ) raises the (y,z)-adic order of a difference by one, so it is a contraction with a unique fixed point. The OEIS iteration W ← z + z(W∘σ − W), started from 1, converges to the same fixed point for the same reason.

Since (a;t)_k = (1−a)(at;t)_{k−1} and at = 1/(1 + σ(z)), the series Σ_{k≥1} (a;t)_k satisfies the equation. Each factor 1 − a t^j is O(y, z), so the series converges. Hence

  W(y,z) = Σ_{k≥1} (a;t)_k.

**Step 2: form 2.** By (AJ),

  W = Σ_{n≥0} ((1+z)/(1+y))^{n+1}·(t;t)_n − 1.

(Substituting y_AJ = 1 − a = z/(1+z) and x_AJ = 1 − t is legitimate in formal power series, because both have no constant term.) The coefficient of z² is

  Σ_n C(n+1, 2)·t^{n+1}·(t;t)_n,

which is form 2.

**Step 3: form 1.** Expand in ε = 1 − a = z/(1+z), so z = ε + ε² + …. Write H_n = Σ_{i=1}^n t^i/(1 − t^i). From W = Σ_k ε·Π_{i=1}^{k−1}(1 − t^i + ε t^i):
- [ε¹]W = Σ_n (t;t)_n;
- [ε²]W = Σ_n (t;t)_n·H_n.

Hence [z²]W = Σ_n (t;t)_n·(H_n − 1).

Now differentiate (AJ) in a at a = t. Using ∂_a (a;t)_n |_{a=t} = −t^{−1}(t;t)_n H_n, this gives

  Σ_n (t;t)_n H_n = Σ_n (n+1)(t;t)_n.

(Formally, set a = t(1 − δ) and compare the δ¹ coefficients.) Therefore [z²]W = Σ_n n·(t;t)_n, which is form 1. ∎

As a by-product, [z¹]W = Σ_n (t;t)_n = Σ_n (n+1) t^{n+1} (t;t)_n. This is the A138265 g.f. (rigid interval posets with one maximal element).

## Verification

`scripts/top1000/check_a194530.py` works with exact bivariate series modulo y^14, z^17. It checks:
- the OEIS iteration reproduces the DATA;
- the product-form solution;
- both of Bala's forms;
- (AJ) to that order.
