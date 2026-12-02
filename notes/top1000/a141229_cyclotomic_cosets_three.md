# A141229: every term is a prime or a prime cube; the p³-criterion is equivalent to a Wieferich-prime statement

**Status:** Partial.

- **Conjecture 1** (every term has only one prime divisor) is proved. In fact every term is p or p³.
- **Conjecture 2** (p³ is a term if and only if p is in A001122) is shown equivalent to: *no Wieferich prime has 2 as a primitive root.* That statement holds for the two known Wieferich primes (1093 and 3511) and for every prime below the Wieferich search bound. In general it remains open.

Script: `scripts/top1000/check_a025064_a141229.py`.

## Set-up

For odd k:

A006694((k−1)/2) = (number of orbits of x ↦ 2x on ℤ/k) − 1 = Σ_{d | k, d > 1} φ(d)/ord_d(2).

The sequence lists the odd k for which this sum equals 3. Each summand is at least 1.

## Conjecture 1: k = p or k = p³

1. **At most four divisors.** Since every summand is at least 1, k has at most three divisors greater than 1. Hence k is p, p², p³ or pq.

2. **k = pq is impossible** (p < q odd primes). Both p − 1 and q − 1 are even, so ord_{pq}(2) = lcm(ord_p 2, ord_q 2) ≤ lcm(p−1, q−1) ≤ φ(pq)/2. The summand for d = pq is therefore at least 2, and the total is at least 1 + 1 + 2 = 4.

3. **k = p² is impossible.**
   - The total would be (p−1)/ord_p(2) + p(p−1)/ord_{p²}(2) = 3.
   - Since ord_{p²}(2) is ord_p(2) or p·ord_p(2), the second summand is at least the first. So the only possibility is (1, 2).
   - The first summand being 1 means ord_p(2) = p − 1. Then the second summand is 1 or p, never 2.

4. **The remaining cases.**
   - k = p is a term exactly when (p − 1)/ord_p(2) = 3.
   - k = p³ is a term exactly when all three summands equal 1, i.e. 2 is a primitive root mod p, p² and p³. For odd p this is equivalent to 2 being a primitive root mod p². ∎

## Conjecture 2: the Wieferich reduction

For odd p, 2 is a primitive root mod p² exactly when 2 is a primitive root mod p (p ∈ A001122) and 2^(p−1) ≢ 1 (mod p²). Hence:

> p³ ∈ A141229 ⟺ p ∈ A001122 and p is not a Wieferich prime.

So the conjectured equivalence "p³ ∈ A141229 ⟺ p ∈ A001122" holds exactly when no Wieferich prime has 2 as a primitive root.

- The known Wieferich primes do not: ord₁₀₉₃(2) = 364 and ord₃₅₁₁(2) = 1755.
- No other Wieferich prime is known; searches have covered all primes below at least 6.7·10¹⁵ (Dorais–Klyve 2011).
- So the conjecture is true for every p below that bound. In general it is open.

## Checks

The script runs the following checks.

- Terms below 20000: all 163 of them, including the 17 data terms, have the form p or p³ described above.
- For primes p < 3000: p³ is a term exactly when 2 is a primitive root mod p².
