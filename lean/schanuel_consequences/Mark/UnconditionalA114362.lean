import Mark.A114362
import OAI.NumberTheory.Transcendence.MixedTate.HoffmanBasis

/-!
# OEIS A114362, conjecture 1 (formal-conjectures `OeisA114362.conjecture1`), unconditionally

The statement is copied from google-deepmind/formal-conjectures `FormalConjectures/OEIS/114362.lean`.
Input: OpenAI's `OAI.NumberTheory.Transcendence.MixedTate.Hoffman.algebraicIndependent_pi_oddZeta`
(openai/math commit 0a7d702, 12 Dec 2026).
-/

open scoped Nat Real
open Complex

namespace OeisA114362

theorem conjecture1 (n : ℕ) (hn_gt_one : 1 < n) (hn_odd : Odd n) :
    Irrational ((riemannZeta (2 * n : ℂ) / (riemannZeta (n : ℂ)) ^ 2).re) := by
  obtain ⟨m, hm⟩ : ∃ m, n = 2 * m + 3 := by
    obtain ⟨k, hk⟩ := hn_odd; exact ⟨k - 1, by omega⟩
  apply MarkA114362.key n hn_gt_one
  have h := (OAI.NumberTheory.Transcendence.MixedTate.Hoffman.algebraicIndependent_pi_oddZeta
    |>.restrictScalars (algebraMap ℚ (algebraicClosure ℚ ℂ)).injective)
  let f : Fin 2 → Option ℕ := ![none, some m]
  have hf : Function.Injective f := by
    intro i j hij; fin_cases i <;> fin_cases j <;> simp_all [f]
  convert h.comp f hf using 1
  funext i
  fin_cases i
  · rfl
  · simp [f, hm]

end OeisA114362
