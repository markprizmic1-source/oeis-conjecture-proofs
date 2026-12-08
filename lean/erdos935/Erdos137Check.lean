import Erdos137

set_option autoImplicit false
set_option relaxedAutoImplicit false
set_option maxSynthPendingDepth 3

namespace AbcInequalityRationals

section

namespace AbcStatement

open NumberField Height IsDedekindDomain Real Module

def naturalRadical (m : ℕ) : ℕ := ∏ p ∈ m.primeFactors, p

def NaturalInequalityAt (ε K : ℝ) : Prop :=
  ∀ a b c : ℕ, 0 < a → 0 < b → a.Coprime b → a + b = c → (c : ℝ) ≤ K * (naturalRadical (a * b * c) : ℝ) ^ (1 + ε)

end AbcStatement

end

section

namespace AbcStatement

def tower : ℕ → ℕ → ℕ
  | 0, x => x
  | h + 1, x => 2 ^ tower h x

end AbcStatement

end

section

namespace AbcStatement

def AbcInequality : Prop := ∀ n : ℕ, NaturalInequalityAt (1 / (n + 1)) (tower 3 (12 * n + 90) : ℕ)

end AbcStatement

end

def Statement : Prop :=
  AbcStatement.AbcInequality


end AbcInequalityRationals

/-! Check that the hypothesis used in `Erdos935All` / `Erdos137` is Alpöge's statement. -/
example : AbcInequalityRationals.Statement ↔ AbcStatement.AbcInequality := Iff.rfl

/-- Erdős 137 under abc, with Alpöge's `AbcInequalityRationals.Statement` as the hypothesis. -/
theorem erdos_137_finite_of_alpoge (h : AbcInequalityRationals.Statement) (k : ℕ) (hk : 3 ≤ k) :
    {n : ℕ | (∏ x ∈ Finset.Ioc n (n + k), x).Powerful}.Finite :=
  Erdos137Abc.erdos_137_finite_of_abc h k hk
