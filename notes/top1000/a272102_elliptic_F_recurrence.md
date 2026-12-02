# A272102: recurrence for the Taylor coefficients of F(m, φ)

**Sequence.** F(m, φ) = ∫₀^φ dθ/√(1 − m sin²θ) = Σ_{h odd} (Σ_s t(h,s) m^s) φ^h/h!. The table lists t(h,s) for odd h and 0 ≤ s ≤ (h−1)/2.

**Conjecture (F. Franco, 2016).** For s > 0:
- t(h,s) = −((2s)²·t(h−2,s) − (2s−1)²·t(h−2,s−1)), with t(1,0) = 1, t(h,0) = 0 for h > 1, and t(h,s) = 0 for odd h ≤ 2s−1.

The entry also states:
- t(h,1) = (−1)^{(h+1)/2}·4^{(h−3)/2} for h > 1;
- t(h,2) = (−1)^{(h−1)/2}·(16·t(h−2,2) + 9·2^{h−5}) for h > 3.

**Status.**
- The recurrence, the boundary values and the t(h,1) formula are proved below.
- The t(h,2) formula is true only in absolute value: |t(h,2)| = 16·|t(h−2,2)| + 9·2^{h−5}. Read literally with signed t it fails at h = 9: it gives 16·(−180) + 144 = −2736, but t(9,2) = 3024. The signed form that follows from the recurrence is t(h,2) = −16·t(h−2,2) + 9·(−1)^{(h−1)/2}·2^{h−5}.
- The worked example in the entry has a typo: t(9,5) should read t(9,3).

## Proof

Expand the integrand:

  ∂F/∂φ = (1 − m sin²φ)^{−1/2} = Σ_s c_s m^s sin^{2s}φ,  with c_s = C(2s,s)/4^s.

Write e_s(n) = n![φⁿ] sin^{2s}φ. Then

  t(h,s) = c_s·e_s(h−1).

Let u_s = sin^{2s}φ. Then

  u_s'' = 2s(2s−1)·sin^{2s−2}φ·cos²φ − 2s·sin^{2s}φ = −(2s)²·u_s + 2s(2s−1)·u_{s−1},

so e_s(n+2) = −(2s)²·e_s(n) + 2s(2s−1)·e_{s−1}(n). Multiplying by c_s and using c_s/c_{s−1} = (2s−1)/(2s) gives

  t(h,s) = −(2s)²·t(h−2,s) + (2s−1)²·t(h−2,s−1).

The boundary values follow directly:
- u₀ = 1, so t(1,0) = 1 and t(h,0) = 0 for h > 1.
- u_s = O(φ^{2s}), so t(h,s) = 0 for h − 1 < 2s.

For s = 1, sin²φ = (1 − cos 2φ)/2 gives e₁(n) = (−1)^{n/2+1}·2^{n−1} for even n ≥ 2. Hence t(h,1) = (−1)^{(h+1)/2}·2^{h−3}.

**Closed form.** From sin^{2s}φ = 4^{−s}·[C(2s,s) + 2·Σ_{j=1}^{s} (−1)^j C(2s, s−j) cos 2jφ], for odd h ≥ 3:

  t(h,s) = (C(2s,s)/4^s)·2^{1−2s}·Σ_{j=1}^{s} (−1)^{j+(h−1)/2}·C(2s, s−j)·(2j)^{h−1}. ∎

(The same derivative identity handles the second-kind analogue A120362, which has a separate OMA formal proof. This note covers the first-kind table, which that proof does not.)

## Verification

`scripts/top1000/check_a272102.py` checks:
- the closed form against the DATA and against a sympy series expansion;
- the recurrence, the boundary values and t(h,1) for h ≤ 41;
- the signed failure of the stated t(h,2) formula at h = 9, and the corrected forms.
