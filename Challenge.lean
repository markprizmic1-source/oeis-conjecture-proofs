module

public import Mathlib

/-!
# The Lindelöf hypothesis for Dirichlet `L`-functions from GRH

The Lindelöf hypothesis for a Dirichlet `L`-function `L(s, χ)` (in the `t`-aspect) says that
`|L(1/2 + t i, χ)| ≪_{ε, χ} (1 + |t|)^ε` for every `ε > 0`. Littlewood's argument (1912; Titchmarsh
§14.2 for `ζ`) derives it from the generalized Riemann hypothesis.

The hypothesis here is `DirichletLNonvanishingRightOfHalf`, copied word for word from
`src/Statements.lean` of `leanprover-community/riemann-hypothesis` (commit
bb0975594eb45fa46f3432a87b09018b8105db9c): no Dirichlet `L`-function vanishes for `Re s > 1/2`,
apart from the pole of the trivial character at `s = 1`. At that commit, `src/Main.lean` of the
same repository proves it as `theorem LFunction_ne_zero_of_half_lt_re :
DirichletLNonvanishingRightOfHalf` (L. Alpöge's proof, in the condensed edition based on
`lsernau/grh-lean`); the repository's README records that Comparator checks it there. That proof
is not imported here, so both theorems take the statement as an explicit hypothesis.

The second theorem is the case of the character mod `1`, i.e. the Lindelöf hypothesis for `ζ`, in
the form of Problem 7 (`lindeloef_hypothesis`) of the AIM problem list "AI and Number Theory"
(May 2026) with `ε` typed as a real number.
-/

@[expose] public section

/-- GRH for Dirichlet `L`-functions: no `L(s, χ)` vanishes for `Re s > 1/2`, except at the pole of
the trivial character at `s = 1`. Word for word from `src/Statements.lean` of
`leanprover-community/riemann-hypothesis`. -/
def DirichletLNonvanishingRightOfHalf : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0

namespace Lindelof

/-- **The Lindelöf hypothesis for Dirichlet `L`-functions from GRH.** For every Dirichlet
character `χ` and every `ε > 0` there is `C` such that `‖L(1/2 + t i, χ)‖ ≤ C (1 + |t|)^ε` for all
real `t`. -/
theorem lindeloef_hypothesis_dirichletL_of_GRH (hGRH : DirichletLNonvanishingRightOfHalf)
    {N : ℕ} [NeZero N] (χ : DirichletCharacter ℂ N) :
    ∀ ε : ℝ, ε > 0 → ∃ C : ℝ, ∀ t : ℝ,
      ‖DirichletCharacter.LFunction χ (1 / 2 + t * Complex.I)‖ ≤ C * (1 + |t|) ^ ε := by
  sorry

/-- **The Lindelöf hypothesis for `ζ` from GRH.** -/
theorem lindeloef_hypothesis_of_GRH (hGRH : DirichletLNonvanishingRightOfHalf) :
    ∀ ε : ℝ, ε > 0 → ∃ C : ℝ, ∀ t : ℝ,
      ‖riemannZeta (1 / 2 + t * Complex.I)‖ ≤ C * (1 + |t|) ^ ε := by
  sorry

end Lindelof
