# A215041: n^δ(n)/disc(C(n,x)) for the minimal polynomial of 2cos(π/n)

**Sequence.** a(n) = n^{δ(n)}/Disc(C(n,x)), where C(n,x) is the minimal polynomial of 2cos(π/n) and δ(n) is its degree (A055034).
Data: 1, 2, 3, 2, 5, 3, 7, 2, 9, 5, 11, 9, 13, 7, 45, …

**Conjectures (W. Lang, 2012).** For n ≥ 2:
- (i) a(2^k) = 2.
- (ii) a(p^k) = p^{(p^{k−1}+1)/2} for odd primes p.
- (iii) Otherwise, a(n) = Π_{odd p | n} p^{δ(n)/(p−1)}.

**Status.** All three are proved below from standard facts about cyclotomic fields. (OMA has a formal statement, oeis-a215041.lean, but no proof yet.)

## Proof

Let M = 2n, so that 2cos(π/n) = ζ + ζ^{−1} with ζ = e^{2πi/M}. Let K = Q(ζ_M) and K⁺ = Q(ζ + ζ^{−1}), so δ(n) = [K⁺ : Q] = φ(M)/2 for n ≥ 2.

Two standard facts (Washington, *Introduction to Cyclotomic Fields*, Prop. 2.16 and Prop. 2.7) do most of the work:
- **Fact 1.** Z[ζ + ζ^{−1}] is the ring of integers of K⁺. Hence Disc(C(n,x)) = d(K⁺), which is positive since K⁺ is totally real.
- **Fact 2.** If M₀ ≢ 2 (mod 4) is the conductor of K (M₀ = M if n is even, M₀ = n if n is odd, since then ζ_{2n} = −ζ_n^{(n+1)/2}), then
  |d(K)| = M₀^{φ(M₀)} / Π_{p|M₀} p^{φ(M₀)/(p−1)}.

**Relative discriminant.** Since O_K = O_{K⁺}[ζ] and ζ is a root of X² − (ζ+ζ^{−1})X + 1, whose discriminant is (ζ − ζ^{−1})², we get

  |d(K)| = d(K⁺)² · N_{K/Q}(ζ − ζ^{−1}) = d(K⁺)² · N_{K/Q}(1 − ζ²).

Here ζ² is a primitive (M₀/g)-th root of unity, with g = gcd(2, M₀).
- If M₀ is not a prime power, N(1 − ζ²) = 1: it equals Φ_m(1)^j where m = M₀/g is not a prime power. (For even n not a power of 2, m = n contains an odd prime and a factor 2.)
- If M₀ = p^k with p odd, N(1 − ζ²) = Φ_{p^k}(1) = p.
- If M₀ = 2^m with m ≥ 2, N(1 − ζ²) = Φ_{2^{m−1}}(1)² = 4.

**The three cases.**
- **(ii) n = p^k, p odd.** Here M₀ = p^k, |d(K)| = p^{p^{k−1}(pk−k−1)}, and d(K⁺) = (|d(K)|/p)^{1/2}. With δ = p^{k−1}(p−1)/2:
  a = p^{kδ}/d(K⁺) = p^{(p^{k−1}+1)/2}.
- **(i) n = 2^k.** Here M₀ = 2^{k+1}, |d(K)| = 2^{k·2^k}, and d(K⁺) = 2^{k·2^{k−1} − 1}. With δ = 2^{k−1}, a = 2^{kδ}/d(K⁺) = 2.
  (For n = 2, C = x and the discriminant is 1, so a = 2 as well.)
- **(iii) n not a prime power.** Here d(K⁺) = |d(K)|^{1/2} = M₀^{δ} / Π_{p|M₀} p^{δ/(p−1)}.
  - If n is odd, M₀ = n and a = n^δ/d(K⁺) = Π_{p|n} p^{δ/(p−1)}.
  - If n is even, M₀ = 2n. The factor 2^δ in (2n)^δ cancels the p = 2 term 2^{δ/(2−1)}, leaving Π_{odd p|n} p^{δ/(p−1)}.

  The exponents δ/(p−1) = φ(M₀)/(2(p−1)) are integers because φ(M₀/p^{v_p(M₀)}) is even. ∎

## Verification

`scripts/top1000/check_a215041.py` builds C(n,x) from its real roots at 400-digit precision, checks irreducibility, and computes exact discriminants. It confirms (i)–(iii) for 2 ≤ n ≤ 90 and the DATA for n ≤ 26.
