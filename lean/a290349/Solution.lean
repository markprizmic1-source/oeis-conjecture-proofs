module

public import A290349Congruent

/-!
# Proofs of the statements in `Challenge.lean`

The proofs are in `A290349Congruent/Main.lean`.
-/

@[expose] public section

namespace CongruentNumber

/-- Given the two converses of Tunnell's theorem, every squarefree `n ≡ 5, 6, 7 (mod 8)` is a
congruent number. -/
theorem congruentNumber_of_mod_eight_of_tunnell
    (hodd : ∀ n : ℕ, Squarefree n → Odd n → 2 * (A n).ncard = (B n).ncard → congruentNumber n)
    (heven : ∀ n : ℕ, Squarefree n → Even n → 2 * (C n).ncard = (D n).ncard → congruentNumber n)
    (n : ℕ) (hsf : Squarefree n) (h : n % 8 = 5 ∨ n % 8 = 6 ∨ n % 8 = 7) :
    congruentNumber n :=
  congruentNumber_of_mod_eight ⟨hodd, heven⟩ hsf h

/-- Given the two converses of Tunnell's theorem, for every `n ≥ 1` some `m ∈ {1, 2, 3, 5}` makes
`m * n` a congruent number. -/
theorem a290349_exists_of_tunnell
    (hodd : ∀ n : ℕ, Squarefree n → Odd n → 2 * (A n).ncard = (B n).ncard → congruentNumber n)
    (heven : ∀ n : ℕ, Squarefree n → Even n → 2 * (C n).ncard = (D n).ncard → congruentNumber n)
    (n : ℕ) (hn : 0 < n) :
    ∃ m ∈ ({1, 2, 3, 5} : Finset ℕ), congruentNumber (m * n) :=
  exists_mul_congruentNumber ⟨hodd, heven⟩ hn

/-- **OEIS A290349.** Given the two converses of Tunnell's theorem, the least `m ≥ 1` such that
`m * n` is congruent lies in `{1, 2, 3, 5}`. -/
theorem a290349_of_tunnell
    (hodd : ∀ n : ℕ, Squarefree n → Odd n → 2 * (A n).ncard = (B n).ncard → congruentNumber n)
    (heven : ∀ n : ℕ, Squarefree n → Even n → 2 * (C n).ncard = (D n).ncard → congruentNumber n)
    (n m : ℕ) (hn : 0 < n) (hm : 0 < m) (hmc : congruentNumber (m * n))
    (hmin : ∀ k, 0 < k → k < m → ¬ congruentNumber (k * n)) :
    m ∈ ({1, 2, 3, 5} : Finset ℕ) :=
  a290349 ⟨hodd, heven⟩ hn hm hmc hmin

end CongruentNumber
