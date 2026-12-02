# A294115: Hanna's conjectures on exp(Σ L(n)xⁿ/n) with Σ L(n)xⁿ/n! = Reversion(log G)

**Conjectures (P. D. Hanna, 2017).** Let G be a series with G(0) = G'(0) = 1, and define L(n) by Σ_{n≥1} L(n) xⁿ/n! = Series_Reversion(log G(x)).
- **(C1)** If G has integer coefficients, then exp(Σ_{n≥1} L(n) xⁿ/n) also has integer coefficients.
- **(C2)** If G = 1 + x·G^m, then exp(Σ_{n≥1} L(n) xⁿ/n) = (1 + m x)/(1 + (m−1) x).

OMA formalizes (C2) as oeis-a294115.lean, with no proof yet.

**Status.** Both are proved below.

## Proof

Write g = G − 1 = x + O(x²). Since g(x) = e^{log G(x)} − 1, the reversion of log G is

  H(y) = g^{−1}(e^y − 1),

where g^{−1} is the compositional inverse of g.

**(C2).** If G = 1 + x·G^m, then g(x) = x·(1+g)^m, so g^{−1}(z) = z/(1+z)^m. Hence

  H(y) = (e^y − 1)e^{−my} = e^{(1−m)y} − e^{−my},  so L(n) = (1−m)ⁿ − (−m)ⁿ.

Then Σ L(n) xⁿ/n = log(1 + m x) − log(1 − (1−m) x), and exponentiating gives (1 + m x)/(1 + (m−1) x). ∎

**(C1).** Since g ∈ x + x²Z[[x]], its inverse g^{−1} = Σ_k h_k z^k has integer coefficients h_k with h₁ = 1. From (e^y − 1)^k = Σ_n k!·S(n,k)·yⁿ/n!,

  L(n) = Σ_{k=1}^{n} h_k·k!·S(n,k),  where k!·S(n,k) = Σ_{j=0}^{k} (−1)^{k−j} C(k,j)·jⁿ.

Each sequence n ↦ jⁿ satisfies the Gauss congruences Σ_{d|n} μ(d)·j^{n/d} ≡ 0 (mod n) (count of aperiodic necklaces), and integer linear combinations preserve them. So L(n) satisfies the Gauss congruences.

By the classical criterion (Dold), an integer sequence a(n) satisfies the Gauss congruences iff exp(Σ a(n) xⁿ/n) = Π_k (1 − x^k)^{−c_k} with c_k = (1/k)·Σ_{d|k} μ(k/d)·a(d) ∈ Z. Hence exp(Σ L(n) xⁿ/n) ∈ Z[[x]]. ∎

Since G(x) = 1 + x/A(x) is an integer series whenever A is, the integrality of A294115 itself follows by induction on the coefficients.

## Verification

`scripts/top1000/check_a294115.py` checks, with exact rational series to x¹³:
- (C1) for 30 random integer series G, including the formula L(n) = Σ h_k k! S(n,k);
- (C2) for m = 0..6, including L(n) = (1−m)ⁿ − (−m)ⁿ;
- the self-referential DATA of A294115.
