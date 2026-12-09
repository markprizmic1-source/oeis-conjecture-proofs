module

public import ErdosAbc.Erdos137

/-!
# Erdős Problems 364 and 366 from abc constants

* Erdős Problem 364: there are no three consecutive powerful numbers. Under abc there are only
  finitely many: apply abc to `1 + n(n+2) = (n+1)²`. The radical is at most
  `rad(n) rad(n+1) rad(n+2) ≤ (n(n+1)(n+2))^(1/2)`, so `(n+1)² ≪ (n+2)^(7/4)` with `ε = 1/6`.
* Erdős Problem 366: is there a `2`-full `n` with `n + 1` `3`-full? Under abc there are only finitely
  many: apply abc to `n + 1 = n + 1`. The radical is at most `n^(1/2) (n+1)^(1/3)`, so
  `n + 1 ≪ (n+1)^(65/72)` with `ε = 1/12`. The same bound holds with the roles of `2` and `3`
  exchanged, and for two consecutive `3`-full numbers.
-/

@[expose] public section

namespace ErdosPowerfulAbc

open AbcConsequences

/-- If every prime factor of `m` divides `M > 0`, then `rad m ≤ M`. -/
lemma rad_le_of_primes_dvd {m M : ℕ} (hM : 0 < M)
    (h : ∀ p, p.Prime → p ∣ m → p ∣ M) : naturalRadical m ≤ M := by
  have hsub : m.primeFactors ⊆ M.primeFactors := by
    intro p hp
    rw [Nat.mem_primeFactors] at hp ⊢
    exact ⟨hp.1, h p hp.1 hp.2.1, hM.ne'⟩
  unfold naturalRadical
  exact Nat.le_of_dvd hM
    (dvd_trans (Finset.prod_dvd_prod_of_subset _ _ _ hsub) (Nat.prod_primeFactors_dvd _))

/-- A prime dividing `m ≠ 0` divides `rad m`. -/
lemma dvd_rad {p m : ℕ} (hp : p.Prime) (hm : m ≠ 0) (h : p ∣ m) : p ∣ naturalRadical m :=
  Finset.dvd_prod_of_mem _ (Nat.mem_primeFactors.mpr ⟨hp, h, hm⟩)

/-- If `n ≠ 0` is `k`-full, then `rad(n)^k ≤ n`. -/
lemma rad_pow_le_of_full {k n : ℕ} (hn : n ≠ 0) (h : k.Full n) : naturalRadical n ^ k ≤ n := by
  have hdvd : naturalRadical n ^ k ∣ n := by
    unfold naturalRadical
    rw [← Finset.prod_pow]
    conv_rhs => rw [← Nat.prod_factorization_pow_eq_self hn]
    rw [Finsupp.prod, Nat.support_factorization]
    apply Finset.prod_dvd_prod_of_dvd
    intro p hp
    have hpp := Nat.prime_of_mem_primeFactors hp
    exact Nat.pow_dvd_pow p ((hpp.pow_dvd_iff_le_factorization hn).mp (h p hp))
  exact Nat.le_of_dvd (Nat.pos_of_ne_zero hn) hdvd

/-- A `3`-full number is `2`-full. -/
lemma full_two_of_full_three {n : ℕ} (h : (3).Full n) : (2).Full n := fun p hp =>
  dvd_trans (pow_dvd_pow p (by norm_num)) (h p hp)

