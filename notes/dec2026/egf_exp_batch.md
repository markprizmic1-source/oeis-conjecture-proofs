# Four e.g.f. congruences: A226838, A226890, A138738, A380056

Three of these entries ask "if true, why?".

**Method (Hurwitz series).** Write x^{[m]} = x^m/m!, and recall:
- the divided powers h^{[j]} of an integral series h with h(0) = 0 are integral;
- so exp(M·h) = Σ_j M^j·h^{[j]} ≡ 1 mod M;
- if an exponent equals x + M·h, then exp(x + M·h) ≡ eˣ mod M, and eˣ has every Hurwitz coefficient equal to 1.

## A226838: exp(Σ_n x^{n²}/n^n), a(n) ≡ 1 mod 6
**Proof.** We have x^{n²}/n^n = c_n·x^{[n²]}, with c_n = (n²)!/n^n. Factor it as

  c_n = [(n²)!/(n!)^n]·((n−1)!)^n.

The first factor is a multinomial coefficient. For n ≥ 4, (n−1)! is divisible by 6. Directly, c_2 = 24/4 = 6 and c_3 = 9!/27 = 13440, which is divisible by 6. So the exponent is x + 6h with h integral, and a(n) ≡ 1 mod 6. ∎

## A226890: exp(Σ_n σ_n(n)·x^{n²}/n^n), a(n) ≡ 1 mod 30
**Proof.** Here the coefficient is c_n = σ_n(n)·(n²)!/n^n.
- n = 2: c_2 = 5·6 = 30.
- n = 3: c_3 = 28·13440, which is divisible by 30.
- n = 4: 16!/256 is divisible by 30.
- n = 5: 25! contains 5^6, so 25!/5^5 is still divisible by 5, and also by 6.
- n ≥ 6: ((n−1)!)^n is divisible by 30.

So the exponent is x + 30h, and a(n) ≡ 1 mod 30. ∎

## A138738: exp(x·exp(x²·exp(x³·…))), a(n) ≡ 1 mod 6
**Setup.** Define B_k = exp(x^k·B_{k+1}). Modulo x^N, B_k = 1 for k ≥ N, so the nesting is finite and every B_k is integral.

**Proof.**
- **k ≥ 3.** x^k·B_{k+1} = k!·x^{[k]}·B_{k+1} ≡ 0 mod 6, so B_k ≡ 1 mod 6.
- **Mod 2.** x²·B₃ = 2x^{[2]}·B₃, so B₂ = 1 + 2w. Then x·B₂ = x + 2xw, and A = exp(x·B₂) ≡ eˣ mod 2.
- **Mod 3.** Since B₃ ≡ 1 mod 6, B₂ ≡ exp(x²) mod 3. In Hurwitz form exp(x²) = Σ_m ((2m)!/m!)·x^{[2m]}, and (2m)!/m! = (m+1)⋯(2m) is divisible by 3 for m ≥ 2. So B₂ ≡ 1 + 2x^{[2]}. Then x·B₂ = x + 2x·x^{[2]} = x + 6x^{[3]} ≡ x mod 3, and A ≡ eˣ mod 3.

Hence a(n) ≡ 1 mod 6. ∎

## A380056: (eˣ − 1)/cos(2x), a(n) ≡ 1 mod 4 for n ≥ 1
**Proof.** In Hurwitz form 1/cos(2x) = Σ_m E_{2m}·4^m·x^{[2m]}, which is ≡ 1 mod 4. The Hurwitz product of integral series respects congruences, so the e.g.f. is ≡ eˣ − 1 mod 4. ∎

**Checked** against the data: 26, 24, 22 and 22 terms respectively.
