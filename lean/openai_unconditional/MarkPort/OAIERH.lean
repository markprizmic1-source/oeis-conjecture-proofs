import OAI.NumberTheory.ExtendedRiemannHypothesis.FormalConjectures
import MarkPort.ERHOpenAI

/-! OpenAI's proved ERH discharges `OAIERHStatement`; Artin (given Hooley) and Green 93 (given
Breuillard–Varjú) then rest only on those two published theorems. -/

theorem oaiERHStatement : OAIERHStatement := fun K _ _ =>
  OAI.NumberTheory.ERH.extended_riemann_hypothesis K

theorem ArtinPrimitiveRootsConjecture.hooleyHypothesis (a : ℤ) : HooleyHypothesis a :=
  hooleyHypothesis_of_oai oaiERHStatement a

#print axioms oaiERHStatement
#print axioms ArtinPrimitiveRootsConjecture.hooleyHypothesis
