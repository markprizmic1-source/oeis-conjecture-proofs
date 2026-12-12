import MarkPort.OAIAbc
import MarkPort.Erdos977

/-! Erdős #977 for n!+1, unconditionally: the abc input is OpenAI's Lean theorem
`OAI.NumberTheory.ABC.abc.variants.lt_constant_mul` (openai/math, commit 0a7d702). -/

namespace Erdos977Unconditional

theorem weakStatement : AbcInequalityRationals.WeakStatement := fun n =>
  let ⟨T, hT, hT'⟩ := OpenAIAbcBridge.abcWeak n
  ⟨T, hT, hT'⟩

theorem erdos_977_factorial : type_of% (@Erdos977FromAlpoge.erdos_977_factorial_of_weak weakStatement) :=
  @Erdos977FromAlpoge.erdos_977_factorial_of_weak weakStatement

end Erdos977Unconditional
#print axioms Erdos977Unconditional.erdos_977_factorial
