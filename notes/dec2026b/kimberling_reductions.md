# Kimberling's polynomial reductions: 33 empirical generating functions

Clark Kimberling's entries A192142–A192475 reduce a sequence of polynomials p(n, x) by a substitution x² → x + v; the definition is in A192232. Repeatedly replacing x² by x + v leaves a(n) + b(n)·x, the remainder of p(n, x) modulo x² − x − v. The "0-sequence" or "constant term" is a(n), and the "1-sequence" or "coefficient of x" is b(n). For a sequence b(0), b(1), …, the polynomials are p(n, x) = b(0) + b(1)x + … + b(n)xⁿ.

In 2012 Colin Barker attached an "Empirical g.f." to most of these entries.

- Charles R. Greathouse IV confirmed the one in A192232, Jonathan Carroll the one in A192304, and Rafał Wiktorowicz the one in A192245.
- open-math-agents has Lean proofs for 43 entries of the family (A192238, A192240, A192248–A192253, A192255, A192338, A192344, …).
- We prove the remaining 33.

## Method

The remainder of p(n, x) modulo x² − x − v agrees with p(n, x) at both roots r₁, r₂ = (1 ± √(1+4v))/2. So p(n, rᵢ) = a(n) + b(n)·rᵢ for i = 1, 2. Let G(x, t) = Σₙ p(n, x)·tⁿ be the bivariate generating function of the family. Then, exactly:

- Σ b(n)·tⁿ = (G(r₁, t) − G(r₂, t))/(r₁ − r₂);
- Σ a(n)·tⁿ = (r₁·G(r₂, t) − r₂·G(r₁, t))/(r₁ − r₂).

Each right side is symmetric in r₁ and r₂, so it is a rational function of t with rational coefficients. In every case below we computed it, checked it against all the terms the entry lists (which fixes the indexing), and simplified its difference from Barker's g.f. to 0. The proof is symbolic, not a comparison of finitely many terms.

The bivariate generating functions are:

- **"k-sequence of reduction of b"**: G = B(xt)/(1 − t), where B(y) = Σ b(k)·y^k. The sequences b(k), for k ≥ 0, are:

  | Name in the entry | b(k) |
  |---|---|
  | triangular | (k+1)(k+2)/2 |
  | (n²) | (k+1)² |
  | (n³) | (k+1)³ |
  | tetrahedral | (k+1)(k+2)(k+3)/6 |
  | hexagonal | (k+1)(2k+1) |
  | pentagonal | (k+1)(3k+2)/2 |
  | (n²+n+1) | k² + k + 1 |
  | (3n−1) | 3k + 2 |
  | (3n−2) | 3k + 1 |

- **Chebyshev U_n**: G = 1/(1 − 2xt + t²).
- **the polynomials of A157751**: G = (1 + xt)/(1 − 2t − x²t²) (Bala's o.g.f. in A157751).
- **((x+c)ⁿ + (x−c)ⁿ)/2**, for c = 1 and c = 2: G = ½(1/(1 − (x+c)t) + 1/(1 − (x−c)t)).
- **1 + xⁿ + x²ⁿ, 1 + xⁿ + x^(2n+1), 1 + xⁿ + x^(2n+2) and 1 + x^(n+1) + x^(2n)**: sums of three geometric series.
- **the polynomials of A162516** (for A192345, see below): G = (1 − xt)/(1 − 2xt + (x² − x − 4)t²).

## Entries proved (33)

| Substitution | Entries |
|---|---|
| x² → x + 1 | A192142, A192143, A192144, A192145, A192146, A192235, A192244, A192246, A192247, A192254, A192256, A192257, A192299, A192309, A192310, A192311, A192312, A192313, A192337, A192345, A192352, A192353, A192354, A192471, A192472, A192474, A192475 |
| x² → x + 2 | A192339, A192355, A192356, A192465 |
| x² → x + 3 | A192468, A192469 |

## Misprints in A192344 and A192345

The names of A192344 and A192345 say "n-th polynomial at A161516". A161516 is a q-series. The polynomials are the Binet-form polynomials ((x + d)ⁿ + (x − d)ⁿ)/2 with d = √(x + 4), which form A162516. The Mathematica program in A192344 uses exactly these.

A192345 is also named "Constant term", but it is the coefficient of x. The example in A192344 reads "A192344=(1,0,5,4,...) and A192345=(1,1,2,17...)", and the program takes Coefficient[…, x, 1]. The data 0, 1, 2, 17, 48, 245, … are the x-coefficients of the reductions of p(0), p(1), …. With these two corrections, Barker's g.f. for A192345 is proved as above.

## Verification

`scripts/dec2026b/kimberling_reductions.py` recomputes the 32 bivariate-g.f. identities symbolically with SymPy, after checking 14 listed terms of each entry. The A192345 identity is computed separately, in the same way, in the same script.
