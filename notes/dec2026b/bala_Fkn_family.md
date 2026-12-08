# Bala's series F with a(n) = [xⁿ] F(x)^{Kn} for products of binomial coefficients (18 entries)

## Claims

In 2016–2019 Peter Bala added the same kind of formula to 18 entries whose terms are products of central-type binomial coefficients. Each says that a(n) = [xⁿ] F(x)^{K·n} for an explicit K, where F(x) = 1 + x + … "appears to have integer coefficients". A typical line, from A006480, reads:

> a(n) = binomial(2*n,n)*binomial(3*n,n) = ... = \[x^n](F(x)^(6*n)), where F(x) = 1 + x + 2*x^2 + 14*x^3 + 127*x^4 + 1364*x^5 + 16219*x^6 + ... appears to have integer coefficients.

Four entries (A008978, A186420, A268554, A307618) also state that E(x) = exp((1/K)·Σ_{n≥1} a(n)xⁿ/n) appears to have integer coefficients.

The entries, the factors a(n) = Π_i C(k_i n, n), and K:

| entry | a(n) | k₁, k₂, … | K |
|---|---|---|---|
| A002894 | C(2n,n)² | 2, 2 | 4 |
| A006480 | (3n)!/n!³ | 2, 3 | 6 |
| A002897 | C(2n,n)³ | 2, 2, 2 | 8 |
| A188662 | C(3n,n)² | 3, 3 | 9 |
| A000897 | (4n)!/((2n)! n!²) | 3, 4 | 12 |
| A184423 | (2n)!(3n)!/n!⁵ | 2, 2, 3 | 12 |
| A186420 | C(2n,n)⁴ | 2, 2, 2, 2 | 16 |
| A001451 | (5n)!/((3n)! n!²) | 4, 5 | 20 |
| A008977 | (4n)!/n!⁴ | 2, 3, 4 | 24 |
| A268554 | C(4n,2n)·C(3n,n)·C(2n,n) | 4, 3, 3 | 36 |
| A273628 | (7n)!/((5n)! n!²) | 7, 6 | 42 |
| A307618 | C(4n,2n)·C(2n,n)³ | 4, 3, 2, 2 | 48 |
| A001460 | (5n)!/((2n)! n!³) | 5, 4, 3 | 60 |
| A273629 | (9n)!/((7n)! n!²) | 9, 8 | 72 |
| A001421 | (6n)!/(n!³(3n)!) | 6, 5, 4 | 120 |
| A008978 | (5n)!/n!⁵ | 2, 3, 4, 5 | 120 |
| A008979 | (6n)!/n!⁶ | 2, …, 6 | 720 |
| A071549 | (7n)!/n!⁷ | 2, …, 7 | 5040 |

For A268554 and A307618 we use C(4n,2n)·C(2n,n) = (4n)!/((2n)! n!²) = C(4n,n)·C(3n,n).

**Prior work.** For two of the 18 entries there are earlier proofs. In open-math-agents, Daniel Whorlow's Lean proof for A307618 covers the integrality of F and E (and Bala's supercongruences), and the Lean proof for A186420 covers the integrality of E, from which that of F follows by Step 3 below. R. Blanco Gómez (Zenodo record 23433600, Oct 2026) proves Bala's supercongruence towers for A008978, A184423, A186420, A307618 and others, and lists the integrality statements as open. We found no proof of the integrality claims for the other 16 entries in the entries themselves, in open-math-agents, in the OEIS Open results, in Fried's arXiv:2607.24832, or by a web search.

Both facts used below are classical; Gorodetsky (arXiv:1805.01254, §3, Propositions 3.1 and 3.3) reviews them, including the consequence of Lagrange inversion that [uⁿ]f(u)ⁿ satisfies the Gauss congruences for f ∈ ℤ[[u]] with f(0) = 1. That alone gives the congruences for a(n), but the theorem needs them for a(n)/K, which is what Step 1 supplies.

## Status: PROVED (all 18 entries, and the four E(x) claims; new for 16 entries, independent for A186420 and A307618)

