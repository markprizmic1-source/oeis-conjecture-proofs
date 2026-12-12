import MarkPort.OAIAbc
import MarkPort.Brocard

/-! Dąbrowski's theorem and finiteness for Brocard's problem, unconditionally: the abc input is OpenAI's Lean theorem
`OAI.NumberTheory.ABC.abc.variants.lt_constant_mul` (openai/math, commit 0a7d702). -/

namespace BrocardUnconditional

theorem weakStatement : AbcInequalityRationals.WeakStatement := fun n =>
  let ⟨T, hT, hT'⟩ := OpenAIAbcBridge.abcWeak n
  ⟨T, hT, hT'⟩

theorem brocard_dabrowski : type_of% (@BrocardFromAlpoge.brocard_dabrowski_of_weak weakStatement) :=
  @BrocardFromAlpoge.brocard_dabrowski_of_weak weakStatement

theorem brocard_finite : type_of% (@BrocardFromAlpoge.brocard_finite_of_weak weakStatement) :=
  @BrocardFromAlpoge.brocard_finite_of_weak weakStatement

end BrocardUnconditional
#print axioms BrocardUnconditional.brocard_dabrowski
#print axioms BrocardUnconditional.brocard_finite