/-- The real step for a pair: from `x ≤ K R^(13/12)` and `R^6 ≤ x^5`, with `x ≥ 1`, get
`x ≤ K^72`. -/
lemma pair_real {x K R : ℝ} (hx : 1 ≤ x) (_hK : 0 ≤ K) (hR : 0 ≤ R)
    (habc : x ≤ K * R ^ ((13 : ℝ) / 12)) (h6 : R ^ 6 ≤ x ^ 5) : x ≤ K ^ 72 := by
  have hx0 : 0 < x := by linarith
  have h1 : x ^ 72 ≤ (K * R ^ ((13 : ℝ) / 12)) ^ 72 := pow_le_pow_left₀ hx0.le habc 72
  have hR78 : (R ^ ((13 : ℝ) / 12)) ^ 72 = R ^ 78 := by
    rw [← Real.rpow_natCast (R ^ ((13 : ℝ) / 12)), ← Real.rpow_mul hR]
    norm_num
  rw [mul_pow, hR78] at h1
  have h2 : R ^ 78 ≤ x ^ 65 := by
    calc R ^ 78 = (R ^ 6) ^ 13 := by ring
      _ ≤ (x ^ 5) ^ 13 := pow_le_pow_left₀ (by positivity) h6 13
      _ = x ^ 65 := by ring
  have h3 : x ^ 65 * x ^ 7 ≤ x ^ 65 * K ^ 72 := by
    calc x ^ 65 * x ^ 7 = x ^ 72 := by ring
      _ ≤ K ^ 72 * R ^ 78 := h1
      _ ≤ K ^ 72 * x ^ 65 := mul_le_mul_of_nonneg_left h2 (by positivity)
      _ = x ^ 65 * K ^ 72 := by ring
  have h4 : x ^ 7 ≤ K ^ 72 := le_of_mul_le_mul_left h3 (by positivity)
  exact (le_self_pow₀ hx (by norm_num)).trans h4

