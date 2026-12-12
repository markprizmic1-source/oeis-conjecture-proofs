import Mark.Cor6

open Set Complex
open scoped Real

namespace MarkSchanuel

local notation "E" => ((Real.exp 1 : ℝ) : ℂ)

theorem linInd_one_piI : LinearIndependent ℚ ![(1 : ℂ), (π : ℂ) * I] := by
  rw [LinearIndependent.pair_iff]
  intro s t h
  simp only [Rat.smul_def] at h
  have him := congrArg Complex.im h
  have hre := congrArg Complex.re h
  simp at him hre
  exact ⟨hre, him⟩

/-- Schanuel (n = 2, z = 1, πi): `e` is not algebraic over `ℚ[π]`. -/
theorem e_not_alg_pi (hS : SchanuelStatement)
    (h : IsAlgebraic (Algebra.adjoin ℚ {(π : ℂ)}) E) : False := by
  have := le_encard hS 2 _ linInd_one_piI {(π : ℂ)} ?_
  · have := this.trans (enc1 _); norm_num at this
  intro g hg
  simp only [Set.mem_union, Set.mem_range, Fin.exists_fin_two, Function.comp_apply,
    Matrix.cons_val_zero, Matrix.cons_val_one] at hg
  rcases hg with (rfl | rfl) | (rfl | rfl)
  · exact alg_rat isAlgebraic_one
  · exact alg_mul (alg_mem rfl) (alg_rat alg_I)
  · rw [← Complex.ofReal_one, ← Complex.ofReal_exp]; exact h
  · exact alg_minusone

theorem transcendental_e_add_pi (hS : SchanuelStatement) :
    Transcendental ℚ (Real.exp 1 + π) := by
  intro halg
  apply e_not_alg_pi hS
  have : E = ((Real.exp 1 + π : ℝ) : ℂ) + -(π : ℂ) := by push_cast; ring
  rw [this]
  exact alg_add (alg_rat (alg_ofReal halg)) (alg_neg (alg_mem rfl))

theorem transcendental_e_mul_pi (hS : SchanuelStatement) :
    Transcendental ℚ (Real.exp 1 * π) := by
  intro halg
  apply e_not_alg_pi hS
  have hp : (π : ℂ) ≠ 0 := by exact_mod_cast Real.pi_ne_zero
  have : E = ((Real.exp 1 * π : ℝ) : ℂ) * (π : ℂ)⁻¹ := by push_cast; field_simp
  rw [this]
  exact alg_mul (alg_rat (alg_ofReal halg)) (alg_inv (alg_mem rfl))

end MarkSchanuel
