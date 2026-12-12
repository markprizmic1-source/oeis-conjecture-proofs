import MarkPort.OAIAbc
import MarkPort.NonWieferich

/-! Infinitely many non-Wieferich primes, unconditionally: the abc input is OpenAI's Lean theorem
`OAI.NumberTheory.ABC.abc.variants.lt_constant_mul` (openai/math, commit 0a7d702). -/

namespace NonWieferichUnconditional

theorem weakStatement : AbcInequalityRationals.WeakStatement := fun n =>
  let ⟨T, hT, hT'⟩ := OpenAIAbcBridge.abcWeak n
  ⟨T, hT, hT'⟩

theorem infinite_not_wieferich : type_of% (@NonWieferichFromAlpoge.infinite_not_wieferich_of_weak weakStatement) :=
  @NonWieferichFromAlpoge.infinite_not_wieferich_of_weak weakStatement

end NonWieferichUnconditional
#print axioms NonWieferichUnconditional.infinite_not_wieferich
