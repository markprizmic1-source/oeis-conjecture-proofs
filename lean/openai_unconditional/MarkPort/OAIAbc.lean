import OAI.NumberTheory.ABC.Main
import MarkPort.OpenAIAbcBridge

/-! OpenAI's proved abc theorem, in the form used by the bridge. -/

namespace OpenAIAbcBridge

/-- `OAIStatement` holds: it is OpenAI's theorem `OAI.NumberTheory.ABC.abc.variants.lt_constant_mul`. -/
theorem oaiStatement : OAIStatement := fun ε hε =>
  OAI.NumberTheory.ABC.abc.variants.lt_constant_mul ε hε

theorem abcWeak : AbcWeak := abcWeak_of_oai oaiStatement

end OpenAIAbcBridge
