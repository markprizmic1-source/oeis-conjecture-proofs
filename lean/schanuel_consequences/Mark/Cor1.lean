import Mark.Core

open Set Complex
open scoped Real

namespace MarkSchanuel

variable {T : Set ℂ}

theorem alg_rat {x : ℂ} (h : IsAlgebraic ℚ x) : IsAlgebraic (Algebra.adjoin ℚ T) x :=
  h.extendScalars (algebraMap ℚ (Algebra.adjoin ℚ T)).injective

theorem alg_mem {x : ℂ} (h : x ∈ T) : IsAlgebraic (Algebra.adjoin ℚ T) x :=
  isAlgebraic_algebraMap (⟨x, Algebra.subset_adjoin h⟩ : Algebra.adjoin ℚ T)

theorem alg_iff {x : ℂ} : IsAlgebraic (Algebra.adjoin ℚ T) x ↔
    IsIntegral (IntermediateField.adjoin ℚ T) x := by
  rw [← IntermediateField.isAlgebraic_adjoin_iff, isAlgebraic_iff_isIntegral]

theorem alg_mul {x y : ℂ} (hx : IsAlgebraic (Algebra.adjoin ℚ T) x)
    (hy : IsAlgebraic (Algebra.adjoin ℚ T) y) : IsAlgebraic (Algebra.adjoin ℚ T) (x * y) :=
  alg_iff.mpr ((alg_iff.mp hx).mul (alg_iff.mp hy))

theorem alg_add {x y : ℂ} (hx : IsAlgebraic (Algebra.adjoin ℚ T) x)
    (hy : IsAlgebraic (Algebra.adjoin ℚ T) y) : IsAlgebraic (Algebra.adjoin ℚ T) (x + y) :=
  alg_iff.mpr ((alg_iff.mp hx).add (alg_iff.mp hy))

theorem alg_neg {x : ℂ} (hx : IsAlgebraic (Algebra.adjoin ℚ T) x) :
    IsAlgebraic (Algebra.adjoin ℚ T) (-x) :=
  alg_iff.mpr (alg_iff.mp hx).neg

theorem alg_inv {x : ℂ} (hx : IsAlgebraic (Algebra.adjoin ℚ T) x) :
    IsAlgebraic (Algebra.adjoin ℚ T) x⁻¹ := by
  rw [alg_iff, ← isAlgebraic_iff_isIntegral] at *
  exact hx.inv

theorem alg_of_pow {x : ℂ} {n : ℕ} (hn : 0 < n) (hx : IsAlgebraic (Algebra.adjoin ℚ T) (x ^ n)) :
    IsAlgebraic (Algebra.adjoin ℚ T) x := by
  rw [alg_iff, ← isAlgebraic_iff_isIntegral] at *
  exact (IsAlgebraic.of_pow hn hx)

theorem alg_ofReal {r : ℝ} (h : IsAlgebraic ℚ r) : IsAlgebraic ℚ (r : ℂ) :=
  h.algHom (Complex.ofRealAm.restrictScalars ℚ)

theorem alg_I : IsAlgebraic ℚ Complex.I := by
  refine ⟨Polynomial.X ^ 2 + 1, ?_, ?_⟩
  · intro h
    have := congrArg (Polynomial.eval 0) h
    simp at this
  · simp

theorem log_pi_pos : 0 < Real.log π := Real.log_pos (by linarith [Real.pi_gt_three])

theorem linInd_piI_log_pi : LinearIndependent ℚ ![(π : ℂ) * I, ((Real.log π : ℝ) : ℂ)] := by
  rw [LinearIndependent.pair_iff]
  intro s t h
  simp only [Rat.smul_def] at h
  have him := congrArg Complex.im h
  have hre := congrArg Complex.re h
  simp at him hre
  refine ⟨him, ?_⟩
  rcases hre with h | h | h
  · exact h
  · linarith [Real.pi_gt_three]
  · linarith [Real.pi_gt_three]

/-- Schanuel ⇒ `log π` is transcendental. -/
theorem transcendental_log_pi (hS : SchanuelStatement) : Transcendental ℚ (Real.log π) := by
  intro halg
  have := le_encard hS 2 _ linInd_piI_log_pi {(π : ℂ)} ?_
  · simp at this
  intro g hg
  simp only [Set.mem_union, Set.mem_range, Fin.exists_fin_two, Function.comp_apply,
    Matrix.cons_val_zero, Matrix.cons_val_one] at hg
  rcases hg with (rfl | rfl) | (rfl | rfl)
  · exact alg_mul (alg_mem rfl) (alg_rat alg_I)
  · exact alg_rat (alg_ofReal halg)
  · rw [Complex.exp_pi_mul_I]
    exact alg_neg (alg_rat isAlgebraic_one)
  · rw [← Complex.ofReal_exp, Real.exp_log Real.pi_pos]
    exact alg_mem rfl

end MarkSchanuel
