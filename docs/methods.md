# Methods

Most of the proofs in this repository use a handful of recurring techniques. This page names each one and points to a representative write-up, so you can read one carefully and skim the rest.

## Reduction mod p of a functional equation
Suppose a sequence is defined by a functional equation whose triangular recursion has a unit leading coefficient mod p. Then its reduction mod p is the *unique* solution of the reduced equation, so exhibiting any solution over F_p is a proof. Over F₂ the useful solutions are often additive (sums of x^{2^k}), and composition of additive series becomes multiplication of their symbols. This settles most "a(n) is odd iff …" conjectures.
- Representative: [A273958, A376230, A373310](../notes/dec2026/A273958_A376230_A373310_A027876.md)
- Further batches: [functional_eq_parity_batch2.md](../notes/dec2026/functional_eq_parity_batch2.md), [legendre_parity_batch_dec2.md](../notes/dec2026/legendre_parity_batch_dec2.md)

## Finite automata and transfer matrices (Hardin's "empirical" recurrences)
Many of R. H. Hardin's entries count arrays whose rows or windows satisfy a local rule. Each such count is accepted by a finite automaton with S states, so its generating function is rational with denominator degree at most S. An empirical recurrence of order d (valid for n > n₀) is therefore *proved* by checking it up to n = d + S + n₀ + O(1). We compute S exactly and run that check.
- Representative: [hardin_window_family.md](../notes/dec2026/hardin_window_family.md)
- Also: [hardin_neighbor_family_transfer.md](../notes/dec2026/hardin_neighbor_family_transfer.md), [hardin_linear_triangles.md](../notes/dec2026/hardin_linear_triangles.md) (a shape-translation lemma for linear formulas)

## Hurwitz series and fixed points (Hanna's e.g.f. congruences)
If n![xⁿ]F is integral, the e.g.f. lives in the ring of Hurwitz series. A congruence "a(n) ≡ 0 mod m for n ≥ N" becomes an invariant set under a Picard iteration, sometimes after rescaling by a ramified uniformizer (π² = 2, π³ = 3).
- Representative: [A232686.md](../notes/dec2026/A232686.md)
- Also: [hanna_hurwitz_family.md](../notes/dec2026/hanna_hurwitz_family.md), [A231619.md](../notes/dec2026/A231619.md)

## Legendre and digit automata (factorial-ratio integrality)
Integrality of u(n/2), u(n/3), … reduces, prime by prime, to an inequality between sums of floor functions. A digit automaton over residue classes modulo the lcm of the denominators handles all primes at once.
- Representative: [bala_halfinteger_factorial_ratios.md](../notes/dec2026/bala_halfinteger_factorial_ratios.md)
- Also: [bala_fractional_factorials.md](../notes/bala_fractional_factorials.md)

## Eventual periodicity mod k (Stirling transforms)
If the e.g.f. is G(eˣ−1) with G integral, then a(n) mod k is eventually periodic with period dividing λ(k). Many Bala conjectures are instances.
- Representative: [stirling_transform_periodicity.md](../notes/dec2026/stirling_transform_periodicity.md)
- Paper: [bala_egf_periodicity.pdf](../paper/bala_egf_periodicity.pdf)

## Supercongruences via Jacobsthal, Γ_p and harmonic sums
Split the sum by whether p divides the index. The p | k part matches termwise by Jacobsthal's congruence; the rest is controlled by p-adic Γ expansions or harmonic-sum identities.
- Representative: [a333593_supercongruence.pdf](../paper/a333593_supercongruence.pdf)
- Also: [balanced_binomials.md](../notes/dec2026/balanced_binomials.md), [bala_p3r3_supercongruences.md](../notes/bala_p3r3_supercongruences.md), [a244973_full_proof.md](../notes/a244973_full_proof.md)

## Continued fractions, Hankel determinants and orthogonal polynomials
Conjectured S- and J-fractions are proved by contraction to a known classical fraction (Heine, Stieltjes–Rogers, Meixner) or by a production-matrix argument. Hankel transforms follow from Heilermann's formula.
- Representative: [bala_sfraction.md](../notes/dec2026/bala_sfraction.md), [a188475_hankel.md](../notes/a188475_hankel.md)
- The Top-1000 run uses this heavily; see [notes/top1000/INDEX.md](../notes/top1000/INDEX.md).
