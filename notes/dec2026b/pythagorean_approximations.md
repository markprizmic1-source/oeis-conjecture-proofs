# Pythagorean approximations (A195500 family): 16 empirical generating functions

Kimberling's entries A195499–A195612 list primitive Pythagorean triples (a(n), b(n), c(n)) with b(n)/a(n) → r, using Peter Shiu's construction as programmed by Peter J. C. Moses (see A195500 and A195550):

1. take the convergents p/q of x = r + √(1 + r²);
2. reduce (p² − q²)/(2pq) to lowest terms b/a;
3. set c = √(a² + b²).

In 2012 and 2015 Colin Barker added "Empirical g.f." formulas to many of them. We prove the following 16.

| r | x | Entries |
|---|---|---|
| √3 | 2 + √3 | A195499 (a), A195503 (b) |
| 1/2 | (1 + √5)/2 | A195547 (a), A195548 (b) |
| 3/2 | (3 + √13)/2 | A195552 (c) |
| 5/2 | (5 + √29)/2 | A195555 (c) |
| 1/3 | (1 + √10)/3 | A195558 (c) |
| 2/3 | (2 + √13)/3 | A195561 (c) |
| 1/4 | (1 + √17)/4 | A195563 (b), A195564 (c) |
| 5/4 | (5 + √41)/4 | A195567 (c) |
| 7/4 | (7 + √65)/4 | A195568 (a), A195569 (b), A195570 (c) |
| 1/5 | (1 + √26)/5 | A195573 (c) |
| 4/5 | (4 + √41)/5 | A195612 (c) |

**Status: PROVED** (A195548 with an index correction; see below).

## Proof

x is a quadratic irrational, so its continued fraction is eventually periodic, with pre-period t and period ℓ.

**The convergents.** Let M be the product of the matrices [[a_j, 1], [1, 0]] over one period. Every cyclic shift of this product has the same trace T and determinant (−1)^ℓ. By Cayley–Hamilton, both the numerators p_k and the denominators q_k satisfy

y(k + 2ℓ) = T·y(k + ℓ) − (−1)^ℓ·y(k) for k ≥ t − 1.

**The gcd.** The convergents are coprime, so gcd(p² − q², 2pq) is 2 when p and q are both odd and 1 otherwise. The pair (p_k, q_k) mod 2 is moved by the period matrix in GL₂(F₂), whose order divides 6. So the gcd is periodic in k with period dividing L = 6ℓ.

**The recurrence.** a, b and c are quadratic forms in (p_k, q_k) divided by this periodic gcd. Hence, along each residue class mod L, each of them satisfies the order-3 recurrence with characteristic polynomial

R(X) = (1 − μX^L)(1 − sX^L + X^(2L)).

Here λ₁ and λ₂ are the eigenvalues of M, s = λ₁¹² + λ₂¹², and μ = (det M)⁶. So the whole sequence satisfies R for k ≥ t + 1.

**The comparison.** Barker's g.f. N/D gives a sequence satisfying the recurrence with characteristic D. Both sequences therefore satisfy the recurrence with characteristic lcm(R, D) beyond a computable start. They agree on the first deg lcm(R, D) + deg N + 3L + t + 12 terms (between 56 and 204 terms here), so they agree for every n.

## Corrections

**A195548.** Barker's g.f. x(3 + 5x + 8x² − 12x³ + 20x⁴ + x⁶ − x⁷)/(1 − 17x³ − 17x⁶ + x⁹) generates a(2), a(3), …, that is, Σ a(n+1)·xⁿ. The entry has offset 1 and a(1) = 0. The g.f. for the sequence as indexed is x times the printed one.

**A195564.** The name says "Hypotenuses of primitive Pythagorean triples in A195561 and A195562". For r = 1/4 the legs are A195562 and A195563 (A195561 is the hypotenuse sequence for r = 2/3; see the table in A195500). The g.f. holds for the sequence as listed.

## Verification

`scripts/dec2026b/pythagorean_approximations.py` computes the continued fractions exactly, rebuilds all 16 sequences from the definition, derives R from the period matrix, and checks the required number of terms against each g.f. It also checks R itself on every computed term.
