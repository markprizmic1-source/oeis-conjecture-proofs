module

public import Mathlib

/-!
# Congruent numbers from the converses of Tunnell's theorem; OEIS A290349

The definitions `CongruentNumber.congruentNumber`, `A`, `B`, `C`, `D` are copied verbatim from
formal-conjectures (`FormalConjectures/Wikipedia/CongruentNumber.lean`). The hypothesis
`TunnellConverses` is the conjunction of the statements of formal-conjectures'
`CongruentNumber.Tunnell_odd_converse` and `CongruentNumber.Tunnell_even_converse`.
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



/-- The two converses of Tunnell's theorem, exactly as stated in `formal-conjectures`. -/
def TunnellConverses : Prop :=
  (∀ n : ℕ, Squarefree n → Odd n → 2 * (A n).ncard = (B n).ncard → congruentNumber n) ∧
  (∀ n : ℕ, Squarefree n → Even n → 2 * (C n).ncard = (D n).ncard → congruentNumber n)

-- The forms do not represent `n ≡ 5, 6, 7 (mod 8)`

lemma aux8 : ∀ x y : ZMod 8, 2 * x ^ 2 + y ^ 2 ≠ 5 ∧ 2 * x ^ 2 + y ^ 2 ≠ 7 := by decide

lemma aux16 : ∀ x y : ZMod 16, 8 * x ^ 2 + 2 * y ^ 2 ≠ 6 ∧ 8 * x ^ 2 + 2 * y ^ 2 ≠ 14 := by
  decide

lemma cast_mod8 {n : ℕ} (h : n % 8 = 5 ∨ n % 8 = 7) : (n : ZMod 8) = 5 ∨ (n : ZMod 8) = 7 := by
  rw [← ZMod.natCast_mod n 8]
  rcases h with h | h <;> rw [h] <;> simp

lemma cast_mod16 {n : ℕ} (h : n % 8 = 6) : (n : ZMod 16) = 6 ∨ (n : ZMod 16) = 14 := by
  rw [← ZMod.natCast_mod n 16]
  have : n % 16 = 6 ∨ n % 16 = 14 := by omega
  rcases this with h | h <;> rw [h] <;> simp

