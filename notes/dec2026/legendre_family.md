# Bala's Legendre-power supercongruences: A364116, A364117, A364301, A364302 (case k = 1)

Mark Vladimir Prizmic, December 2026.

**Setup.** Write P_n = Legendre_P(n, ·). The four sequences are:

- A364116(n) = [xⁿ] (1−x)⁻¹ P_n((1+x)/(1−x))ⁿ
- A364117(n) = [xⁿ] (1−x)⁻¹ P_n((1+x)/(1−x))ⁿ⁺¹
- A364301(n) = [xⁿ] (1+x)⁻¹ P_n((1−x)/(1+x))⁻ⁿ
- A364302(n) = [xⁿ] (1+x)⁻¹ P_n((1−x)/(1+x))⁻ⁿ⁻¹

Substituting x → −x shows A364301/2(n) = (−1)ⁿ [xⁿ] (1−x)⁻¹ P_n((1+x)/(1−x))^e, with e = −n and e = −n−1 respectively. So all four sequences have the form

    a_e(n) = ±[xⁿ] (1−x)⁻¹ P_n((1+x)/(1−x))^e.

Throughout, p ≥ 5 is prime. Write H_m = Σ_{t≤m} 1/t and H^{(2)} = Σ_{t<p} 1/t².

## Theorem
For every prime p ≥ 5:

| sequence | a(p) | a(p−1) |
|---|---|---|
| A364116 | ≡ 2p+1 (mod p⁴) | ≡ 1 (mod p³) |
| A364117 | ≡ 2p+3 (mod p³) | ≡ 1 (mod p⁴) |
| A364301 | ≡ 2p−1 (mod p⁴) | ≡ 1 (mod p³) |
| A364302 | ≡ 2p+1 (mod p³) | ≡ 1 (mod p⁴) |

These are exactly the k = 1 cases of all of Bala's conjectures in the four entries. The generalisations to a(p^k) and a(p^k−1) remain open.

**Correction.** A364116 conjecture 1 is stated for p ≥ 3, but it fails at p = 3: a(3) = 5623 and 5623 − 7 = 5616 ≢ 0 (mod 81). At p = 3 the congruence holds only mod 27.

## Proof for a(p)
Use the classical identity

    P_n((1+x)/(1−x)) = (1−x)⁻ⁿ S_n(x),   S_n(x) = Σ_k C(n,k)² x^k.

Then a_e(n) = ±[xⁿ] (1−x)^{−ne−1} S_n(x)^e. For n = p (odd), write

    S_p = 1 + x^p + p²R(x),   R = Σ_{j=1}^{p−1} R_j x^j,   R_j = C(p,j)²/p² ∈ ℤ.

Two facts about R:

- Σ_j R_j = (C(2p,p) − 2)/p² ≡ 0 (mod p), by Wolstenholme's C(2p,p) ≡ 2 (mod p³).
- For |e| ∈ {p, p+1}, the binomial expansion of S_p^e in powers of p²R gives

      S_p^e ≡ (1+x^p)^e + e·p²R·(1+x^p)^{e−1}   (mod p⁴),

  because the next term C(e,2)p⁴R² vanishes mod p⁴. Here e·p² is ≡ 0 mod p³ when p | e.

Now take [x^p] of (1−x)^{−pe−1} S_p^e. The contributions are:

- **j = 0:** the term C(pe+p, p) (in the form C(N+p−1, p) with N = pe+1).
- **j = p:** [x^p](1+x^p)^e = e.
- **0 < j < p:** e·p²·R_j·C(N+p−j−1, p−j). By Lucas, these binomials are all ≡ ε (mod p) with the same sign ε = ±1 for every j. Hence this part is ≡ ε·e·p²·Σ R_j ≡ 0 (mod p³), and also ≡ 0 (mod p⁴) when p | e.

The j = 0 term is evaluated by Jacobsthal's theorem C(ap, bp) ≡ C(a,b) (mod p^{3+v_p(ab(a−b))}):

