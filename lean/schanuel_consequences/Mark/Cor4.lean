import Mark.Cor3

open Set Complex
open scoped Real

namespace MarkSchanuel

theorem mem_pair_left {a b : ℂ} : IsAlgebraic (Algebra.adjoin ℚ {a, b}) a := alg_mem (by simp)

theorem irrational_of_transcendental {x : ℝ} (h : Transcendental ℚ x) : Irrational x := by
  rintro ⟨q, rfl⟩
  exact h (isAlgebraic_algebraMap q)

theorem alg_ratc {T : Set ℂ} (q : ℚ) : IsAlgebraic (Algebra.adjoin ℚ T) (q : ℂ) :=
  alg_rat (by simpa using (isAlgebraic_algebraMap q : IsAlgebraic ℚ ((q : ℚ) : ℂ)))

theorem alg_minusone {T : Set ℂ} : IsAlgebraic (Algebra.adjoin ℚ T) (Complex.exp (π * I)) := by
  rw [Complex.exp_pi_mul_I]; exact alg_neg (alg_rat isAlgebraic_one)

/-- Schanuel ⇒ `e` is not algebraic over `ℚ(π, log π)`. -/
theorem e_strong (hS : SchanuelStatement)
    (h : IsAlgebraic (Algebra.adjoin ℚ {(π : ℂ), ((Real.log π : ℝ) : ℂ)}) ((Real.exp 1 : ℝ) : ℂ)) :
    False := by
  have hirr := irrational_of_transcendental (transcendental_log_pi hS)
  have hz : LinearIndependent ℚ ![(1 : ℂ), (π : ℂ) * I, ((Real.log π : ℝ) : ℂ)] := by
    apply linInd_of
    intro g hg
    rw [Fin.sum_univ_three] at hg
    have him := congrArg Complex.im hg
    have hre := congrArg Complex.re hg
    simp at him hre
    obtain ⟨h0, h2⟩ := irr_aux hirr hre
    intro i; fin_cases i <;> simp [him, h0, h2]
  have := le_encard hS 3 _ hz {(π : ℂ), ((Real.log π : ℝ) : ℂ)} ?_
  · have := this.trans (enc2 _ _); norm_num at this
  intro g hg
  simp only [Set.mem_union, Set.mem_range, Fin.exists_fin_succ, IsEmpty.exists_iff, or_false,
    Function.comp_apply, Matrix.cons_val_zero, Matrix.cons_val_succ] at hg
  rcases hg with (rfl | rfl | rfl) | (rfl | rfl | rfl)
  · exact alg_rat isAlgebraic_one
  · exact alg_mul (alg_mem (by simp)) (alg_rat alg_I)
  · exact alg_mem (by simp)
  · rw [← Complex.ofReal_one, ← Complex.ofReal_exp]; exact h
  · exact alg_minusone
  · rw [exp_log_pi]; exact alg_mem (by simp)

/-- Schanuel ⇒ `π^e` is transcendental. -/
theorem transcendental_pi_pow_e (hS : SchanuelStatement) :
    Transcendental ℚ (π ^ Real.exp 1) := by
  intro halg
  have hirr := irrational_of_transcendental (transcendental_log_pi hS)
  have hz : LinearIndependent ℚ ![(1 : ℂ), (π : ℂ) * I, ((Real.log π : ℝ) : ℂ),
      ((Real.exp 1 * Real.log π : ℝ) : ℂ)] := by
    apply linInd_of
    intro g hg
    rw [Fin.sum_univ_four] at hg
    have him := congrArg Complex.im hg
    have hre := congrArg Complex.re hg
    simp [-Complex.ofReal_mul, -Complex.ofReal_exp] at him hre
    by_cases h3 : g 3 = 0
    · rw [h3] at hre; simp at hre
      obtain ⟨h0, h2⟩ := irr_aux hirr hre
      intro i; fin_cases i <;> simp [him, h0, h2, h3]
    · exfalso
      apply e_strong hS
      have hg3 : (g 3 : ℂ) ≠ 0 := by exact_mod_cast h3
      have hl : ((Real.log π : ℝ) : ℂ) ≠ 0 := by exact_mod_cast log_pi_pos.ne'
      have heq : ((Real.exp 1 : ℝ) : ℂ) = -((g 0 : ℂ) + (g 2 : ℂ) * ((Real.log π : ℝ) : ℂ)) *
          ((g 3 : ℂ) * ((Real.log π : ℝ) : ℂ))⁻¹ := by
        have hre' : ((g 0 : ℝ) + g 2 * Real.log π + g 3 * (Real.exp 1 * Real.log π) : ℝ) = 0 := hre
        have := congrArg (fun r : ℝ => (r : ℂ)) hre'
        push_cast at this
        field_simp
        rw [Complex.ofReal_exp] at *
        linear_combination this
      rw [heq]
      exact alg_mul (alg_neg (alg_add (alg_ratc _) (alg_mul (alg_ratc _) (alg_mem (by simp)))))
        (alg_inv (alg_mul (alg_ratc _) (alg_mem (by simp))))
  have := le_encard hS 4 _ hz {((Real.exp 1 : ℝ) : ℂ), (π : ℂ), ((Real.log π : ℝ) : ℂ)} ?_
  · have := this.trans (enc3 _ _ _); norm_num at this
  intro g hg
  simp only [Set.mem_union, Set.mem_range, Fin.exists_fin_succ, IsEmpty.exists_iff, or_false,
    Function.comp_apply, Matrix.cons_val_zero, Matrix.cons_val_succ] at hg
  rcases hg with (rfl | rfl | rfl | rfl) | (rfl | rfl | rfl | rfl)
  · exact alg_rat isAlgebraic_one
  · exact alg_mul (alg_mem (by simp)) (alg_rat alg_I)
  · exact alg_mem (by simp)
  · push_cast; exact alg_mul (alg_mem (by simp)) (alg_mem (by simp))
  · rw [← Complex.ofReal_one, ← Complex.ofReal_exp]; exact alg_mem (by simp)
  · exact alg_minusone
  · rw [exp_log_pi]; exact alg_mem (by simp)
  · rw [← cpow_pi]; exact alg_rat (alg_ofReal halg)

end MarkSchanuel
