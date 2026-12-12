import MarkPort.OAIAbc
import MarkPort.WeakHall

/-! The weak form of Hall's conjecture, unconditionally: the abc input is OpenAI's Lean theorem
`OAI.NumberTheory.ABC.abc.variants.lt_constant_mul` (openai/math, commit 0a7d702). -/

namespace WeakHallUnconditional

theorem weakStatement : AbcInequalityRationals.WeakStatement := fun n =>
  let ⟨T, hT, hT'⟩ := OpenAIAbcBridge.abcWeak n
  ⟨T, hT, hT'⟩

theorem weak_hall : type_of% (@WeakHallFromAlpoge.weak_hall_of_weak weakStatement) :=
  @WeakHallFromAlpoge.weak_hall_of_weak weakStatement

end WeakHallUnconditional
#print axioms WeakHallUnconditional.weak_hall
