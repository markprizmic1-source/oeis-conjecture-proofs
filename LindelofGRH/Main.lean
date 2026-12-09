module

public import LindelofGRH.Dirichlet

/-!
# The Lindelöf hypothesis for Dirichlet `L`-functions from GRH

`LindelofGRH.lindelof_LFunction_of_GRH`: under GRH for Dirichlet `L`-functions (in the form
`DirichletLNonvanishingRightOfHalf` of `leanprover-community/riemann-hypothesis`), for every
Dirichlet character `χ` and every `ε > 0` there is `C` with
`‖L(1/2 + t i, χ)‖ ≤ C (1 + |t|)^ε` for all real `t`.

For `t ≥ T` this is `F_half_le` for `F = L(·, χ)`; for `t ≤ -T` it is `F_half_le` for
`F(s) = conj L(conj s, χ)`; for `|t| ≤ T` it follows from continuity. The case `N = 1` is the
Lindelöf hypothesis for `ζ` (`lindelof_zeta_of_GRH`).
-/

@[expose] public section

open Complex Metric Set Filter Topology ComplexConjugate

noncomputable section

namespace LindelofGRH

/-- **The Lindelöf hypothesis for Dirichlet `L`-functions (`t`-aspect) from GRH.** -/
theorem lindelof_LFunction_of_GRH (hGRH : DirichletLNonvanishingRightOfHalf)
    {N : ℕ} [NeZero N] (χ : DirichletCharacter ℂ N) :
    ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, ∀ t : ℝ,
      ‖DirichletCharacter.LFunction χ (1 / 2 + t * I)‖ ≤ C * (1 + |t|) ^ ε := by
  intro ε hε
  obtain ⟨T₁, C₁, hT₁, hC₁, h₁⟩ := F_half_le (hyp_upper hGRH χ) hε
  obtain ⟨T₂, C₂, hT₂, hC₂, h₂⟩ := F_half_le (hyp_lower hGRH χ) hε
  set T := max T₁ T₂ with hT
  have hne : ∀ t : ℝ, (1 / 2 + (t : ℂ) * I) ≠ 1 := by
    intro t h
    have := congrArg Complex.re h
    norm_num at this
  have hcont : ContinuousOn
      (fun t : ℝ => ‖DirichletCharacter.LFunction χ (1 / 2 + (t : ℂ) * I)‖) (Icc (-T) T) := by
    intro t _
    apply ContinuousAt.continuousWithinAt
    have hc1 : ContinuousAt (fun x : ℝ => (1 / 2 : ℂ) + (x : ℂ) * I) t := by fun_prop
    have hc2 : ContinuousAt (DirichletCharacter.LFunction χ) (1 / 2 + (t : ℂ) * I) :=
      (DirichletCharacter.differentiableAt_LFunction χ _ (Or.inl (hne t))).continuousAt
    exact (ContinuousAt.comp (g := DirichletCharacter.LFunction χ)
      (f := fun x : ℝ => (1 / 2 : ℂ) + (x : ℂ) * I) hc2 hc1).norm
  obtain ⟨M, hM⟩ := isCompact_Icc.exists_bound_of_continuousOn hcont
  refine ⟨max (max C₁ C₂) M, fun t => ?_⟩
  have h1 : 1 ≤ (1 + |t|) ^ ε := Real.one_le_rpow (by linarith [abs_nonneg t]) hε.le
  rcases le_or_gt T |t| with h | h
  · rcases le_or_gt 0 t with ht | ht
    · have htT : T₁ ≤ t := by
        rw [abs_of_nonneg ht] at h
        exact le_trans (le_max_left _ _) h
      rw [abs_of_nonneg ht]
      calc ‖DirichletCharacter.LFunction χ (1 / 2 + (t : ℂ) * I)‖ ≤ C₁ * (1 + t) ^ ε := h₁ t htT
        _ ≤ max (max C₁ C₂) M * (1 + t) ^ ε :=
            mul_le_mul_of_nonneg_right (le_trans (le_max_left _ _) (le_max_left _ _))
              (Real.rpow_nonneg (by linarith) _)
    · have htT : T₂ ≤ -t := by
        rw [abs_of_neg ht] at h
        exact le_trans (le_max_right _ _) h
      have h2 := h₂ (-t) htT
      have e : conj ((1 / 2 : ℂ) + ((-t : ℝ) : ℂ) * I) = 1 / 2 + (t : ℂ) * I := by
        apply Complex.ext <;> simp
      rw [e, RCLike.norm_conj] at h2
      rw [abs_of_neg ht]
      calc ‖DirichletCharacter.LFunction χ (1 / 2 + (t : ℂ) * I)‖ ≤ C₂ * (1 + -t) ^ ε := h2
        _ ≤ max (max C₁ C₂) M * (1 + -t) ^ ε :=
            mul_le_mul_of_nonneg_right (le_trans (le_max_right _ _) (le_max_left _ _))
              (Real.rpow_nonneg (by linarith) _)
  · have ht : t ∈ Icc (-T) T := by
      rw [abs_lt] at h
      exact ⟨h.1.le, h.2.le⟩
    have hMt := hM t ht
    rw [Real.norm_eq_abs, abs_of_nonneg (norm_nonneg _)] at hMt
    have hM0 : 0 ≤ M := le_trans (norm_nonneg _) hMt
    calc ‖DirichletCharacter.LFunction χ (1 / 2 + (t : ℂ) * I)‖ ≤ M := hMt
      _ ≤ max (max C₁ C₂) M := le_max_right _ _
      _ = max (max C₁ C₂) M * 1 := (mul_one _).symm
      _ ≤ max (max C₁ C₂) M * (1 + |t|) ^ ε :=
          mul_le_mul_of_nonneg_left h1 (le_trans hM0 (le_max_right _ _))

/-- **The Lindelöf hypothesis for `ζ` from GRH** (the case `N = 1`). -/
theorem lindelof_zeta_of_GRH (hGRH : DirichletLNonvanishingRightOfHalf) :
    ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, ∀ t : ℝ,
      ‖riemannZeta (1 / 2 + t * I)‖ ≤ C * (1 + |t|) ^ ε := by
  intro ε hε
  obtain ⟨C, hC⟩ := lindelof_LFunction_of_GRH hGRH (1 : DirichletCharacter ℂ 1) ε hε
  refine ⟨C, fun t => ?_⟩
  have := hC t
  rwa [DirichletCharacter.LFunction_modOne_eq] at this

end LindelofGRH