lemma odd_form_ne {n : ℕ} (h : n % 8 = 5 ∨ n % 8 = 7) (k : ℤ) (hk : (k : ZMod 8) = 0)
    (x y z : ℤ) : (n : ℤ) ≠ 2 * x ^ 2 + y ^ 2 + k * z ^ 2 := by
  intro hn
  have hc := congrArg (fun t : ℤ => (t : ZMod 8)) hn
  simp only [Int.cast_natCast, Int.cast_add, Int.cast_mul, Int.cast_pow, Int.cast_ofNat, hk,
    zero_mul, add_zero] at hc
  rcases cast_mod8 h with h' | h' <;> rw [h'] at hc
  · exact (aux8 x y).1 hc.symm
  · exact (aux8 x y).2 hc.symm

lemma even_form_ne {n : ℕ} (h : n % 8 = 6) (k : ℤ) (hk : (k : ZMod 16) = 0)
    (x y z : ℤ) : (n : ℤ) ≠ 8 * x ^ 2 + 2 * y ^ 2 + k * z ^ 2 := by
  intro hn
  have hc := congrArg (fun t : ℤ => (t : ZMod 16)) hn
  simp only [Int.cast_natCast, Int.cast_add, Int.cast_mul, Int.cast_pow, Int.cast_ofNat, hk,
    zero_mul, add_zero] at hc
  rcases cast_mod16 h with h' | h' <;> rw [h'] at hc
  · exact (aux16 x y).1 hc.symm
  · exact (aux16 x y).2 hc.symm

lemma A_empty {n : ℕ} (h : n % 8 = 5 ∨ n % 8 = 7) : A n = ∅ := by
  ext ⟨x, y, z⟩
  simp only [A, Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
  exact odd_form_ne h 32 (by decide) x y z

lemma B_empty {n : ℕ} (h : n % 8 = 5 ∨ n % 8 = 7) : B n = ∅ := by
  ext ⟨x, y, z⟩
  simp only [B, Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
  exact odd_form_ne h 8 (by decide) x y z

lemma C_empty {n : ℕ} (h : n % 8 = 6) : C n = ∅ := by
  ext ⟨x, y, z⟩
  simp only [C, Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
  exact even_form_ne h 64 (by decide) x y z

lemma D_empty {n : ℕ} (h : n % 8 = 6) : D n = ∅ := by
  ext ⟨x, y, z⟩
  simp only [D, Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
  exact even_form_ne h 16 (by decide) x y z

/-- Every squarefree `n ≡ 5, 6, 7 (mod 8)` is congruent, given the converses of Tunnell. -/
theorem congruentNumber_of_mod_eight (hT : TunnellConverses) {n : ℕ} (hsf : Squarefree n)
    (h : n % 8 = 5 ∨ n % 8 = 6 ∨ n % 8 = 7) : congruentNumber n := by
  rcases h with h | h | h
  · refine hT.1 n hsf (Nat.odd_iff.2 (by omega)) ?_
    rw [A_empty (Or.inl h), B_empty (Or.inl h)]; simp
  · refine hT.2 n hsf (Nat.even_iff.2 (by omega)) ?_
    rw [C_empty h, D_empty h]; simp
  · refine hT.1 n hsf (Nat.odd_iff.2 (by omega)) ?_
    rw [A_empty (Or.inr h), B_empty (Or.inr h)]; simp

-- Scaling by squares

lemma congruentNumber_sq_mul {s : ℕ} (k : ℕ) (h : congruentNumber s) :
    congruentNumber (k ^ 2 * s) := by
  obtain ⟨a, b, c, h1, h2⟩ := h
  refine ⟨k * a, k * b, k * c, ?_, ?_⟩
  · rw [show ((k : ℚ) * a) ^ 2 + (k * b) ^ 2 = (k : ℚ) ^ 2 * (a ^ 2 + b ^ 2) by ring, h1]; ring
  · push_cast; rw [h2]; ring

lemma congruentNumber_of_sq_mul {s k : ℕ} (hk : 0 < k) (h : congruentNumber (k ^ 2 * s)) :
    congruentNumber s := by
  obtain ⟨a, b, c, h1, h2⟩ := h
  have hk' : (k : ℚ) ≠ 0 := by exact_mod_cast hk.ne'
  refine ⟨a / k, b / k, c / k, ?_, ?_⟩
  · rw [div_pow, div_pow, div_pow, ← add_div, h1]
  · push_cast at h2
    field_simp
    linear_combination 2 * h2

-- The residue covering

/-- A decidable form of: some `m ∈ {1,2,3,5}` sends the squarefree kernel of `m * r` into
`{5, 6, 7} (mod 8)`. Checked for every residue `r mod 240` with `4 ∤ r`. -/
def Good (r : ℕ) : Prop :=
  (r % 8 = 5 ∨ r % 8 = 6 ∨ r % 8 = 7) ∨
  (r % 2 = 0 ∧ ((r % 16) / 2 % 8 = 5 ∨ (r % 16) / 2 % 8 = 6 ∨ (r % 16) / 2 % 8 = 7)) ∨
  (r % 2 ≠ 0 ∧ (2 * r % 8 = 5 ∨ 2 * r % 8 = 6 ∨ 2 * r % 8 = 7)) ∨
  (r % 3 = 0 ∧ ((r % 24) / 3 % 8 = 5 ∨ (r % 24) / 3 % 8 = 6 ∨ (r % 24) / 3 % 8 = 7)) ∨
  (r % 3 ≠ 0 ∧ (3 * r % 8 = 5 ∨ 3 * r % 8 = 6 ∨ 3 * r % 8 = 7)) ∨
  (r % 5 = 0 ∧ ((r % 40) / 5 % 8 = 5 ∨ (r % 40) / 5 % 8 = 6 ∨ (r % 40) / 5 % 8 = 7)) ∨
  (r % 5 ≠ 0 ∧ (5 * r % 8 = 5 ∨ 5 * r % 8 = 6 ∨ 5 * r % 8 = 7))

instance (r : ℕ) : Decidable (Good r) := by unfold Good; infer_instance

lemma covering : ∀ r < 240, r % 4 ≠ 0 → Good r := by decide +kernel

/-- For a prime `p` and squarefree `s`, the squarefree kernel of `p * s`. -/
lemma prime_mul_cases {p s : ℕ} (hp : p.Prime) (hs : Squarefree s) :
    (p ∣ s → Squarefree (s / p) ∧ p * s = p ^ 2 * (s / p)) ∧
    (¬ p ∣ s → Squarefree (p * s) ∧ p * s = 1 ^ 2 * (p * s)) := by
  refine ⟨fun hd => ⟨hs.squarefree_of_dvd (Nat.div_dvd_of_dvd hd), ?_⟩, fun hd => ⟨?_, by ring⟩⟩
  · obtain ⟨t, rfl⟩ := hd
    rw [Nat.mul_div_cancel_left t hp.pos]; ring
  · exact (Nat.squarefree_mul ((Nat.Prime.coprime_iff_not_dvd hp).2 hd)).2
      ⟨hp.prime.squarefree, hs⟩

lemma exists_good_multiplier {s : ℕ} (hs : Squarefree s) :
    ∃ m ∈ ({1, 2, 3, 5} : Finset ℕ), ∃ c u : ℕ, 0 < u ∧ m * s = u ^ 2 * c ∧ Squarefree c ∧
      (c % 8 = 5 ∨ c % 8 = 6 ∨ c % 8 = 7) := by
  have h4 : s % 4 ≠ 0 := by
    intro h
    have : (2 : ℕ) * 2 ∣ s := Nat.dvd_of_mod_eq_zero h
    exact absurd (hs 2 this) (by decide)
  have hg := covering (s % 240) (Nat.mod_lt _ (by norm_num)) (by omega)
  have p2 := prime_mul_cases Nat.prime_two hs
  have p3 := prime_mul_cases Nat.prime_three hs
  have p5 := prime_mul_cases (by norm_num : (5 : ℕ).Prime) hs
  unfold Good at hg
  rcases hg with h | ⟨h0, h⟩ | ⟨h0, h⟩ | ⟨h0, h⟩ | ⟨h0, h⟩ | ⟨h0, h⟩ | ⟨h0, h⟩
  · exact ⟨1, by simp, s, 1, one_pos, by ring, hs, by omega⟩
  · have hd : 2 ∣ s := by omega
    exact ⟨2, by simp, s / 2, 2, two_pos, (p2.1 hd).2, (p2.1 hd).1, by omega⟩
  · have hd : ¬ 2 ∣ s := by omega
    exact ⟨2, by simp, 2 * s, 1, one_pos, (p2.2 hd).2, (p2.2 hd).1, by omega⟩
  · have hd : 3 ∣ s := by omega
    exact ⟨3, by simp, s / 3, 3, by norm_num, (p3.1 hd).2, (p3.1 hd).1, by omega⟩
  · have hd : ¬ 3 ∣ s := by omega
    exact ⟨3, by simp, 3 * s, 1, one_pos, (p3.2 hd).2, (p3.2 hd).1, by omega⟩
  · have hd : 5 ∣ s := by omega
    exact ⟨5, by simp, s / 5, 5, by norm_num, (p5.1 hd).2, (p5.1 hd).1, by omega⟩
  · have hd : ¬ 5 ∣ s := by omega
    exact ⟨5, by simp, 5 * s, 1, one_pos, (p5.2 hd).2, (p5.2 hd).1, by omega⟩

-- OEIS A290349

/-- For every `n ≥ 1`, some `m ∈ {1, 2, 3, 5}` makes `m * n` a congruent number. -/
theorem exists_mul_congruentNumber (hT : TunnellConverses) {n : ℕ} (hn : 0 < n) :
    ∃ m ∈ ({1, 2, 3, 5} : Finset ℕ), congruentNumber (m * n) := by
  obtain ⟨t, s, rfl, hs⟩ := exists_sq_mul_squarefree n
  obtain ⟨m, hm, c, u, -, hmu, hc, hc8⟩ := exists_good_multiplier hs
  refine ⟨m, hm, ?_⟩
  have := congruentNumber_sq_mul (t * u) (congruentNumber_of_mod_eight hT hc hc8)
  rwa [show (t * u) ^ 2 * c = m * (t ^ 2 * s) by rw [mul_pow, mul_assoc, ← hmu]; ring] at this

/-- **OEIS A290349**: the least `m ≥ 1` such that `m * n` is congruent lies in `{1, 2, 3, 5}`. -/
theorem a290349 (hT : TunnellConverses) {n m : ℕ} (hn : 0 < n) (hm : 0 < m)
    (hmc : congruentNumber (m * n)) (hmin : ∀ k, 0 < k → k < m → ¬ congruentNumber (k * n)) :
    m ∈ ({1, 2, 3, 5} : Finset ℕ) := by
  obtain ⟨m', hm', hmc'⟩ := exists_mul_congruentNumber hT hn
  have hm'5 : m' ≤ 5 := by simp at hm'; omega
  have hle : m ≤ m' := by
    by_contra h
    exact hmin m' (by simp at hm'; omega) (by omega) hmc'
  have h4 : m ≠ 4 := by
    rintro rfl
    rw [show (4 : ℕ) * n = 2 ^ 2 * n by norm_num] at hmc
    exact hmin 1 one_pos (by norm_num) (by rw [one_mul]; exact congruentNumber_of_sq_mul two_pos hmc)
  have hm5 : m ≤ 5 := hle.trans hm'5
  interval_cases m <;> simp_all

end CongruentNumber
