# Six short results: A073870 and A144020 (disproved), A270392, A210433, A360128, A156302 (proved)

## A073870: the conjectured rule is false; the true rule

**Claim.** a(n) is the smallest composite multiple of n not used earlier (a(1) = 4, a(2) = 6, a(3) = 9, …). The formula section says: "It appears that for n>3, if n is an odd composite number then a(n) = n, otherwise a(n) = 2n."

**Status: DISPROVED.** a(9) = 18, since 9 = a(3) is already used; and a(30) = 30, since 30 has not been used by then. Both values are in the entry's data. Below 5000 the rule fails 1658 times (n = 9, 30, 42, 50, 54, 60, …).

**The true rule.** For n ≥ 4, a(n) = n if the odd part of n is a composite number other than 9, and a(n) = 2n otherwise.

*Proof.* By induction, a(m) ∈ {m, 2m} for 4 ≤ m < n. Then 2n is never used before step n: a(m) = 2n would need m = n or m = 2n, and a(1), a(2), a(3) = 4, 6, 9 are not of the form 2n with n ≥ 4. So a(n) = n if n is composite and unused, and a(n) = 2n otherwise.

When is n (composite, n ≥ 4) already used? Only as a(1) = 4, a(2) = 6, a(3) = 9, or as a(n/2) = 2·(n/2) for even n ≥ 8. Write A for the set of n ≥ 4 with a(n) = n. Then:

- for odd n ≥ 4: n ∈ A exactly when n is composite and n ≠ 9;
- for even n ≥ 8: n ∈ A exactly when n/2 ∈ A;
- 4 and 6 are not in A.

Going down through the halvings, n ∈ A exactly when its odd part u is in A, that is, when u is composite and u ≠ 9. The chain stops at u or at 4 or 6; the last two happen only when u ∈ {1, 3}. ∎

## A144020: the remark on numbers ≡ 1 (mod 16) is false

**Claim.** A144020 lists the numbers 1 + i² + j² + k² with 1 ≤ i ≤ j ≤ k. A comment says: "It appears that numbers == 1 mod 16 are also missing from the sequence."

**Status: DISPROVED.** 49 = 1 + 4² + 4² + 4² is a term (it is a(28) in the data), and 49 ≡ 1 (mod 16). So are 97 = 1 + 4² + 4² + 8², 145, 177, 193, ….

**What is true.** 1 + 16k is a term exactly when 1 + k is. If x² + y² + z² ≡ 0 (mod 4), then x, y, z are all even, since a square is 0 or 1 (mod 4). Applying this twice, x² + y² + z² = 16k with x, y, z ≥ 1 holds exactly when x = 4x′, y = 4y′, z = 4z′ with x′² + y′² + z′² = k and x′, y′, z′ ≥ 1. So the numbers ≡ 1 (mod 16) that are missing are 1 + 16k where k is not a sum of three positive squares, such as 17, 33, 65, 81, 113, …. The comment's other remark, that multiples of 8 are missing, is right: 8m − 1 ≡ 7 (mod 8) is never a sum of three squares.

## A270392: digit sums of decimal periods

**Claim.** a(n) is the sum of the digits in the period of the decimal expansion of 1/n. "It appears that all nonzero terms in this sequence are divisible by 3 unless n is divisible by 9."

**Status: PROVED**, and for 3 ∤ n the terms are even divisible by 9.

*Proof.* Write n = 2^a·5^b·m with gcd(m, 10) = 1. If m = 1 the expansion terminates and a(n) = 0. Otherwise 1/n = c/(10^t·m) with c = 10^t/(2^a 5^b), t = max(a, b), and gcd(c, m) = 1. So the period of 1/n is that of r/m, where r = c mod m is prime to m. Its length is L = ord_m(10), and as an L-digit block (leading zeros allowed) it is R = r(10^L − 1)/m.

The digit sum of R is ≡ R (mod 9). By lifting the exponent, v₃(10^L − 1) = v₃(9) + v₃(L) ≥ 2. Hence v₃(R) ≥ 2 − v₃(m), and v₃(m) = v₃(n). So 3 | R when 9 ∤ n, and 9 | R when 3 ∤ n. The digit sum is congruent to R modulo 9, so it inherits these divisibilities. ∎

## A210433: cubes and the numbers m(m+1)²

**Claim.** a(n) lists the k with ⌊v⌋·⌈v⌉² = k, where v = k^(1/3). "It appears that a(n) = n^3/8 if n is even, a(n) = (n-1)*(n+1)^2/8 if n is odd." C. Barker also gives an empirical g.f.

**Status: PROVED.** If k = m³ is a cube, then ⌊v⌋ = ⌈v⌉ = m and the equation holds. Otherwise m < v < m + 1 with m = ⌊v⌋, and the equation says k = m(m+1)², which does lie strictly between m³ and (m+1)³. So the terms are 0, 1, 4, 8, 18, 27, …: the cubes m³ and the numbers m(m+1)², alternating. With offset 1, a(2t) = t³ = (2t)³/8 and a(2t+1) = t(t+1)² = (2t)(2t+2)²/8. Barker's g.f. matches this quasi-polynomial of degree 3 and period 2 on more terms than its degree and period require, so it holds.

## A360128: zeros only at even n

**Claim.** a(n) = 0 if some divisor d > 1 of n has d + 1 | n, and 1 otherwise. "It appears that all zero terms are even indexed."

**Status: PROVED.** Of d and d + 1, one is even; if both divide n, so does 2.

## A156302: J. Arndt's product formula

**Claim.** A(x) = exp(Σ_{n≥1} σ(n)² xⁿ/n). "It appears that G.f.: A(x)=prod(n=1,infinity, E(x^n)^(-A001615(n))) where E(x) = prod(n=1,infinity,1-x^n)." Here A001615 is Dedekind's ψ.

**Status: PROVED.** Since −log E(x) = Σ_m σ(m)x^m/m, the logarithm of the product is

  Σ_n ψ(n) Σ_m σ(m) x^(nm)/m = Σ_N (Σ_{n|N} n·ψ(n)·σ(N/n)) x^N/N.

So the claim is the identity Σ_{n|N} n·ψ(n)·σ(N/n) = σ(N)². In Dirichlet series, Σ ψ(n)n^(−s) = ζ(s)ζ(s−1)/ζ(2s), so Σ n·ψ(n)n^(−s) = ζ(s−1)ζ(s−2)/ζ(2s−2). Multiplying by Σ σ(n)n^(−s) = ζ(s)ζ(s−1) gives ζ(s)ζ(s−1)²ζ(s−2)/ζ(2s−2), which is Ramanujan's Dirichlet series for σ(n)² (1916). ∎

The same identity proves V. Jovovic's formula in the entry, "Euler transform of A060648", which is equivalent: A060648 = Σ_{d|n} ψ(d), by its prime-power formula.

## Verification

`scripts/dec2026b/short_results_dec8.py` checks the counterexamples and the true rule for A073870 (to 5000), the A144020 statements (to 20000), the divisibility for A270392 (n < 6000), the A210433 formulas and g.f., the A360128 statement (n < 20000), and for A156302 both the convolution identity (n < 400) and the product formula (to x⁴⁰).
