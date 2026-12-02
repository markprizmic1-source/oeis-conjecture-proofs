# A015134: Bartell's formulas for the number of Fibonacci cycles mod N

**Bonus item.** Rank 1966, outside the top 1000.

**Status:** All 18 explicit formulas of S. Bartell (2023 and 2024) are proved. His two general prime-power formulas hold for every prime that is not a Wall–Sun–Sun prime, and are equivalent to that condition. E. Nutt's bound a(N) ≥ (N+1)/2 remains open (checked for N ≤ 400).

Script: `scripts/top1000/check_a015134.py`.

## Setting

a(N) is the number of cycles of the map (x, y) ↦ (y, x+y) on (ℤ/N)². These are the orbits of M = [[0,1],[1,1]].

The vector (0,1) is cyclic for M, so (ℤ/N)² ≅ ℤ[α]/N as a ℤ[α]-module, where α² = α + 1 and M acts as multiplication by α. The orbit of w therefore has length equal to the order of α in (ℤ[α]/Ann(w))^×.

## Lemma 1 (CRT)

For coprime m and n, an orbit of length L₁ mod m and an orbit of length L₂ mod n combine into gcd(L₁, L₂) orbits of length lcm(L₁, L₂) mod mn. Hence

a(mn) = Σ gcd(L₁, L₂), summed over all pairs of orbits.

## Lemma 2 (orbit lengths mod p^n)

Write π = π(p) for the Pisano period. Assume p is not a Wall–Sun–Sun prime, i.e. π(p²) = p·π(p); for odd p, lifting the exponent then gives orders r·p^{k−1} mod p^k. Every vector of (ℤ/p^n)² equals p^j times a primitive vector mod p^m, where m = n − j. Besides the zero orbit, the orbits on primitive vectors mod p^m are as follows.

- **Inert, p ≡ ±2 (mod 5), including p = 2.** Here ℤ_p[α] is a DVR with uniformizer p. There are p^{m−1}(p²−1)/π orbits, each of length π·p^{m−1}.

- **Split, p ≡ ±1 (mod 5).** Write ℤ_p[α] = ℤ_p × ℤ_p, with α ↦ (α₁, α₂) and α₂ = −1/α₁. Let r₁ and r₂ be the orders of α₁ and α₂ mod p. The orbits are:
  - (p−1)(p^m + p^{m−1} − 2)/π orbits of length π·p^{m−1};
  - (p−1)/r₁ orbits of length r₁·p^{m−1} (on the first eigenline);
  - (p−1)/r₂ orbits of length r₂·p^{m−1} (on the second eigenline).

  Both eigenvalues have the same p-adic lifting valuation, because α₂ = −α₁^{−1}. In F_p^×, ord(−x) = 2·ord(x), ord(x)/2 or ord(x) according as ord(x) is odd, ≡ 2 (mod 4) or ≡ 0 (mod 4). Hence {r₁, r₂} = {π, π/2} when π ≡ 2 (mod 4), and r₁ = r₂ = π otherwise.

  π ≡ 2 (mod 4) holds exactly when the Fibonacci numbers have one zero per period mod p, i.e. p ∈ A053032. This is because π/z ∈ {1, 2, 4} according as z ≡ 2 (mod 4), z ≡ 0 (mod 4) or z is odd, where z is the entry point.

- **Ramified, p = 5.** ℤ₅[α] is a DVR with uniformizer λ = 2α − 1 = √5. Note α⁴ − 1 = √5·α², so v_λ(α⁴ − 1) = 1. Expanding (1+y)⁵ shows v_λ(α^{4·5^j} − 1) = 2j + 1. So α has order 4·5^{m−1} mod λ^{2m−1} and order 4·5^m mod λ^{2m}. The primitive vectors mod 5^m therefore split into 5^{m−1} orbits of length 4·5^m and 5^{m−1} orbits of length 4·5^{m−1}.

Summing over m = 1..n gives the prime-power formulas:

