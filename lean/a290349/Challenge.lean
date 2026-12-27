module

public import Mathlib

/-!
# Congruent numbers from the converses of Tunnell's theorem; OEIS A290349

`congruentNumber`, `A`, `B`, `C` and `D` are copied verbatim from formal-conjectures
(`FormalConjectures/Wikipedia/CongruentNumber.lean`, commit
d3dbc6f). The hypotheses `hodd` and `heven` are the statements of formal-conjectures'
`CongruentNumber.Tunnell_odd_converse` and `CongruentNumber.Tunnell_even_converse`, word for word.
Those converses follow from the rank part of the Birch and Swinnerton-Dyer conjecture.

OEIS A290349(n) is the least `m ≥ 1` such that `m * n` is a congruent number; Frank M. Jackson
noted that, conditional on BSD, its only values are 1, 2, 3, 5.
-/

@[expose] public section

namespace CongruentNumber

/-- A natural number `n` is congruent if it is the area of a right triangle with rational sides.
Copied verbatim from formal-conjectures. -/
def congruentNumber (n : ℕ) : Prop :=
  ∃ (a b c : ℚ), a ^ 2 + b ^ 2 = c ^ 2 ∧ n = (2⁻¹ : ℚ) * a * b

def A (n : ℕ) : Set (ℤ × ℤ × ℤ) := {(x, y, z) | n = 2 * x ^ 2 + y ^ 2 + 32 * z ^ 2}
def B (n : ℕ) : Set (ℤ × ℤ × ℤ) := {(x, y, z) | n = 2 * x ^ 2 + y ^ 2 + 8 * z ^ 2}
def C (n : ℕ) : Set (ℤ × ℤ × ℤ) := {(x, y, z) | n = 8 * x ^ 2 + 2 * y ^ 2 + 64 * z ^ 2}
def D (n : ℕ) : Set (ℤ × ℤ × ℤ) := {(x, y, z) | n = 8 * x ^ 2 + 2 * y ^ 2 + 16 * z ^ 2}



/-- Given the two converses of Tunnell's theorem, every squarefree `n ≡ 5, 6, 7 (mod 8)` is a
congruent number. -/
theorem congruentNumber_of_mod_eight_of_tunnell
    (hodd : ∀ n : ℕ, Squarefree n → Odd n → 2 * (A n).ncard = (B n).ncard → congruentNumber n)
    (heven : ∀ n : ℕ, Squarefree n → Even n → 2 * (C n).ncard = (D n).ncard → congruentNumber n)
    (n : ℕ) (hsf : Squarefree n) (h : n % 8 = 5 ∨ n % 8 = 6 ∨ n % 8 = 7) :
    congruentNumber n := by
  sorry

/-- Given the two converses of Tunnell's theorem, for every `n ≥ 1` some `m ∈ {1, 2, 3, 5}` makes
`m * n` a congruent number. -/
theorem a290349_exists_of_tunnell
    (hodd : ∀ n : ℕ, Squarefree n → Odd n → 2 * (A n).ncard = (B n).ncard → congruentNumber n)
    (heven : ∀ n : ℕ, Squarefree n → Even n → 2 * (C n).ncard = (D n).ncard → congruentNumber n)
    (n : ℕ) (hn : 0 < n) :
    ∃ m ∈ ({1, 2, 3, 5} : Finset ℕ), congruentNumber (m * n) := by
  sorry

/-- **OEIS A290349.** Given the two converses of Tunnell's theorem, the least `m ≥ 1` such that
`m * n` is congruent lies in `{1, 2, 3, 5}`. -/
theorem a290349_of_tunnell
    (hodd : ∀ n : ℕ, Squarefree n → Odd n → 2 * (A n).ncard = (B n).ncard → congruentNumber n)
    (heven : ∀ n : ℕ, Squarefree n → Even n → 2 * (C n).ncard = (D n).ncard → congruentNumber n)
    (n m : ℕ) (hn : 0 < n) (hm : 0 < m) (hmc : congruentNumber (m * n))
    (hmin : ∀ k, 0 < k → k < m → ¬ congruentNumber (k * n)) :
    m ∈ ({1, 2, 3, 5} : Finset ℕ) := by
  sorry

end CongruentNumber
