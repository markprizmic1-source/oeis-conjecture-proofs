import MarkPort.OAIAbc
import MarkPort.Pillai

/-! Pillai's conjecture (formal-conjectures form), unconditionally: the abc input is OpenAI's Lean theorem
`OAI.NumberTheory.ABC.abc.variants.lt_constant_mul` (openai/math, commit 0a7d702). -/

namespace PillaiUnconditional

theorem weakStatement : AbcInequalityRationals.WeakStatement := fun n =>
  let ⟨T, hT, hT'⟩ := OpenAIAbcBridge.abcWeak n
  ⟨T, hT, hT'⟩

theorem pillais_conjecture : type_of% (@PillaiFromAlpoge.pillais_conjecture_of_weak weakStatement) :=
  @PillaiFromAlpoge.pillais_conjecture_of_weak weakStatement

end PillaiUnconditional
#print axioms PillaiUnconditional.pillais_conjecture
