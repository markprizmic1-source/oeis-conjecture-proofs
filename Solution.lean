module

public import LindelofGRH

/-!
# Proofs of the statements in `Challenge.lean`

`LindelofGRH/Littlewood.lean` proves Littlewood's argument for any function with the properties
`LindelofGRH.Hyp`; `LindelofGRH/Dirichlet.lean` checks them for `L(·, χ)` and for
`s ↦ conj L(conj s, χ)` under GRH; `LindelofGRH/Main.lean` combines them.
-/

@[expose] public section

namespace Lindelof

theorem lindeloef_hypothesis_dirichletL_of_GRH (hGRH : DirichletLNonvanishingRightOfHalf)
    {N : ℕ} [NeZero N] (χ : DirichletCharacter ℂ N) :
    ∀ ε : ℝ, ε > 0 → ∃ C : ℝ, ∀ t : ℝ,
      ‖DirichletCharacter.LFunction χ (1 / 2 + t * Complex.I)‖ ≤ C * (1 + |t|) ^ ε :=
  LindelofGRH.lindelof_LFunction_of_GRH hGRH χ

theorem lindeloef_hypothesis_of_GRH (hGRH : DirichletLNonvanishingRightOfHalf) :
    ∀ ε : ℝ, ε > 0 → ∃ C : ℝ, ∀ t : ℝ,
      ‖riemannZeta (1 / 2 + t * Complex.I)‖ ≤ C * (1 + |t|) ^ ε :=
  LindelofGRH.lindelof_zeta_of_GRH hGRH

end Lindelof
