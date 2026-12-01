# Bala's S-fraction conjecture for 1/(r+1 − r·e^{sx})^{m/s}

Mark Vladimir Prizmic, December 2026. Covers OEIS A346982, A346983, A346984, A346985, A365555, A365556, A365557, and Peter Bala's general statement given on those pages.

## Statement (Bala, 2023)
Let a(n) = n! [x^n] (r+1 − r e^{sx})^{−m/s}. Then the ordinary generating function is the S-fraction

    Σ a(n) tⁿ = 1/(1 − α₁t/(1 − α₂t/(1 − α₃t/(1 − ⋯)))),
    α_{2k−1} = r(m + (k−1)s),   α_{2k} = k·s(r+1)   (k ≥ 1).

## Proof
**Reduction to s = 1.** Replacing x by sx multiplies a(n) by sⁿ. Under that change the exponent m/s plays the role of m with s = 1, and an S-fraction in st has every αᵢ multiplied by s. So it suffices to take s = 1:

    g(x) = (1 − r u)^{−m},  u = eˣ − 1,

and to show α_{2k−1} = r(m+k−1), α_{2k} = k(r+1).

**An exponential Riordan array.** Put f = u/(1 − ru) and let L = [g, f] be the exponential Riordan array, L_{n,k} = n! [xⁿ] g f^k/k!. Column 0 of L is a(n). Writing t = f gives u = t/(1+rt) and 1 − ru = 1/(1+rt). Hence:

- f′ = eˣ/(1−ru)² = A(f), where A(t) = (1+(r+1)t)(1+rt) = 1 + a₁t + a₂t², with a₁ = 2r+1 and a₂ = r(r+1);
- g′/g = m r eˣ/(1−ru) = Z(f), where Z(t) = mr(1+(r+1)t) = z₀ + z₁t, with z₀ = mr and z₁ = mr(r+1).

**Tridiagonal recurrence.** Let c_k = g f^k/k!. Then

    c_k′ = Z(f) c_k + A(f) g f^{k−1}/(k−1)!
         = c_{k−1} + (z₀ + k a₁) c_k + (k+1)(z₁ + k a₂) c_{k+1},

using f·c_k = (k+1)c_{k+1} and f²·g f^{k−1}/(k−1)! = (k+1)k·c_{k+1}. Comparing coefficients of xⁿ/n! gives

    L_{n+1,k} = L_{n,k−1} + b_k L_{n,k} + λ_{k+1} L_{n,k+1},
    b_k = mr + k(2r+1),   λ_k = k(z₁ + (k−1)a₂) = k r (r+1)(m+k−1).

So L_{n,k} is the weighted count of Motzkin paths from height 0 to height k with n steps: up-steps have weight 1, a level step at height k has weight b_k, and a down-step from height k has weight λ_k. By Flajolet's theorem (Combinatorial aspects of continued fractions, 1980), Σ a(n) tⁿ is the J-fraction with coefficients b_k and λ_k.

**Contraction to the S-fraction.** An S-fraction with coefficients α contracts to the J-fraction with b₀ = α₁, b_k = α_{2k} + α_{2k+1} and λ_k = α_{2k−1}α_{2k}. With α_{2k−1} = r(m+k−1) and α_{2k} = k(r+1):

- α₁ = rm = b₀;
- α_{2k} + α_{2k+1} = k(r+1) + r(m+k) = mr + k(2r+1) = b_k;
- α_{2k−1}α_{2k} = k r(r+1)(m+k−1) = λ_k.

The contraction identity is a formal identity of power series, so the S-fraction holds. ∎

## Remarks
- The identity holds for arbitrary complex r, m, s, as an identity of formal power series in t whose coefficients are polynomials in r, m, s.
- The tool is standard: exponential Riordan arrays with linear Z and quadratic A have tridiagonal production matrices (Barry, JIS 2011, arXiv:1102.0921; Chen–Liang–Wang, arXiv:2006.14485, Thm 3.9). We record the application because the seven OEIS entries list the continued fractions as conjectural. When r, m, s > 0, all αᵢ > 0, so the Hankel determinants of a(n) are positive, and by Chen–Liang–Wang the Hankel matrix is totally positive.
- **Check:** `scripts/bala_sfraction_check.py` computes α₁..α₁₂ exactly from Hankel determinants for all seven entries and for 20 random (r, m, s). All agree.