/-- **A pair bound under abc.** If `rad(n)^6 rad(n+1)^6 ≤ (n+1)^5`, then `n + 1 ≤ K^72`, where `K`
is the abc constant at `ε = 1/12`. -/
lemma pair_bound {K : ℝ} (hK : 0 ≤ K) (hab : NaturalInequalityAt (1 / 12) K) {n : ℕ} (hn : 0 < n)
    (h6 : naturalRadical n ^ 6 * naturalRadical (n + 1) ^ 6 ≤ (n + 1) ^ 5) :
    ((n + 1 : ℕ) : ℝ) ≤ K ^ 72 := by
  have habc := hab n 1 (n + 1) hn one_pos (Nat.coprime_one_right n) rfl
  rw [show (1 : ℝ) + 1 / 12 = 13 / 12 by norm_num] at habc
  set R := naturalRadical (n * 1 * (n + 1)) with hRdef
  have hRle : R ≤ naturalRadical n * naturalRadical (n + 1) := by
    apply rad_le_of_primes_dvd (Nat.mul_pos (naturalRadical_pos n) (naturalRadical_pos (n + 1)))
    intro p hp hdvd
    rw [mul_one] at hdvd
    rcases (Nat.Prime.dvd_mul hp).1 hdvd with h1 | h1
    · exact Dvd.dvd.mul_right (dvd_rad hp hn.ne' h1) _
    · exact Dvd.dvd.mul_left (dvd_rad hp (Nat.succ_ne_zero n) h1) _
  have hR6 : R ^ 6 ≤ (n + 1) ^ 5 := by
    calc R ^ 6 ≤ (naturalRadical n * naturalRadical (n + 1)) ^ 6 := Nat.pow_le_pow_left hRle 6
      _ = naturalRadical n ^ 6 * naturalRadical (n + 1) ^ 6 := mul_pow _ _ _
      _ ≤ (n + 1) ^ 5 := h6
  have hR6' : (R : ℝ) ^ 6 ≤ ((n + 1 : ℕ) : ℝ) ^ 5 := by exact_mod_cast hR6
  have hx : (1 : ℝ) ≤ ((n + 1 : ℕ) : ℝ) := by exact_mod_cast Nat.succ_pos n
  exact pair_real hx hK (Nat.cast_nonneg _) habc hR6'

/-- **Erdős 366 under abc constants**, in the general form used for all three variants: if
`rad(n)^6 rad(n+1)^6 ≤ (n+1)^5` holds for every `n` in a set `S` of positive integers, then `S` is
finite. -/
lemma finite_of_pair_bound {T : ℕ → ℕ} (hT : AbcConstants T) (S : Set ℕ)
    (hS : ∀ n ∈ S, 0 < n ∧ naturalRadical n ^ 6 * naturalRadical (n + 1) ^ 6 ≤ (n + 1) ^ 5) :
    S.Finite := by
  have hab0 := hT.2 11
  have hab : NaturalInequalityAt (1 / 12) (T 11 : ℕ) := by
    rw [show (1 : ℝ) / ((11 : ℕ) + 1) = 1 / 12 by norm_num] at hab0
    exact hab0
  refine (Set.finite_Iic ((T 11) ^ 72)).subset ?_
  intro n hn
  obtain ⟨hn0, h6⟩ := hS n hn
  have h := pair_bound (Nat.cast_nonneg _) hab hn0 h6
  have h' : n + 1 ≤ (T 11) ^ 72 := by exact_mod_cast h
  simp only [Set.mem_Iic]
  omega

/-- `2`-full `n` and `3`-full `n + 1`. -/
lemma six_bound_two_three {n : ℕ} (hn : 0 < n) (h2 : (2).Full n) (h3 : (3).Full (n + 1)) :
    naturalRadical n ^ 6 * naturalRadical (n + 1) ^ 6 ≤ (n + 1) ^ 5 := by
  have a := rad_pow_le_of_full hn.ne' h2
  have b := rad_pow_le_of_full (Nat.succ_ne_zero n) h3
  calc naturalRadical n ^ 6 * naturalRadical (n + 1) ^ 6
      = (naturalRadical n ^ 2) ^ 3 * (naturalRadical (n + 1) ^ 3) ^ 2 := by ring
    _ ≤ (n + 1) ^ 3 * (n + 1) ^ 2 :=
        Nat.mul_le_mul (Nat.pow_le_pow_left (a.trans (Nat.le_succ n)) 3) (Nat.pow_le_pow_left b 2)
    _ = (n + 1) ^ 5 := by ring

/-- `3`-full `n` and `2`-full `n + 1`. -/
lemma six_bound_three_two {n : ℕ} (hn : 0 < n) (h3 : (3).Full n) (h2 : (2).Full (n + 1)) :
    naturalRadical n ^ 6 * naturalRadical (n + 1) ^ 6 ≤ (n + 1) ^ 5 := by
  have a := rad_pow_le_of_full hn.ne' h3
  have b := rad_pow_le_of_full (Nat.succ_ne_zero n) h2
  calc naturalRadical n ^ 6 * naturalRadical (n + 1) ^ 6
      = (naturalRadical n ^ 3) ^ 2 * (naturalRadical (n + 1) ^ 2) ^ 3 := by ring
    _ ≤ (n + 1) ^ 2 * (n + 1) ^ 3 :=
        Nat.mul_le_mul (Nat.pow_le_pow_left (a.trans (Nat.le_succ n)) 2) (Nat.pow_le_pow_left b 3)
    _ = (n + 1) ^ 5 := by ring

theorem erdos_366_finite_of_abcConstants {T : ℕ → ℕ} (hT : AbcConstants T) :
    {n : ℕ | 0 < n ∧ (2).Full n ∧ (3).Full (n + 1)}.Finite :=
  finite_of_pair_bound hT _ fun _ ⟨hn, h2, h3⟩ => ⟨hn, six_bound_two_three hn h2 h3⟩

theorem erdos_366_three_two_finite_of_abcConstants {T : ℕ → ℕ} (hT : AbcConstants T) :
    {n : ℕ | 0 < n ∧ (3).Full n ∧ (2).Full (n + 1)}.Finite :=
  finite_of_pair_bound hT _ fun _ ⟨hn, h3, h2⟩ => ⟨hn, six_bound_three_two hn h3 h2⟩

theorem erdos_366_weaker_finite_of_abcConstants {T : ℕ → ℕ} (hT : AbcConstants T) :
    {n : ℕ | 0 < n ∧ (3).Full n ∧ (3).Full (n + 1)}.Finite :=
  (erdos_366_finite_of_abcConstants hT).subset fun _ ⟨hn, h3, h3'⟩ =>
    ⟨hn, full_two_of_full_three h3, h3'⟩

/-- The real step for a triple: from `c ≤ K R^(7/6)`, `R² ≤ x³` and `x² ≤ 4c`, with `x ≥ 1`, get
`x ≤ 4^12 K^12`. -/
lemma triple_real {x c K R : ℝ} (hx : 1 ≤ x) (hc : 0 ≤ c) (_hK : 0 ≤ K) (hR : 0 ≤ R)
    (habc : c ≤ K * R ^ ((7 : ℝ) / 6)) (h2 : R ^ 2 ≤ x ^ 3) (hxc : x ^ 2 ≤ 4 * c) :
    x ≤ 4 ^ 12 * K ^ 12 := by
  have hx0 : 0 < x := by linarith
  have h1 : c ^ 12 ≤ (K * R ^ ((7 : ℝ) / 6)) ^ 12 := pow_le_pow_left₀ hc habc 12
  have hR14 : (R ^ ((7 : ℝ) / 6)) ^ 12 = R ^ 14 := by
    rw [← Real.rpow_natCast (R ^ ((7 : ℝ) / 6)), ← Real.rpow_mul hR]
    norm_num
  rw [mul_pow, hR14] at h1
  have hR14' : R ^ 14 ≤ x ^ 21 := by
    calc R ^ 14 = (R ^ 2) ^ 7 := by ring
      _ ≤ (x ^ 3) ^ 7 := pow_le_pow_left₀ (by positivity) h2 7
      _ = x ^ 21 := by ring
  have h24 : x ^ 24 ≤ 4 ^ 12 * c ^ 12 := by
    calc x ^ 24 = (x ^ 2) ^ 12 := by ring
      _ ≤ (4 * c) ^ 12 := pow_le_pow_left₀ (by positivity) hxc 12
      _ = 4 ^ 12 * c ^ 12 := by ring
  have h3 : x ^ 21 * x ^ 3 ≤ x ^ 21 * (4 ^ 12 * K ^ 12) := by
    calc x ^ 21 * x ^ 3 = x ^ 24 := by ring
      _ ≤ 4 ^ 12 * c ^ 12 := h24
      _ ≤ 4 ^ 12 * (K ^ 12 * R ^ 14) := mul_le_mul_of_nonneg_left h1 (by positivity)
      _ ≤ 4 ^ 12 * (K ^ 12 * x ^ 21) :=
          mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hR14' (by positivity)) (by positivity)
      _ = x ^ 21 * (4 ^ 12 * K ^ 12) := by ring
  have h4 : x ^ 3 ≤ 4 ^ 12 * K ^ 12 := le_of_mul_le_mul_left h3 (by positivity)
  exact (le_self_pow₀ hx (by norm_num)).trans h4

/-- **A triple bound under abc.** If `n ≥ 1` and `n, n + 1, n + 2` are powerful, then
`n + 2 ≤ 4^12 K^12`, where `K` is the abc constant at `ε = 1/6`. -/
lemma triple_bound {K : ℝ} (hK : 0 ≤ K) (hab : NaturalInequalityAt (1 / 6) K) {n : ℕ} (hn : 0 < n)
    (h0 : Nat.Powerful n) (h1 : Nat.Powerful (n + 1)) (h2 : Nat.Powerful (n + 2)) :
    ((n + 2 : ℕ) : ℝ) ≤ 4 ^ 12 * K ^ 12 := by
  have habc := hab 1 (n * (n + 2)) ((n + 1) ^ 2) one_pos (by positivity)
    (Nat.coprime_one_left _) (by ring)
  rw [show (1 : ℝ) + 1 / 6 = 7 / 6 by norm_num] at habc
  set R := naturalRadical (1 * (n * (n + 2)) * (n + 1) ^ 2) with hRdef
  have hRle : R ≤ naturalRadical n * naturalRadical (n + 1) * naturalRadical (n + 2) := by
    apply rad_le_of_primes_dvd (by
      have := naturalRadical_pos n; have := naturalRadical_pos (n + 1)
      have := naturalRadical_pos (n + 2); positivity)
    intro p hp hdvd
    rw [one_mul] at hdvd
    rcases (Nat.Prime.dvd_mul hp).1 hdvd with h | h
    · rcases (Nat.Prime.dvd_mul hp).1 h with h' | h'
      · exact Dvd.dvd.mul_right (Dvd.dvd.mul_right (dvd_rad hp hn.ne' h') _) _
      · exact Dvd.dvd.mul_left (dvd_rad hp (by omega) h') _
    · exact Dvd.dvd.mul_right (Dvd.dvd.mul_left (dvd_rad hp (by omega) (hp.dvd_of_dvd_pow h)) _) _
  have a := rad_pow_le_of_full hn.ne' h0
  have b := rad_pow_le_of_full (by omega : n + 1 ≠ 0) h1
  have c := rad_pow_le_of_full (by omega : n + 2 ≠ 0) h2
  have hR2 : R ^ 2 ≤ (n + 2) ^ 3 := by
    calc R ^ 2 ≤ (naturalRadical n * naturalRadical (n + 1) * naturalRadical (n + 2)) ^ 2 :=
          Nat.pow_le_pow_left hRle 2
      _ = naturalRadical n ^ 2 * naturalRadical (n + 1) ^ 2 * naturalRadical (n + 2) ^ 2 := by
          ring
      _ ≤ (n + 2) * (n + 2) * (n + 2) :=
          Nat.mul_le_mul (Nat.mul_le_mul (a.trans (by omega)) (b.trans (by omega))) c
      _ = (n + 2) ^ 3 := by ring
  have hR2' : (R : ℝ) ^ 2 ≤ ((n + 2 : ℕ) : ℝ) ^ 3 := by exact_mod_cast hR2
  have hxc : ((n + 2 : ℕ) : ℝ) ^ 2 ≤ 4 * (((n + 1) ^ 2 : ℕ) : ℝ) := by
    have : (n + 2) ^ 2 ≤ 4 * (n + 1) ^ 2 := by nlinarith
    exact_mod_cast this
  have hx : (1 : ℝ) ≤ ((n + 2 : ℕ) : ℝ) := by exact_mod_cast (by omega : 1 ≤ n + 2)
  exact triple_real hx (Nat.cast_nonneg _) hK (Nat.cast_nonneg _) habc hR2' hxc

theorem erdos_364_finite_of_abcConstants {T : ℕ → ℕ} (hT : AbcConstants T) :
    {n : ℕ | Nat.Powerful n ∧ Nat.Powerful (n + 1) ∧ Nat.Powerful (n + 2)}.Finite := by
  have hab0 := hT.2 5
  have hab : NaturalInequalityAt (1 / 6) (T 5 : ℕ) := by
    rw [show (1 : ℝ) / ((5 : ℕ) + 1) = 1 / 6 by norm_num] at hab0
    exact hab0
  refine (Set.finite_Iic (4 ^ 12 * (T 5) ^ 12)).subset ?_
  rintro n ⟨h0, h1, h2⟩
  simp only [Set.mem_Iic]
  rcases Nat.eq_zero_or_pos n with hn | hn
  · rw [hn]; exact Nat.zero_le _
  · have h := triple_bound (Nat.cast_nonneg _) hab hn h0 h1 h2
    have h' : n + 2 ≤ 4 ^ 12 * (T 5) ^ 12 := by exact_mod_cast h
    omega

end ErdosPowerfulAbc
