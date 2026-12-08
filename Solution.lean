module

public import DensityFromRH

/-!
# Proofs of the statements in `Challenge.lean`

The proofs are in `DensityFromRH/Basic.lean`.
-/

@[expose] public section

namespace DensityFromRH

theorem zeroCount_half_le (ε : ℝ) (hε : 0 < ε) : ∃ C : ℝ, 0 < C ∧ ∀ T : ℝ, 2 ≤ T →
    (Complex.zeroCountOn riemannZeta {s : ℂ | 1 / 2 ≤ s.re ∧ s.re ≤ 1 ∧ 0 < s.im ∧ s.im ≤ T} : ℝ) ≤
      C * T ^ (1 + ε) :=
  zeroCount_half_le_core ε hε

theorem density_hypothesis_of_RH (hRH : RiemannHypothesis) (ε : ℝ) (hε : 0 < ε) :
    ∃ C : ℝ, 0 < C ∧ ∀ σ T : ℝ, 1 / 2 ≤ σ → σ ≤ 1 → 2 ≤ T →
      (DensityHypothesis.zetaZeroCount σ T : ℝ) ≤ C * T ^ (2 * (1 - σ) + ε) :=
  density_hypothesis_core hRH ε hε

end DensityFromRH
