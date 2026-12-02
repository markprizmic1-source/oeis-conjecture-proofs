# A260481: a(n)² divides a(n+1)

**Bonus item.** Rank 1248 in the December 2026 ranking, so outside the top 1000.

**Sequence.** a(n) is the field discriminant of z_n = f(f(⋯f(1)⋯)) (n applications), where f(x) = [x; x, x, …] = (x + √(x² + 4))/2. The terms are 1, 5, 725, 494613125, …

**Conjecture (in the entry).** a(n)² divides a(n+1) for n ≥ 1.

**Status.** Proved below, for every n ≥ 0. As a by-product, every a(n) is odd, because 2 is inert in each field.

## Proof

Let z_0 = 1, z_n = f(z_{n−1}) and K_n = Q(z_n).

**1. The fields form a tower.** The number z = f(y) is the positive root of z² − yz − 1 = 0, since [y; y, y, …] = y + 1/z. So z_{n−1} = z_n − 1/z_n lies in K_n. Hence K_{n−1} ⊆ K_n, and [K_n : K_{n−1}] ≤ 2.

**2. An explicit polynomial.** Set P_0(x) = x − 1 and P_n(x) = x^{2^{n−1}}·P_{n−1}(x − 1/x).

If P_{n−1} is monic of degree 2^{n−1}, then each term x^{2^{n−1}}(x − 1/x)^j = x^{2^{n−1}−j}(x² − 1)^j with j ≤ 2^{n−1} is a polynomial. So P_n is a monic integer polynomial of degree 2^n.

Its roots are exactly the x with x − 1/x a root of P_{n−1}. In particular P_n(z_n) = 0.

Examples: P_1 = x² − x − 1 and P_2 = x⁴ − x³ − 3x² + x + 1.

**3. P_n is irreducible mod 2.** Over F̄₂ put w_0 = 1 and let w_k be a root of x² + w_{k−1}x + 1 for k ≥ 1. So w_1 is a root of x² + x + 1. In characteristic 2, w_k + 1/w_k = w_{k−1}, so induction gives P̄_k(w_k) = 0.

We show [F₂(w_k) : F₂] = 2^k by induction. Write F_k = F₂(w_k). The case k = 1 holds because x² + x + 1 is irreducible over F₂.

- The quadratic x² + bx + 1 with b ≠ 0 is irreducible over a finite field F of characteristic 2 iff Tr_{F/F₂}(1/b²) = 1. To see this, substitute x = by: y² + y = 1/b² is solvable iff the trace is 0 (Artin–Schreier).
- Assume the claim for k ≥ 1. Then 1/w_k = w_k + w_{k−1}. The element w_{k−1} lies in F_{k−1}, which has index 2 in F_k. So Tr_{F_k/F₂}(w_{k−1}) = Tr_{F_{k−1}/F₂}(2w_{k−1}) = 0.
- The two roots of x² + w_{k−1}x + 1 sum to w_{k−1}, so Tr_{F_k/F_{k−1}}(w_k) = w_{k−1}. By transitivity, Tr_{F_k/F₂}(w_k) = Tr_{F_{k−1}/F₂}(w_{k−1}) = ⋯ = Tr_{F₄/F₂}(w_1) = w_1 + w_1² = 1.
- Therefore Tr_{F_k/F₂}(1/w_k²) = Tr_{F_k/F₂}(1/w_k) = 1. So x² + w_k x + 1 is irreducible over F_k, and [F_{k+1} : F₂] = 2^{k+1}.

So P̄_n has a root of degree 2^n = deg P_n over F₂, which means P̄_n is irreducible. A monic integer polynomial whose reduction mod 2 is irreducible is irreducible over Q. Hence [K_n : Q] = 2^n and [K_n : K_{n−1}] = 2.

Because P̄_n is irreducible, and in particular squarefree, Dedekind's criterion shows that 2 does not divide the index [O_{K_n} : Z[z_n]]. So 2O_{K_n} factors like P̄_n, which means 2 is inert in K_n.

**4. K_n is totally real.** If y is real, then both roots of z² − yz − 1 are real, because the discriminant is y² + 4 > 0. By induction every root of P_n is real. So the sign (−1)^{r₂} of disc(K_n) is +1, and a(n) = disc(K_n) > 0.

**5. Conclusion.** For a tower L ⊇ K of number fields, d_L = d_K^{[L:K]}·N_{K/Q}(𝔡_{L/K}) (Neukirch, *Algebraic Number Theory*, III.2.10). With L = K_{n+1}, K = K_n and [L:K] = 2:

  a(n+1) = a(n)²·N_{K_n/Q}(𝔡_{K_{n+1}/K_n}).

This gives a(n)² | a(n+1). The quotient is the norm of the relative discriminant: 29, 941, 969581 = 521·1861, 1014556267661, …

The integer 2 never divides a(n), since 2 is unramified (step 3). ∎

## Check

`scripts/top1000/check_a260481.py` (PARI via cypari2) verifies the following:
- P_n is monic of degree 2^n and irreducible mod 2 for n ≤ 12, and totally real for n ≤ 9.
- z_n is a root of P_n for n ≤ 8.
- nfdisc(P_n) reproduces the OEIS terms a(1..4).
- a(n−1)² | a(n) holds for every listed term, including the OEIS a(5), which has 59 digits.

## Suggested OEIS edit

Add a comment: "The divisibility conjecture is true: Q(f^(n)(1)) ⊂ Q(f^(n+1)(1)) is a quadratic extension. The defining polynomial is irreducible mod 2, so the degree is 2^n and 2 is inert. Hence a(n+1) = a(n)^2·N(𝔡) by the tower formula for discriminants." Link to this note.
