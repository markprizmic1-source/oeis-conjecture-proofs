# Sums of two rational cubes: the root-number criterion is now unconditional

Mark Vladimir Prizmic, 27 December 2026 · archived at [doi:10.5281/zenodo.25683855](https://doi.org/10.5281/zenodo.25683855)

## Statement

For a cube-free integer n ≥ 3, let E_n be the elliptic curve x³ + y³ = n, which is isomorphic to y² = x³ − 432n². Classical descent gives two facts:

- E_n(Q) has trivial torsion;
- n is a sum of two rational cubes if and only if rank E_n(Q) > 0.

Write w(n) = ±1 for the root number of E_n.

**Theorem.** Let n ≥ 3 be cube-free.

1. rank E_n(Q) ≡ (1 − w(n))/2 (mod 2).
2. If w(n) = −1, then n is a sum of two rational cubes.

Part 1 is the parity conjecture for E_n. The implication from parity to part 2 is recorded, for example, by Jha, Majumdar and Shingavekar (arXiv:2211.17118), who note that the parity conjecture implies the Generalised Sylvester Conjecture. Before December 2026 both statements depended on BSD or on the parity conjecture.

*Proof.* OpenAI's preprint *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q* (openai/math, family 386, 19 December 2026; Lean statement `WeierstrassCurve.Affine.Rat.weakBSD`) proves the rank part of BSD for every E/Q: rank E(Q) = ord_{s=1} L(E, s).

By modularity, L(E_n, s) satisfies a functional equation with sign w(n). So ord_{s=1} L(E_n, s) ≡ (1 − w(n))/2 (mod 2), which gives part 1.

If w(n) = −1, the rank is odd, hence positive, which gives part 2. ∎

## The explicit criterion

Write n = 3^k · m with 3 ∤ m and k ∈ {0, 1, 2}. Then

  w(n) = − ε₃(n) · ∏_{p | n, p ≡ 2 (mod 3)} (−1),

where:
- for k = 0, ε₃(n) = −1 if n ≡ ±1 (mod 9) and +1 otherwise;
- for k = 1, ε₃(n) = −1;
- for k = 2, ε₃(n) = +1.

This is the classical computation of the local root numbers of these CM curves (Birch–Stephens 1966; Liverance, *J. Number Theory* 51 (1995)). We checked it against PARI/GP's `ellrootno` for all 16,637 cube-free n with 3 ≤ n ≤ 20000, with no exceptions. Exactly 8,320 of them, very nearly half, have w(n) = −1.

So, unconditionally, n is a sum of two rational cubes in each of these cases.

**Corollaries.**
- **Primes.** Every prime p ≡ 4, 7, 8 (mod 9) is a cube sum. This is Sylvester's conjecture, already proved unconditionally (Yin for 4 and 7 mod 9; arXiv:2609.14893 for 8 mod 9).
- **Squares of primes.** For every prime p ≡ 4, 7, 8 (mod 9), p² is a cube sum. This is the p² half of the conjecture as stated by Yin (arXiv:1912.13338, Conj. 1.2).
- **3p and 9p.** For a prime p ≡ 2 (mod 3), 3p is a cube sum, since w = −(−1)(−1) = −1. For a prime p ≡ 1 (mod 3), 9p is a cube sum, since w = −(+1)(+1) = −1. Both were checked against PARI for all primes p < 400.
- **Two odd primes.** For distinct primes ℓ₁, ℓ₂ ≠ 3, every case of Jha–Majumdar–Shingavekar's Conjecture 0.1 in which they predict odd rank holds. For example, ℓ₁ ≡ ℓ₂ ≡ 2 (mod 3) with ℓ₁ℓ₂ ≢ ±1 (mod 9) gives rank ≥ 1.

When w(n) = +1 the rank is even, so 0 or at least 2. The theorem says nothing in that case.

## Sanity check

For the first 40 cube-free n with w(n) = −1, PARI's `ellrank` finds at least one independent point on E_n with no conditional input, as the theorem predicts.

## OEIS entries affected

- **A166246** (primes that are sums of two rational cubes): the formula "Under the Birch and Swinnerton-Dyer conjecture, these primes consist of …" now holds unconditionally for the classes 4, 7, 8 (mod 9).
- **A159843, A020897, A228499** (sums of two rational cubes), and **A185345, A260823** (non-sums): every cube-free n with w(n) = −1 is unconditionally in the first group.
- **A060838** (rank of x³ + y³ = n): its parity is now unconditionally (1 − w(n))/2.

## Status of the input

OpenAI's BSD preprints are unrefereed. Their Lean formalization of the rank statement passed independent multi-kernel checks (A. Sutherland, 20 December 2026). The root-number criterion and the descent facts are classical.