- **A364116 (e = p):** C(p²+p, p) ≡ p+1 (mod p⁴), so a(p) ≡ (p+1) + p = 2p+1 (mod p⁴).
- **A364117 (e = p+1):** C(p²+2p, p) ≡ p+2 (mod p³), and the j = p term is p+1, so a(p) ≡ 2p+3 (mod p³).
- **A364301 (e = −p):** C(p²−1, p) = C(p², p)(p−1)/p ≡ p−1 (mod p⁴), and the j = p term is [x^p](1−x^p)^{−p} = p, so a(p) ≡ 2p−1 (mod p⁴).
- **A364302 (e = −p−1):** C(p²+p−1, p) = C(p²+p, p)·p/(p+1) ≡ p (mod p⁵), and the j = p term is p+1, so a(p) ≡ 2p+1 (mod p³).

For e = −p and e = −p−1, S_p(−x) has the same shape as S_p(x), and the Lucas signs cancel the alternating signs (−1)^j. ∎

## Proof for a(p−1)
Substitute y = x/(1−x). Then

- x = y/(1+y),
- (1−x)⁻¹ = 1+y,
- dx = dy/(1+y)².

Residue calculus gives

    [xⁿ] (1−x)⁻¹ F = [yⁿ] (1+y)ⁿ F,

and P_n((1+x)/(1−x)) = V_n(y) := Σ_k C(n,k)C(n+k,k) y^k.

Take n = p−1. For 1 ≤ k ≤ p−1, Lucas gives p | C(p−1+k, k), so V = 1 + pW with W = Σ w_k y^k. Furthermore

    w_k = C(p−1,k)C(p−1+k,k)/p ≡ (−1)^k/k · (1 − p/k)   (mod p²).

This uses C(p−1,k) ≡ (−1)^k(1 − pH_k) and C(p−1+k,k) = (p/k)(1 + pH_{k−1} + O(p²)).

Expand V^e by the binomial theorem in pW:

- **e = p or e = −p:** V^e ≡ 1 ± p²W + p³·c·W² (mod p⁴), with c ∈ ℤ_(p). The cubic term carries C(±p, 3)·p³ ≡ 0 (mod p⁴).
- **e = ±(p−1):** V^e ≡ 1 + e·pW + C(e,2)p²W² (mod p³).

Since [y^{p−1}](1+y)^{p−1} = 1, it suffices to prove two facts.

**(A)** α := [y^{p−1}](1+y)^{p−1}W ≡ 0 (mod p²). Using C(p−1, k) ≡ (−1)^k(1 − pH_k),

    α = Σ_k w_k C(p−1,k) ≡ Σ 1/k − pΣ 1/k² − pΣ H_k/k   (mod p²).

Each sum vanishes to the needed order:

- Σ_{k<p} 1/k ≡ 0 (mod p²) by Wolstenholme;
- Σ 1/k² ≡ 0 (mod p);
- Σ H_k/k = (H_{p−1}² + H^{(2)})/2 ≡ 0 (mod p).

**(B)** β := [y^{p−1}](1+y)^{p−1}W² ≡ 0 (mod p). Modulo p, (1+y)^{p−1} ≡ Σ(−y)^m and W ≡ Σ(−y)^k/k, so

    β ≡ Σ_{m+k+l=p−1} 1/(kl) = Σ_{s≤p−1} 2H_{s−1}/s = H_{p−1}² − H^{(2)} ≡ 0   (mod p).

Then:

- **e = (p−1)+1 = p (A364117 at n = p−1)** and **e = −p (A364302):** a(p−1) ≡ 1 ± p²α + p³cβ ≡ 1 (mod p⁴).
- **e = p−1 (A364116)** and **e = −(p−1) (A364301):** a(p−1) ≡ 1 + e·p·α + C(e,2)p²β ≡ 1 (mod p³).

Here (−1)^{p−1} = 1, so there are no sign issues. ∎

## Verification
`leg.py` computes all four sequences from the y-form. It matches the OEIS data and confirms every congruence above for 5 ≤ p ≤ 37, as well as the p = 3 failure of A364116 conjecture 1.
