# Short results: A248877, A268242, A267009 and A266990, A087000, A090818

## A248877: divisibility pattern of 3·2^(n+3) − 25

**Claims.** a(1) = 23, a(2) = 71, a(n) = 3a(n−1) − 2a(n−2). The entry says: "Any term of the form a(7+n*10) appears to be divisible by 11", the same for a(11+12n) and 13, and for a(1+22n) and 23. It adds: "Any term that is not prime appears to have its factors recurring periodically in the sequence as factors of higher terms." The entry also gives a(n) = 3·2^(n+3) − 25.

**Status: PROVED**, with exact conditions. Every term is odd and ≡ 2 (mod 3), so its prime factors are at least 5. For such a prime p, p | a(n) depends only on 2ⁿ mod p, hence only on n mod ord_p(2). So every prime factor of a(m) divides a(m + k·ord_p(2)) for all k ≥ 0, which is the last claim.

For the three primes:

- 11 | a(n) iff 2^(n+3) ≡ 1 (mod 11), that is, n ≡ 7 (mod 10);
- 13 | a(n) iff 2^(n+3) ≡ 4 (mod 13), that is, n ≡ 11 (mod 12);
- 23 | a(n) iff 2^(n+3) ≡ 16 (mod 23), that is, n ≡ 1 (mod 11).

So the 23-claim holds, and the period is in fact 11 rather than 22.

## A268242: privileged factors of the Thue–Morse word

**Claim.** a(n) is the number of privileged factors of length n of the Thue–Morse word. "It appears that all terms except a(0) are even."

**Status: PROVED.** The factors of the Thue–Morse word t are closed under exchanging 0 and 1. Indeed, with μ the Thue–Morse morphism (0 → 01, 1 → 10), t contains the letter 1 and μ(t) = t, so t contains every μⁿ(1), the complement of μⁿ(0); and every factor of the complement of t lies in some μⁿ(1). The definition of a privileged word (a complete first return to a shorter privileged word) does not depend on the names of the letters. So complementation is a fixed-point-free involution on the privileged factors of each length n ≥ 1, and their number is even.

## A267009 and A266990: primitive roots with average above p/2

**Claim.** The primes p (A267009), and their indices (A266990), for which the average of the primitive roots mod p exceeds p/2. "It appears that these primes are all congruent to 3 (mod 4)."

**Status: PROVED.** Let p ≡ 1 (mod 4) and h = (p−1)/2, which is even. If g is a primitive root, then −g = g^(1+h). Since gcd(1+h, 2h) = gcd(1+h, 2) = 1, −g is a primitive root too. So g ↦ p − g permutes the primitive roots, and their average is exactly p/2. For p = 2 the only primitive root is 1 = p/2. Hence every prime in the sequence is ≡ 3 (mod 4).

## A087000: half-periods of 1/p

**Claim.** For primes p whose decimal period is even, a(n) is half the period. "a(n) appears to be the least k such that 10^k+1 is divisible by A028416(n)."

**Status: PROVED.** Let the period be ord_p(10) = 2k. Then 10^k ≢ 1 but (10^k)² ≡ 1 (mod p), so 10^k ≡ −1. Conversely, if 10^j ≡ −1 then 10^(2j) ≡ 1 and 10^j ≢ 1, so 2k | 2j and 2k ∤ j, which forces j to be an odd multiple of k. So the least such j is k.

## A090818: no term is ≡ 2 (mod 4)

**Claim.** The nonprime k for which 3(3^k − 1)·B(2k) is an integer. "It appears that a(n) is never == 2 (mod 4)."

**Status: PROVED**, for all k, prime or not. By von Staudt–Clausen, the denominator of B(2k) is the product of the primes p with (p − 1) | 2k. If k ≡ 2 (mod 4), then 4 | 2k, so 5 divides that denominator. But 5 ∤ 3(3^k − 1), since 3^k ≡ 1 (mod 5) needs 4 | k. So 3(3^k − 1)B(2k) is not an integer.

## Verification

`scripts/dec2026b/short_results_dec8c.py` checks each statement numerically. It covers:

- A248877 for n < 400;
- the A268242 counts for n < 34, from a direct implementation of privileged words, together with the closure of the factor set under complement;
- the primitive-root symmetry for p < 3000;
- the half-period statement for p < 20000;
- the A090818 denominators for k < 400.