**Theorem.** Let k₁, …, k_r ≥ 1 be integers, K = Π k_i, and a(n) = Π_i C(k_i n, n). Then:

1. E(x) = exp(Σ_{n≥1} (a(n)/K)·xⁿ/n) has integer coefficients;
2. the unique series F with F(0) = 1 and [xⁿ]F(x)^{Kn} = a(n) for all n ≥ 1 has integer coefficients. In fact F(w) = E(x(w)), where x(w) is the compositional inverse of w = x·E(x)^K.

## Proof

**Fact A (Lagrange).** For H(t) ∈ 1 + tℚ[[t]], let w = w(x) solve w = x·H(w). Then

  exp(Σ_{n≥1} ([tⁿ]H(t)ⁿ)·xⁿ/n) = w/x.

This follows from Lagrange–Bürmann applied to log H(w) = log(w/x): [xⁿ] log H(w) = (1/n)[t^{n−1}] H′H^{n−1} = (1/n)[tⁿ]Hⁿ.

**Fact B (Gauss congruences).** For an integer sequence (c(n)), exp(Σ c(n)xⁿ/n) ∈ ℤ[[x]] if and only if c(mp^s) ≡ c(mp^{s−1}) (mod p^s) for all primes p and all m, s ≥ 1 (Stanley, EC2, Exercise 5.2(a)). The termwise product of two sequences with this property has it too, since

  c(N)d(N) − c(N′)d(N′) = c(N)(d(N) − d(N′)) + d(N′)(c(N) − c(N′)).

**Step 1: one binomial.** Take H(t) = (1+t)^k. Then [tⁿ]Hⁿ = C(kn, n), and w_k = x(1 + w_k)^k has integer coefficients. By Fact A, exp(Σ C(kn,n)xⁿ/n) = w_k/x = (1 + w_k)^k. Taking k-th roots,

  exp(Σ_{n≥1} C(kn−1, n−1)·xⁿ/n) = 1 + w_k ∈ ℤ[[x]],

because C(kn, n)/k = C(kn−1, n−1). By Fact B, c_k(n) = C(kn−1, n−1) satisfies the Gauss congruences.

**Step 2: the product.** a(n)/K = Π_i c_{k_i}(n) is a product of such sequences. So it satisfies the Gauss congruences, and E(x) ∈ ℤ[[x]] by Fact B. This proves part 1.

**Step 3: F.** The coefficient f_n of F enters [xⁿ]F^{Kn} as K·n·f_n plus terms in f₁, …, f_{n−1}, so F exists and is unique (over ℚ). Put H = F^K and w = x·H(w). By Fact A,

  w/x = exp(Σ a(n)xⁿ/n) = E(x)^K.

Since F(w)^K = H(w) = w/x = E(x)^K and both F(w) and E(x) have constant term 1, F(w) = E(x). Now w = x·E(x)^K lies in x + x²ℤ[[x]], so its inverse x(w) lies in w + w²ℤ[[w]], and F(w) = E(x(w)) ∈ ℤ[[w]]. ∎

## A misprint in A307618

In **A307618** the displayed series reads F(x) = 1 + x + 110x² + 32219x³ + **133400606**x⁴ + 6735458262x⁵ + …. The coefficient of x⁴ is 13400606: a digit 3 has been doubled. With 13400606 the series reproduces a(n) for all n; with the printed value it does not. The displayed E(x) in the same entry is correct. Blanco Gómez (Zenodo record 23433600) noted this misprint first; the snapshot of 7 Dec 2026 still shows it.

## Verification

`scripts/dec2026b/bala_Fkn_family.py` checks, for each of the 18 entries:

- that Π_i C(k_i n, n) reproduces the listed terms;
- that F computed from its defining property has integer coefficients to x²⁵ and agrees with every displayed coefficient (except the A307618 misprint, which is checked separately);
- that E has integer coefficients to x²⁵;
- that F(w) = E(x(w)) to x²⁵;
- for the four entries that display E(x), that the displayed coefficients are correct.

It also checks Step 1 directly for k ≤ 9 to x⁴⁰.
