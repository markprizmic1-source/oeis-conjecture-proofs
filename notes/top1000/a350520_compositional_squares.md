# A350520: compositional squares over F₂ — the odd case

**Bonus item.** Rank 1908 in the December 2026 ranking, so outside the top 1000. This is a **partial** result.

**Sequence.** a(m) is the number of distinct polynomials f(f(x)), where f runs over the 2^m monic polynomials of degree m in F₂[x]. The terms are 1, 1, 3, 8, 14, 32, 60, 128, 248, …

**Conjecture (in the entry; Pfoertner's equivalent form is the open-math-agents statement `oeis-a350520.lean`).**
- a(2n+1) = 2^{2n+1} for n ≥ 1.
- a(2n) = 4^n − 2^{n−1} for n ≥ 1.

**Status.**
- **Odd case proved** for every n ≥ 1.
- **Even case:** proved that a(2n) ≤ 4^n − 2^{n−1}. Equality is equivalent to the statement that the only collisions are the pairs described below. That statement is verified for 2n ≤ 12, and the OEIS data confirm the count up to 2n = 16. A general proof of equality is open here.

## Odd m ≥ 3: f ∘ f determines f

Write f = x^m + Σ_{i<m} a_i x^i and f(x)^m = x^{m²}(1 + u)^m with u = Σ_{i=1}^{m} a_{m−i} x^{−i}.

In f∘f = f^m + Σ_{i<m} a_i f^i, every term a_i f^i with i ≤ m − 1 has degree ≤ m² − m.

**Coefficients a_{m−1}, …, a_1.** For 1 ≤ j ≤ m − 1, the coefficient of x^{m²−j} in f∘f comes from f^m alone:

  [x^{m²−j}] f∘f = [x^{−j}](1+u)^m = m·a_{m−j} + P_j(a_{m−1}, …, a_{m−j+1}),

where P_j collects the products of two or more factors of u. Since m is odd, m·a_{m−j} = a_{m−j} in F₂. So a_{m−1}, a_{m−2}, …, a_1 are read off successively.

**Coefficient a_0.** At degree m² − m, two terms contribute: f^m gives m·a_0 + P_m(a_{m−1}, …, a_1), and a_{m−1}·f^{m−1} gives a_{m−1}·1. No other term reaches this degree. So a_0 is determined as well.

Hence f ↦ f∘f is injective on monic polynomials of odd degree m ≥ 3, and a(m) = 2^m. (For m = 1, f∘f = x for both choices of f, so a(1) = 1.) ∎

## Even m = 2n: the upper bound

**The colliding family.** Let S be the set of monic f of degree 2n with f(x+1) = f(x) + 1.
- **Description.** Over F₂ the polynomials fixed by x ↦ x + 1 are exactly the polynomials in x² + x. So S consists of the f = x + G(x² + x) with G monic of degree n, and |S| = 2^n.
- **Each f ∈ S collides with f + 1.** We have (f+1)∘(f+1) = f(f(x)+1) + 1 = f(f(x)) + 1 + 1 = f∘f.
- **Pairing.** S is closed under f ↦ f + 1, so it splits into 2^{n−1} disjoint pairs. This gives a(2n) ≤ 4^n − 2^{n−1}.
- **Converse.** If g = f + 1 and f∘f = g∘g, then f(y+1) + f(y) = 1 as polynomials, because the identity holds at y = f(x) and f is nonconstant. So the pairs {f, f+1} with f ∈ S are exactly the collisions that differ by a constant.

**What remains.** Equality a(2n) = 4^n − 2^{n−1} needs one more fact: if f∘f = g∘g with deg(f + g) ≥ 1, then f = g. Exhaustive search confirms this for 2n ≤ 12. Every collision found is a pair {f, f+1} with f ∈ S, and the image sizes 3, 14, 60, 248, 1008, 4064 match the data. A proof attempt by Newton polygons over F₂((1/x)) runs into possible cancellations among the leading terms, so the even case stays open here.

## Check

`scripts/top1000/check_a350520.py` checks the following:
- It enumerates f∘f for m ≤ 12 and confirms that the image sizes equal the OEIS terms.
- For odd m it confirms there are no collisions and reconstructs f from f∘f with the triangular procedure above.
- For even m it confirms that the collisions are exactly the pairs {f, f+1}, f ∈ S, with |S| = 2^{m/2}.

## Suggested OEIS edit

Add: "a(2n+1) = 2^(2n+1) for n >= 1 is true: for odd m the coefficients of x^(m^2-1), …, x^(m^2-m) of f(f(x)) determine f successively. For even m = 2n, the 2^n polynomials with f(x+1) = f(x) + 1 (that is, f = x + G(x^2+x)) collide in pairs {f, f+1}, so a(2n) <= 4^n - 2^(n-1). Equality holds for 2n <= 16 and is open in general."
