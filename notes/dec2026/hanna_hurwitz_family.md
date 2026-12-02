# Hanna's e.g.f. congruences: the Hurwitz fixed-point method

**Entries covered:** A231619, A231899, A232694, A232695, A232686, A233319, A233860.

## Method
Write a sequence a(n) through its e.g.f. A(x) = Σ a(n)xⁿ/n!. These sequences form the **Hurwitz ring**:

- the product is binomial convolution;
- d/dx is a left shift;
- for g with g(0) = 0, the divided powers g^{[k]} = g^k/k! have integer coefficients, by the recursion (g^{[k]})' = g'·g^{[k−1]}.

So composition A(g) = Σ a(k) g^{[k]} and products all make sense over Z/m.

Each equation A' = R(A) below determines a(n+1) from a(0), …, a(n) by integer polynomials. So it has a unique solution mod m, and that solution is (a(n) mod m).

**Fixed-point lemma.** Let s be the truncation of a mod m (values for n ≤ N, zero after). If s' ≡ R(s) holds coefficientwise mod m, then a(n) ≡ 0 mod m for all n > N.

When R is built from finitely supported pieces, R(s) has explicit bounded support. The check is then finite and is done in exact integer arithmetic mod m. For A233860, only the terms j < J survive mod m in Π 1/(1 − Aⁿ) = Σ p(j)·j!·A^{[j]}, where J is the least j with j! ≡ 0 mod m.

**Negative control.** For A231619 the false claim "≡ 0 mod 81 for n ≥ 31" fails the check at n = 30, as it should.

## Constant residues, by hand
For A' = A(x·A'^d), take A ≡ eˣ (all coefficients 1). Then

  n![xⁿ] exp(x·e^{dx}) = Σ_k C(n,k)(dk)^{n−k}.

- Mod d, only the k = n term survives, giving 1.
- If d is even, the term with n − k = 1 is d·n(n−1) ≡ 0 mod 2d. Every term with n − k ≥ 2 is divisible by d², hence by 2d.

So eˣ is a fixed point, and:

- a(n) ≡ 1 mod 3 for **A231899** (d = 3);
- a(n) ≡ 1 mod 8 for **A232694** (d = 4);
- a(n) ≡ 1 mod 5 for **A232695** (d = 5);
- a(n) ≡ 1 mod 2 for **A233860**, where A ≡ eˣ − 1: A^j ≡ 0 mod 2 for j ≥ 2, so RHS ≡ 1 + A = A'.

## Results
Each line was checked rigorously with `scripts/dec2026/hurwitz_fixedpoint_run.py`.

| Entry | Equation | Proved |
|---|---|---|
| A231619 | A' = A(xA') | all 4 conjectures; also mod 8 for n ≥ 18, mod 16 for n ≥ 26, mod 32 for n ≥ 34 |
| A231899 | A' = A(xA'³) | mod 2 (n≥4), ≡1 mod 3, mod 5 (n≥5), mod 100 (n≥10), mod 4 (n≥10), mod 8 (n≥18); 2^k for n ≥ 8k−6 with k ≤ 5 |
| A232694 | A' = A(xA'⁴) | both: mod 3 (n≥3), ≡1 mod 8 |
| A232695 | A' = A(xA'⁵) | ≡1 mod 5; mod 2, 4, 8 at the stated n; 2^k for n ≥ 8k−6 with k ≤ 5 |
| A232686 | A' = A(xA')² | mod 2 (n≥2), mod 4 (n≥4), mod 8 (n≥5); 2^k for n ≥ 2k−1 with k ≤ 10 |
| A233319 | A' = A(xA')³ | mod 2, 4, 8 at the stated n; 2^k for n ≥ 8k−6 with k ≤ 5; mod 3 (n≥2), 9 (n≥5), 27 (n≥7), 81 (n≥10); 3^k for n ≥ 3k−2 with k ≤ 8; mod 13 (n≥13) |
| A233860 | A' = Π 1/(1−Aⁿ) | a(n) odd; 5^k for n ≥ 5k−2 with k ≤ 4; 7^k for n ≥ 7k with k ≤ 3 |

## Still open
- The **all-k** statements (2^k, 3^k, 5^k, 7^k for every k). Each k is a finite check, but a uniform proof is not done.
- A232686: a(2n) ≡ 2ⁿ mod 2^{n+1}.
- A232696 (A' = A(x/A')): x/A' is not finitely supported, so the finite check does not apply.

## Addendum: A231866
**A231866** (A' = A(x·A'²)) states a(n) ≡ 1 mod 4. This is the d = 2 case of the even-d lemma in "Constant residues, by hand": eˣ is a fixed point mod 2d = 4.
