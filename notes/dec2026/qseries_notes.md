# q-series conjectures: A113411, A033686, A045831 (proved); A143062 (partial)

Mark Vladimir Prizmic, December 2026.

## A113411: Bala's Lambert-series generating functions
a(n) = Σ_{d | 2n+1} χ(d), where χ(d) = +1 for d ≡ 1, 3 (mod 8) and −1 for d ≡ 5, 7 (mod 8). That is, χ is the Kronecker symbol (−2/·).

1. **First form,** A(x) = Σ_{n≥0} (−1)^{n(n−1)/2} xⁿ/(1 − x^{2n+1}). Expanding gives Σ_{n,m≥0} (−1)^{n(n−1)/2} x^{n+m(2n+1)}. The exponent N satisfies 2N+1 = (2n+1)(2m+1). Every divisor d = 2n+1 of 2N+1 occurs once, with sign (−1)^{n(n−1)/2}. That sign has period 4 in n, with values +, +, −, − for d ≡ 1, 3, 5, 7 (mod 8), so it equals χ(d).
2. **Second form,** Σ_{n∈Z} (−1)ⁿ x^{2n}/(1 − x^{4n+1}). Expand terms with n < 0 as −x^{−2n−1}/(1 − x^{−4n−1}).
   - n ≥ 0 gives the divisors d = 4n+1 ≡ 1 (mod 4) with sign (−1)ⁿ. That is +1 for d ≡ 1 and −1 for d ≡ 5 (mod 8).
   - n = −m < 0 gives the divisors d = 4m−1 ≡ 3 (mod 4) with sign (−1)^{m+1}. That is +1 for d ≡ 3 and −1 for d ≡ 7 (mod 8).
3. **Third form,** Σ_{n∈Z} (−1)ⁿ x^{2n+1}/(1 − x^{4n+3}). The same expansion works with the roles of 1 and 3 (mod 4) exchanged. ∎

## A033686: Bala's two bilateral generating functions
a(N) = σ(3N+2)/3 (Jovovic). Bala's two series are

    Σ_{n∈Z} xⁿ/(1 − x^{3n+2})²   and   Σ_{n∈Z} x^{5n+1}/(1 − x^{3n+1})².

Expand with 1/(1−y)² = Σ_k (k+1)y^k. For n < 0, write the term with a positive exponent first: x^{−m}/(1 − x^{−(3m−2)})² = x^{5m−4}/(1 − x^{3m−2})².

**First series.** The coefficient of x^N is a sum over factorizations 3N+2 = uv with u ≡ 1 and v ≡ 2 (mod 3):
- n ≥ 0 gives v = 3n+2 and u = 3k+1, with weight k+1 = (u+2)/3;
- n = −m < 0 gives u = 3m−2 and v = 3k+5, with weight k+1 = (v−2)/3.

Each pair (u,v) occurs once in each part, so the total weight is Σ (u+v)/3 = σ(3N+2)/3.

**Second series.** The same computation gives v = 3k+5 with weight (v−2)/3 from n ≥ 0, and u = 3k+1 with weight (u+2)/3 from n < 0. ∎

## A045831: Lunnon's sodalite conjecture
**Setup.** Take the SOD (sodalite) net as the vertex set of truncated-octahedral cages, centred at the bcc points 4Z³ ∪ (4Z³ + (2,2,2)). Each cage has as vertices the 24 permutations of (0, ±1, ±2), so the edge length is √2.

**Theorem.** Centred at a cage centre,

    Θ_SOD(q) = 24 · Σ_n a(n) q^{8n+5},

where a(n) = A045831(n), the number of 4-cores of n. So Lunnon's conjecture holds, with the theta series normalised per cage (divided by 24).

*Proof.*
1. **The vertex set.** V is exactly the set of points whose three coordinates are, in some order, ≡ 0, odd, and 2 (mod 4). Given such a point, subtract 0 from the 0-coordinate, ±2 from the 2-coordinate and ±1 from the odd coordinate to reach a point of 4Z³, so the point is a vertex. Conversely, both cosets of cage centres give vertices of this form.
2. **The theta series.** Hence

       Θ = 6 Σ_{a,b,c∈Z} q^{16a² + (2b+1)² + 4(2c+1)²} = 24 q⁵ φ(q¹⁶) ψ(q⁸) ψ(q³²).

3. **Matching A045831.** Put Q = q⁸. Then Σ a(n) Qⁿ = ψ(Q) ψ(Q²)² (Somos). By Ramanujan's identity ψ(Q)² = φ(Q) ψ(Q²) (Berndt, *Ramanujan's Notebooks III*, Entry 25), applied with Q² in place of Q, this equals ψ(Q) φ(Q²) ψ(Q⁴), which is exactly the Q-series above. ∎

**Check:** `scripts/sodalite_theta.py` enumerates the net and confirms the shells for n ≤ 39.

## A143062 (partial)
- Both of Bala's conjectural generating functions agree with the false-theta series through x⁸⁰.
- In 1 + Σ_{n≥0} (−1)ⁿ x^{2n−1}/(−x;x²)ₙ, the n = 0 term x^{−1} is a typo. The sum should start at n = 1.
- A proof via Rogers–Fine is in progress but not complete.
