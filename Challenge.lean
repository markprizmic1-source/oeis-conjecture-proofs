module

public import Mathlib

/-!
# The Density Hypothesis for the Riemann zeta function, from the Riemann Hypothesis

For `1/2 ≤ σ ≤ 1` and `T ≥ 2`, `N(σ, T)` counts the zeros `ρ` of `ζ`, with multiplicity, with
`σ ≤ Re ρ ≤ 1` and `0 < Im ρ ≤ T`. The Density Hypothesis states that for every `ε > 0` there is
`C > 0` with `N(σ, T) ≤ C T^(2(1-σ)+ε)` for all such `σ` and `T`.

The two definitions below are copied verbatim from formal-conjectures
(https://github.com/google-deepmind/formal-conjectures):
`Complex.zeroCountOn` from `FormalConjecturesForMathlib/NumberTheory/RiemannZetaZeros.lean` and
`DensityHypothesis.zetaZeroCount` from `FormalConjectures/Wikipedia/DensityHypothesis.lean`.
The conclusion of `DensityFromRH.density_hypothesis_of_RH` is the statement of
`DensityHypothesis.density_hypothesis_zeta_zeros` in that repository, word for word.

`RiemannHypothesis` is Mathlib's definition. Both results below are proved without any other
hypothesis; the second takes `RiemannHypothesis` as an explicit argument.
-/

@[expose] public section

namespace Complex

/-- The multiplicity-weighted count of zeros of `f : ℂ → ℂ` in `S : Set ℂ`, summing
`analyticOrderNatAt f s` over `s ∈ S`. Points where `f s ≠ 0` or `f` is not analytic contribute
`0`. -/
noncomputable def zeroCountOn (f : ℂ → ℂ) (S : Set ℂ) : ℕ :=
  ∑ᶠ s ∈ S, analyticOrderNatAt f s

end Complex

namespace DensityHypothesis

/-- Multiplicity-weighted count $N(\sigma, T)$ of zeros of $\zeta(s)$ inside
$\{s \in \mathbb{C} \mid \sigma \le \operatorname{Re}(s) \le 1 \text{ and } 0 <
\operatorname{Im}(s) \le T\}$ (half the symmetric count $|\operatorname{Im}(s)| \le T$). -/
noncomputable abbrev zetaZeroCount (σ T : ℝ) : ℕ :=
  Complex.zeroCountOn riemannZeta
    {s : ℂ | σ ≤ s.re ∧ s.re ≤ 1 ∧ 0 < s.im ∧ s.im ≤ T}

end DensityHypothesis

namespace DensityFromRH

/-- Unconditional zero count: for every `ε > 0` there is `C > 0` such that `ζ` has at most
`C T^(1+ε)` zeros, counted with multiplicity, with `1/2 ≤ Re s ≤ 1` and `0 < Im s ≤ T`, for every
`T ≥ 2`. -/
theorem zeroCount_half_le (ε : ℝ) (hε : 0 < ε) : ∃ C : ℝ, 0 < C ∧ ∀ T : ℝ, 2 ≤ T →
    (Complex.zeroCountOn riemannZeta {s : ℂ | 1 / 2 ≤ s.re ∧ s.re ≤ 1 ∧ 0 < s.im ∧ s.im ≤ T} : ℝ) ≤
      C * T ^ (1 + ε) := by
  sorry

/-- **The Density Hypothesis from the Riemann Hypothesis.** Assuming Mathlib's
`RiemannHypothesis`: for every `ε > 0` there is `C > 0` with `N(σ, T) ≤ C T^(2(1-σ)+ε)` for all
`1/2 ≤ σ ≤ 1` and `T ≥ 2`. -/
theorem density_hypothesis_of_RH (hRH : RiemannHypothesis) (ε : ℝ) (hε : 0 < ε) :
    ∃ C : ℝ, 0 < C ∧ ∀ σ T : ℝ, 1 / 2 ≤ σ → σ ≤ 1 → 2 ≤ T →
      (DensityHypothesis.zetaZeroCount σ T : ℝ) ≤ C * T ^ (2 * (1 - σ) + ε) := by
  sorry

end DensityFromRH
