module

public import ErdosAbc

/-!
# Proofs of the statements in `Challenge.lean`

The proofs are in `ErdosAbc/`: `Bridge.lean` turns the abc conjecture into abc constants,
`Erdos935.lean` and `Erdos935All.lean` prove Erdős Problem 935, part (i), from them, `Erdos137.lean`
deduces Erdős Problem 137 for each fixed `k ≥ 3`, and `Brocard.lean` proves the Brocard and
Dąbrowski finiteness statements.
-/

@[expose] public section

namespace Erdos137

theorem erdos_137.variants.finite_of_abc
    (habc : ∀ (ε : ℝ), 0 < ε →
      {(a, b, c) : ℕ × ℕ × ℕ | 0 < a ∧ 0 < b ∧ 0 < c ∧ ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧
        a + b = c ∧ (ABC.radical (a * b * c) : ℝ) ^ (1 + ε) < c}.Finite)
    (k : ℕ) (hk : 3 ≤ k) :
    {n : ℕ | (∏ x ∈ Finset.Ioc n (n + k), x).Powerful}.Finite :=
  AbcConsequences.erdos_137_finite_of_abc habc k hk

end Erdos137

open Nat

namespace Erdos398

theorem erdos_398.variants.finite_of_abc
    (habc : ∀ (ε : ℝ), 0 < ε →
      {(a, b, c) : ℕ × ℕ × ℕ | 0 < a ∧ 0 < b ∧ 0 < c ∧ ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧
        a + b = c ∧ (ABC.radical (a * b * c) : ℝ) ^ (1 + ε) < c}.Finite) :
    {n | ∃ m, n ! + 1 = m ^ 2}.Finite :=
  AbcConsequences.erdos_398_finite_of_abc habc

theorem erdos_398.variants.dabrowski_of_abc
    (habc : ∀ (ε : ℝ), 0 < ε →
      {(a, b, c) : ℕ × ℕ × ℕ | 0 < a ∧ 0 < b ∧ 0 < c ∧ ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧
        a + b = c ∧ (ABC.radical (a * b * c) : ℝ) ^ (1 + ε) < c}.Finite)
    (A : ℕ) (hA : 0 < A) :
    {p : ℕ × ℕ | p.1 ! + A = p.2 ^ 2}.Finite :=
  AbcConsequences.dabrowski_of_abc habc A hA

end Erdos398

namespace Erdos364

theorem erdos_364.variants.finite_of_abc
    (habc : ∀ (ε : ℝ), 0 < ε →
      {(a, b, c) : ℕ × ℕ × ℕ | 0 < a ∧ 0 < b ∧ 0 < c ∧ ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧
        a + b = c ∧ (ABC.radical (a * b * c) : ℝ) ^ (1 + ε) < c}.Finite) :
    {n : ℕ | Powerful n ∧ Powerful (n + 1) ∧ Powerful (n + 2)}.Finite :=
  AbcConsequences.erdos_364_finite_of_abc habc

end Erdos364

namespace Erdos366

theorem erdos_366.variants.finite_of_abc
    (habc : ∀ (ε : ℝ), 0 < ε →
      {(a, b, c) : ℕ × ℕ × ℕ | 0 < a ∧ 0 < b ∧ 0 < c ∧ ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧
        a + b = c ∧ (ABC.radical (a * b * c) : ℝ) ^ (1 + ε) < c}.Finite) :
    {n : ℕ | 0 < n ∧ (2).Full n ∧ (3).Full (n + 1)}.Finite :=
  AbcConsequences.erdos_366_finite_of_abc habc

theorem erdos_366.variants.three_two_finite_of_abc
    (habc : ∀ (ε : ℝ), 0 < ε →
      {(a, b, c) : ℕ × ℕ × ℕ | 0 < a ∧ 0 < b ∧ 0 < c ∧ ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧
        a + b = c ∧ (ABC.radical (a * b * c) : ℝ) ^ (1 + ε) < c}.Finite) :
    {n : ℕ | 0 < n ∧ (3).Full n ∧ (2).Full (n + 1)}.Finite :=
  AbcConsequences.erdos_366_three_two_finite_of_abc habc

theorem erdos_366.variants.weaker_finite_of_abc
    (habc : ∀ (ε : ℝ), 0 < ε →
      {(a, b, c) : ℕ × ℕ × ℕ | 0 < a ∧ 0 < b ∧ 0 < c ∧ ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧
        a + b = c ∧ (ABC.radical (a * b * c) : ℝ) ^ (1 + ε) < c}.Finite) :
    {n : ℕ | 0 < n ∧ (3).Full n ∧ (3).Full (n + 1)}.Finite :=
  AbcConsequences.erdos_366_weaker_finite_of_abc habc

end Erdos366
