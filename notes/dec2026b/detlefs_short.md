# Gary Detlefs's "appears to be" characterizations (eleven entries)

Gary Detlefs commented on many entries between 2010 and 2020 that a sequence "appears to be" the set of numbers satisfying some other condition. Here we settle eleven of them: eight are true as stated, two need a correction (A084865 fails at p = 2 and 3, and the name of A050229 is misprinted), and one is false (A067793). Throughout, F(n) is the Fibonacci sequence. The facts used about F(n) mod 6 are these:

- F(p) is odd for p ≠ 3;
- F(p) ≡ 1 (mod 3) if p ≡ ±1 (mod 8), and F(p) ≡ 2 (mod 3) if p ≡ ±3 (mod 8), since F mod 3 has period 8: 0, 1, 1, 2, 0, 2, 2, 1.

So for a prime p > 3, F(p) mod 6 is 1 when p ≡ ±1 (mod 8) and 5 when p ≡ ±3 (mod 8).

## True as stated

**A013929, the non-squarefree numbers.** Claim: m is a term iff Π_{k≤m} prime(k) ≢ 0 (mod m), as in Detlefs's Maple code. Every prime factor of m is at most m ≤ prime(m), so it occurs once in the product. Hence m divides the product exactly when m is squarefree.

**A036234 = π(n) + 1.** Lucas's theorem gives C(kp, p) ≡ k (mod p).

- So C(k·prime(i), prime(i)) mod prime(i) = k exactly when prime(i) > k, and the least such i is π(k) + 1.
- For the second claim, let q = prime(a(k) − 1), the largest prime ≤ k. By Bertrand's postulate k < 2q, so q | k iff k = q. Hence C(kq, q) ≡ 0 (mod q) iff k is prime.

**A033199, primes x² + 6y².** Claim: these are the primes with p ≡ 1 (mod 6) and F(p) ≡ 1 (mod 6). By the facts above, that means p ≡ 1 (mod 3) and p ≡ ±1 (mod 8), that is, p ≡ 1 or 7 (mod 24). This is the classical criterion for x² + 6y² (discriminant −24, where each genus is one class; Cox, *Primes of the Form x² + ny²*, §3).

**A191059, primes with Kronecker symbol (p|6) = −1.** (p|6) = (p|2)(p|3) is −1 exactly when one of the two conditions "p ≡ ±3 (mod 8)" and "p ≡ 2 (mod 3)" holds. For p > 3, the factors p mod 6 and F(p) mod 6 are each 1 or 5, and they are 5 exactly under those two conditions. So their product is 5 iff exactly one of them is 5. For p = 2 and p = 3 the product is 2 and 6, and (p|6) = 0.

**A191060, primes that are non-squares mod 11.** For p ≠ 11, Euler's criterion gives p⁵ ≡ (p/11) (mod 11). So p^(5n) mod 11 runs 1, (p/11), 1, …, and it has period 2, repeating [1, 10], iff (p/11) = −1.

**A045468, primes ≡ ±1 (mod 5).** For p ∉ {2, 3, 5, 7}, p⁶ ≡ 1 modulo 2, 3 and 7 always, and p⁶ ≡ p² (mod 5). So p⁶ ≡ 1 (mod 210) iff p ≡ ±1 (mod 5). The primes 2, 3, 5 and 7 fail both conditions.

**A072502, run sums in exactly 3 ways.** The number of ways to write n as a sum of consecutive positive integers (one term allowed) is the number of odd divisors of n. Also τ(2n) − τ(n) counts the divisors of 2n with the full power of 2, which is again the number of odd divisors of n. So τ(2n) = τ(n) + 3 iff n has exactly 3 representations.

**A171126, numbers with exactly one prime factor ≤ 3 (counted with multiplicity).** Write k = 2^a·3^b·m with gcd(m, 6) = 1. Then τ(36k)/τ(6k) = (a+3)(b+3)/((a+2)(b+2)). This equals 2 iff ab + a + b − 1 = 0, that is, (a+1)(b+1) = 2, that is, a + b = 1.

## Corrected

**A084865, primes 2x² + 3y².** Claim: these are the primes p with (p mod 6)·(F(p) mod 6) = 25. For p > 3 this holds: the product is 25 iff p ≡ 2 (mod 3) and p ≡ ±3 (mod 8), that is, p ≡ 5 or 11 (mod 24). That is the classical criterion for 2x² + 3y², the other genus of discriminant −24. But 2 = 2·1² + 3·0² and 3 = 2·0² + 3·1² are terms, and their products are 2·1 = 2 and 3·2 = 6. So the claim holds exactly for p > 3.

**A050229.** The name reads "for any x in 1..k−1 there exists a y in 0..k−2 such that x^2 == 2^y (mod k)". The data (1, 2, 3, 5, 11, 13, 19, 29, …) are the primes with primitive root 2, together with 1 and 2. Those are the numbers with x ≡ 2^y, not x² ≡ 2^y. Read literally, the name would also admit 4, 7, 8, 17, 23, …; for k = 7 the squares {1, 2, 4} are all powers of 2. With x ≡ 2^y, Detlefs's claim holds for every k ≥ 2: 2ⁿ mod k has period k − 1 exactly when k = 2 or 2 is a primitive root of the prime k. For composite k the period is at most λ(k) < k − 1.

## False

**A067793, nonprimes n with φ(n) > 2n/3.** Detlefs made two claims: (2011) the terms are the composite n with Σ_{k≤n} k² ≡ 0 (mod n); (2012) they are the odd composite n with n² + 8 ≡ 0 (mod 3). The two criteria are equivalent: both say that n is composite and prime to 6. That is necessary, since 2 | n or 3 | n forces φ(n) ≤ 2n/3. It is not sufficient.

**Counterexample: n = 385 = 5·7·11.** Here φ(385) = 240 < 2·385/3, so 385 is not a term (the data run past it to 427), yet 385 is composite and prime to 6. It is the smallest counterexample: any two primes ≥ 5 give φ(n)/n ≥ (4/5)(6/7) > 2/3, so a counterexample needs three distinct prime factors ≥ 5. **Status: DISPROVED.**

## Verification

`scripts/dec2026b/detlefs_short.py` checks each statement against the entries' data and over wider ranges. It also lists the first numbers satisfying the literal name of A050229.