- **Inert p:** a(p^n) = 1 + (p+1)(p^n − 1)/π.
- **Split p:** a(p^n) = 1 + ((p+1)(p^n − 1) + [p ∈ A053032]·n(p−1))/π.
- **p = 5:** a(5^n) = (5^n + 1)/2.

The extra term in the split case comes from adding n(p−1)(1/r₁ + 1/r₂ − 2/π).

This proves Bartell's two general formulas for every prime that is not Wall–Sun–Sun. Conversely, if p were Wall–Sun–Sun, the orbit lengths mod p² would not grow by the factor p, and both formulas would fail already at n = 2. So the general statements are equivalent to p not being a Wall–Sun–Sun prime. No such prime is known; the script checks π(p²) = p·π(p) for all p < 400.

## The explicit formulas

**Pure prime powers.** Use π(3) = 8, π(7) = 16, π(13) = 28, π(17) = 36, π(23) = 48 for the inert primes, and π(11) = 10, π(19) = 18, π(29) = 14 for the split primes 11, 19, 29 ∈ A053032. This gives:

- a(3^n) = (3^n+1)/2
- a(5^n) = (5^n+1)/2
- a(7^n) = (7^n+1)/2
- a(13^n) = (13^n+1)/2
- a(17^n) = (17^n+1)/2
- a(23^n) = (23^n+1)/2
- a(11^n) = (6·11^n − 1)/5 + n
- a(19^n) = (10·19^n − 1)/9 + n
- a(29^n) = (15·29^n − 8)/7 + 2n

**Mixed moduli.** These follow from Lemma 1, using the orbit-length lists from Lemma 2:

- mod 2: {1, 3}
- mod 3: {1, 8}
- mod 4: {1, 3, 6, 6}
- mod 5: {1, 4, 20}
- mod 6: {1, 3, 8, 24}
- mod 10: {1, 3, 4, 12, 20, 60}

Each case is a short gcd count:

- **a(3·2^n), n ≥ 3.** The orbits mod 2^n are the zero orbit and 2^{m−1} orbits of length 3·2^{m−1}. Their gcds with 8 are 2^{min(3, m−1)}. The total is 2^n + 1 + (1 + 4 + 16) + 8(2^n − 8) = 3(3·2^n − 14).
- **a(2·3^n) = 2(3^n − 1).** Each orbit of length 8·3^{m−1} contributes 1 + gcd(3, 8·3^{m−1}), which is 2 for m = 1 and 4 for m ≥ 2.
- **a(5·3^n) = (3^{n+2} − 3)/2.** Each nonzero orbit mod 3^n contributes 1 + 4 + 4 = 9.
- **a(10·3^n) = 6(3^{n+1} − 5).** The contributions are 6, then 18 for m = 1, then 36 for each m ≥ 2.
- **a(2·5^n) = 5^n + 1.** Every orbit length mod 5^n is coprime to 3, so a(2·5^n) = 2·a(5^n).
- **a(3·5^n) = (5^{n+1} − 1)/2.** Each nonzero orbit contributes 1 + gcd(8, 4·5^k) = 5.
- **a(4·5^n) = 3·5^n + 1.** Each nonzero orbit contributes 1 + 1 + 2 + 2 = 6, and the zero orbit contributes 4.
- **a(6·5^n) = 5^{n+1} − 1.** Each nonzero orbit contributes 1 + 4 + 1 + 4 = 10, and the zero orbit contributes 4.
- **a(2·7^n) = 7^n + 1.** Every orbit length mod 7^n is coprime to 3, so a(2·7^n) = 2·a(7^n).

## Checks

- Lemmas 1 and 2 reproduce the brute-force orbit count for every N ≤ 400.
- All 18 formulas agree with the structural count for n up to 14–39, depending on the formula, and with brute force wherever N ≤ 700.
- The general formulas hold for all primes p < 400 with p ≠ 5 and n ≤ 5.
- p ∈ A053032 ⟺ π(p) ≡ 2 (mod 4) is checked for p < 400.
