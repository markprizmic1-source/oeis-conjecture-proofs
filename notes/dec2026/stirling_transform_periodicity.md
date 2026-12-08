# Bala's "eventually periodic mod k" conjectures for e.g.f.s of the form F(eˣ − 1): 22 entries

**Lemma.** Let F(t) = Σ f_m t^m have integer coefficients, and let a(n) = n![xⁿ]F(eˣ − 1). Then for every k ≥ 1, the sequence a(n) mod k is eventually periodic, with period dividing the Carmichael function λ(k), which divides φ(k).

**Proof.** Since n!\[xⁿ](eˣ − 1)^m = m!·S₂(n, m), we have a(n) = Σ_m f_m·m!·S₂(n, m). Let m₀ be such that m₀! ≡ 0 mod k. Then every term with m ≥ m₀ vanishes mod k, so

  a(n) ≡ Σ_{m<m₀} f_m·Σ_{j≤m} (−1)^{m−j}·C(m, j)·jⁿ  (mod k),

a fixed integer combination of the powers jⁿ with j < m₀. Each jⁿ mod k is eventually periodic with period dividing λ(k), since j^{n+λ(k)} ≡ jⁿ once n exceeds the largest prime-power exponent in k. ∎

The same proof works if the f_m are only k-integral, i.e. their denominators are prime to k.

## Entries settled
In every case below F has integer coefficients (t = eˣ − 1).

| Entry | E.g.f. | F(t) |
|---|---|---|
| A000670 (Fubini) | 1/(2 − eˣ) | 1/(1 − t) |
| A004123 | 1/(3 − 2eˣ) | 1/(1 − 2t) |
| A002050 | (e^{2x} − eˣ)/(2 − eˣ) | t(1+t)/(1 − t) |
| A080253 | eˣ/(2 − e^{2x}) | (1+t)/(1 − 2t − t²) |
| A162314 | e^{2x}/(2 − e^{2x}) | (1+t)²/(1 − 2t − t²) |
| A259533 | e^{3x}/(2 − eˣ) | (1+t)³/(1 − t) |
| A167137 | P(eˣ − 1), P the partition g.f. | P(t) |
| A305550 | Π_k(1 + (eˣ−1)^k) | Π(1 + t^k) |
| A306082 | Π_k 1/(1 − (eˣ−1)^{k²}) | Π 1/(1 − t^{k²}) |
| A316142 | Π_k(1 + (eˣ−1)^k)² | Π(1 + t^k)² |
| A316143 | Π_k 1/(1 − (eˣ−1)^k)² | Π 1/(1 − t^k)² |
| A316144 | Π_k((1 + (eˣ−1)^k)/(1 − (eˣ−1)^k))² | Π((1 + t^k)/(1 − t^k))² |
| A006531 (semiorders) | C(1 − e^{−x}), C the Catalan g.f. | C(t/(1+t)) |
| A064618 | Σ m!(eˣ − 1)^m | Σ m!·t^m |
| A052895 | (1 − √(5 − 4eˣ))/(2(eˣ − 1)) | C(t) |
| A354242 | 1/√(5 − 4eˣ) | (1 − 4t)^{−1/2} = Σ C(2m, m)t^m |
| A354253 | 1/√(9 − 8eˣ) | (1 − 8t)^{−1/2} = Σ C(2m, m)2^m t^m |
| A320352 | (eˣ − 1)/(eˣ − e^{2x} + 1) | t/(1 − t − t²) |
| A355409 | 1/(1 + e^{2x} − e^{3x}) | 1/(1 − t − 2t² − t³) |
| A301921 | the continued fraction 1/(1 − t/(1 − t²/(1 − …))) | integral continued fraction in t |
| A215066 | Σ_n Π_{k≤n}(e^{(2k−1)x} − 1) | each factor (1+t)^{2k−1} − 1 is divisible by t, so the sum converges in Z[[t]] |

**A179929**, e.g.f. 3/(1 + 2e^{−3x}). Write k = 3^e·k′ with gcd(k′, 3) = 1.
- **Mod k′.** In terms of t = eˣ − 1, F(t) = (1+t)³/(1 + t + t² + t³/3), whose coefficients are k′-integral, so the lemma applies.
- **Mod 3^e.** With y = 3x and u = e^y − 1, we get a(n) = 3ⁿ·Σ_m β_m·m!·S₂(n, m), where β_m ∈ 3^{−m}Z. So v₃(a(n)) ≥ n + min_{m≤n}(v₃(m!) − m) ≥ n/2 − log₃(n) − 1, which tends to ∞. Hence a(n) ≡ 0 mod 3^e for all large n.

Combining the two parts gives eventual periodicity mod k, with period dividing λ(k′), which divides φ(k).

**Remarks.**
- For the Fubini numbers (A000670) this periodicity is classical; it is included for completeness.
- The lemma gives the stronger statement that the period divides λ(k), not just φ(k).
- **Only partly covered:** A365782, A365794, A365777, A276371, A383165, A383166 and A370092. Their F has 2-power denominators, so the lemma proves eventual periodicity for odd k only; the even case is open. A276371 additionally needs rewriting in terms of e^{x/2} first.
