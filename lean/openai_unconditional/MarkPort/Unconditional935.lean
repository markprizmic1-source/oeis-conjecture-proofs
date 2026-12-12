import MarkPort.OAIAbc
import MarkPort.Erdos935Complete
import MarkPort.Erdos367All
import MarkPort.Erdos137

/-!
# Erdős #935 (i), (iii), #367 (i) and #137, unconditionally

The conclusions are the formal-conjectures statements, as in the conditional files. The abc input
is OpenAI's Lean theorem `OAI.NumberTheory.ABC.abc.variants.lt_constant_mul` (openai/math, commit 0a7d702).
-/

namespace Unconditional

theorem abcInequality : AbcStatement.AbcInequality := fun n =>
  let ⟨T, hT, hT'⟩ := OpenAIAbcBridge.abcWeak n
  ⟨T, hT, hT'⟩

theorem erdos_935_parts_i_and_iii :
    type_of% (erdos_935_parts_i_and_iii_of_abc abcInequality) :=
  erdos_935_parts_i_and_iii_of_abc abcInequality

theorem erdos_367_parts_i : type_of% (Erdos367All.erdos_367_parts_i_of_abc abcInequality) :=
  Erdos367All.erdos_367_parts_i_of_abc abcInequality

theorem erdos_137_finite (k : ℕ) (hk : 3 ≤ k) :
    type_of% (Erdos137Abc.erdos_137_finite_of_abc abcInequality k hk) :=
  Erdos137Abc.erdos_137_finite_of_abc abcInequality k hk

end Unconditional

#check @Unconditional.erdos_935_parts_i_and_iii
#check @Unconditional.erdos_367_parts_i
#check @Unconditional.erdos_137_finite
#print axioms Unconditional.erdos_935_parts_i_and_iii
#print axioms Unconditional.erdos_367_parts_i
#print axioms Unconditional.erdos_137_finite
