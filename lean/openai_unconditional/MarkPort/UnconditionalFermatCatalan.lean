import MarkPort.OAIAbc
import MarkPort.FermatCatalan

/-! The Fermat–Catalan conjecture (formal-conjectures form), unconditionally: the abc input is OpenAI's Lean theorem
`OAI.NumberTheory.ABC.abc.variants.lt_constant_mul` (openai/math, commit 0a7d702). -/

namespace FermatCatalanUnconditional

theorem weakStatement : AbcInequalityRationals.WeakStatement := fun n =>
  let ⟨T, hT, hT'⟩ := OpenAIAbcBridge.abcWeak n
  ⟨T, hT, hT'⟩

theorem fermat_catalan : type_of% (@FermatCatalanFromAlpoge.fermat_catalan_of_weak weakStatement) :=
  @FermatCatalanFromAlpoge.fermat_catalan_of_weak weakStatement

theorem fermat_catalan_tuples : type_of% (@FermatCatalanFromAlpoge.fermat_catalan_tuples_of_weak weakStatement) :=
  @FermatCatalanFromAlpoge.fermat_catalan_tuples_of_weak weakStatement

end FermatCatalanUnconditional
#print axioms FermatCatalanUnconditional.fermat_catalan
#print axioms FermatCatalanUnconditional.fermat_catalan_tuples
