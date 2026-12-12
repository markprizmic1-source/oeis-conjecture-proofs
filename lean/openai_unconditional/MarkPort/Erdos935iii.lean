import MarkPort.Erdos367Abc

/-!
# Erdős Problem 935, part (iii), for every `ℓ ≥ 2`, from Alpöge's abc statement

Conclusion stated exactly as `Erdos935.erdos_935.parts.iii` in google-deepmind/formal-conjectures:
for every `ℓ ≥ 2`,
`Q₂(n(n+1)⋯(n+ℓ)) / n^(ℓ+1) → 0`, where `Q₂ = Erdos367.B 2` is the powerful part.
Hypothesis: `AbcStatement.AbcInequality`, copied verbatim from Alpöge's statements release
(see `Erdos935.lean`).

Proof.
* `ℓ = 2`: part (i) for `ℓ = 2` (`erdos_935_parts_i_of_abc_le_two`, with `ε = 1/2`) gives
  `Q₂(n(n+1)(n+2)) < n^(5/2)` for large `n`, so the ratio is at most `n^(-1/2)`.
* `ℓ → ℓ + 1`: `Q₂(a b) ≤ Q₂(a) · b · gcd(a, b)` (`B2_mul_le`, checked prime by prime) and
  `gcd(n⋯(n+ℓ), n+ℓ+1) ≤ (ℓ+1)^(ℓ+1)` (`gcd_consecutive_le`) give
  `Q₂(n⋯(n+ℓ+1)) / n^(ℓ+2) ≤ (Q₂(n⋯(n+ℓ)) / n^(ℓ+1)) · (ℓ+1)^(ℓ+1) · (1 + (ℓ+1)/n)`,
  and the right side tends to `0 · C · 1 = 0`.
-/

open Filter Real Topology

namespace Erdos935iii

open AbcStatement Erdos935Abc Erdos367Abc

/-- The prime-by-prime inequality behind `B2_mul_le`. -/
lemma g_two_le (p x y : ℕ) (hp : 1 ≤ p) :
    g 2 p (x + y) ≤ g 2 p x * p ^ y * p ^ (min x y) := by
  unfold g
  have h1 : 1 ≤ p ^ (min x y) := Nat.one_le_pow _ _ hp
  by_cases hx : 2 ≤ x
  · rw [if_pos (by omega : 2 ≤ x + y), if_pos hx, pow_add]
    calc p ^ x * p ^ y = p ^ x * p ^ y * 1 := (mul_one _).symm
      _ ≤ p ^ x * p ^ y * p ^ (min x y) := Nat.mul_le_mul_left _ h1
  · rw [if_neg hx, one_mul, ← pow_add]
    by_cases hxy : 2 ≤ x + y
    · rw [if_pos hxy]
      exact Nat.pow_le_pow_right hp (by omega)
    · rw [if_neg hxy]
      exact Nat.one_le_pow _ _ hp

/-- A number is the product of `p ^ v_p` over any finite set of primes containing its support. -/
lemma prod_pow_of_subset {n : ℕ} (hn : n ≠ 0) {S : Finset ℕ} (hS : n.primeFactors ⊆ S) :
    ∏ p ∈ S, p ^ (n.factorization p) = n := by
  rw [← Finsupp.prod_of_support_subset n.factorization (by rwa [Nat.support_factorization])
    (fun p k => p ^ k) (fun _ _ => pow_zero _)]
  exact Nat.prod_factorization_pow_eq_self hn

/-- `gcd(x y, c)` divides `gcd(x, c) · gcd(y, c)`. -/
lemma gcd_mul_dvd (x y c : ℕ) : Nat.gcd (x * y) c ∣ Nat.gcd x c * Nat.gcd y c := by
  have hd : Nat.gcd (x * y) c ∣ Nat.gcd (Nat.gcd (x * y) c) x * Nat.gcd (Nat.gcd (x * y) c) y :=
    Nat.dvd_gcd_mul_gcd_iff_dvd_mul.mpr (Nat.gcd_dvd_left _ _)
  refine hd.trans (mul_dvd_mul ?_ ?_)
  · rw [Nat.gcd_comm x c]
    exact Nat.gcd_dvd_gcd_of_dvd_left x (Nat.gcd_dvd_right _ _)
  · rw [Nat.gcd_comm y c]
    exact Nat.gcd_dvd_gcd_of_dvd_left y (Nat.gcd_dvd_right _ _)

/-- `Q₂(a b) ≤ Q₂(a) · b · gcd(a, b)`. -/
lemma B2_mul_le {a b : ℕ} (ha : a ≠ 0) (hb : b ≠ 0) :
    Erdos367.B 2 (a * b) ≤ Erdos367.B 2 a * b * Nat.gcd a b := by
  have hab : a * b ≠ 0 := mul_ne_zero ha hb
  set S := (a * b).primeFactors with hS
  have hSa : a.primeFactors ⊆ S := Nat.primeFactors_mono (dvd_mul_right a b) hab
  have hSb : b.primeFactors ⊆ S := Nat.primeFactors_mono (dvd_mul_left b a) hab
  have hg0 : Nat.gcd a b ≠ 0 := (Nat.gcd_pos_of_pos_left b (Nat.pos_of_ne_zero ha)).ne'
  have hSg : (Nat.gcd a b).primeFactors ⊆ S :=
    Nat.primeFactors_mono ((Nat.gcd_dvd_left a b).trans (dvd_mul_right a b)) hab
  have hbS : b = ∏ p ∈ S, p ^ (b.factorization p) := (prod_pow_of_subset hb hSb).symm
  have hgS : Nat.gcd a b = ∏ p ∈ S, p ^ (min (a.factorization p) (b.factorization p)) := by
    rw [← prod_pow_of_subset hg0 hSg]
    apply Finset.prod_congr rfl
    intro p _
    rw [Nat.factorization_gcd ha hb, Finsupp.inf_apply]
  have hR : Erdos367.B 2 a * b * Nat.gcd a b = ∏ p ∈ S,
      (g 2 p (a.factorization p) * p ^ (b.factorization p) *
        p ^ (min (a.factorization p) (b.factorization p))) := by
    rw [Finset.prod_mul_distrib, Finset.prod_mul_distrib, ← B_eq_prod_of_subset 2 a hSa,
      ← hbS, ← hgS]
  rw [hR, B_eq_prod 2 (a * b), Nat.factorization_mul ha hb]
  apply Finset.prod_le_prod'
  intro p hp
  simpa using g_two_le p (a.factorization p) (b.factorization p)
    (Nat.prime_of_mem_primeFactors hp).one_lt.le

/-- `gcd(∏ f, c)` divides `∏ gcd(f i, c)`. -/
lemma gcd_prod_dvd (s : Finset ℕ) (f : ℕ → ℕ) (c : ℕ) :
    Nat.gcd (∏ i ∈ s, f i) c ∣ ∏ i ∈ s, Nat.gcd (f i) c := by
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s has ih =>
    rw [Finset.prod_insert has, Finset.prod_insert has]
    exact (gcd_mul_dvd (f a) _ c).trans (mul_dvd_mul_left _ ih)

/-- The next integer shares at most a bounded factor with the product of the previous ones. -/
lemma gcd_consecutive_le (n ℓ : ℕ) :
    Nat.gcd (∏ m ∈ Finset.Icc n (n + ℓ), m) (n + ℓ + 1) ≤ (ℓ + 1) ^ (ℓ + 1) := by
  have hpos : 0 < ∏ i ∈ Finset.Icc n (n + ℓ), Nat.gcd i (n + ℓ + 1) := by
    apply Finset.prod_pos
    intro i _
    exact Nat.gcd_pos_of_pos_right _ (by omega)
  calc Nat.gcd (∏ m ∈ Finset.Icc n (n + ℓ), m) (n + ℓ + 1)
      ≤ ∏ i ∈ Finset.Icc n (n + ℓ), Nat.gcd i (n + ℓ + 1) :=
        Nat.le_of_dvd hpos (gcd_prod_dvd _ _ _)
    _ ≤ (ℓ + 1) ^ (Finset.Icc n (n + ℓ)).card := by
        apply Finset.prod_le_pow_card
        intro i hi
        rw [Finset.mem_Icc] at hi
        have hd : Nat.gcd i (n + ℓ + 1) ∣ (n + ℓ + 1) - i :=
          Nat.dvd_sub (Nat.gcd_dvd_right _ _) (Nat.gcd_dvd_left _ _)
        have := Nat.le_of_dvd (by omega) hd
        omega
    _ = (ℓ + 1) ^ (ℓ + 1) := by
        rw [Nat.card_Icc]
        congr 1
        omega

/-- One more factor costs at most a factor `(n + ℓ + 1) · (ℓ + 1)^(ℓ + 1)`. -/
lemma B_succ_le (n ℓ : ℕ) (hn : 1 ≤ n) :
    Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + (ℓ + 1)), m) ≤
      Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) * (n + ℓ + 1) * (ℓ + 1) ^ (ℓ + 1) := by
  have hP : ∏ m ∈ Finset.Icc n (n + ℓ), m ≠ 0 := by
    rw [Finset.prod_ne_zero_iff]
    intro m hm
    rw [Finset.mem_Icc] at hm
    omega
  have hsplit : ∏ m ∈ Finset.Icc n (n + (ℓ + 1)), m =
      (∏ m ∈ Finset.Icc n (n + ℓ), m) * (n + ℓ + 1) := by
    rw [show n + (ℓ + 1) = n + ℓ + 1 by ring, Finset.prod_Icc_succ_top (by omega)]
  rw [hsplit]
  calc Erdos367.B 2 ((∏ m ∈ Finset.Icc n (n + ℓ), m) * (n + ℓ + 1))
      ≤ Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) * (n + ℓ + 1) *
          Nat.gcd (∏ m ∈ Finset.Icc n (n + ℓ), m) (n + ℓ + 1) :=
        B2_mul_le hP (by omega)
    _ ≤ _ := Nat.mul_le_mul_left _ (gcd_consecutive_le n ℓ)

/-- The case `ℓ = 2`, from part (i) with `ε = 1/2`. -/
lemma base_case (h : AbcInequality) :
    Tendsto (fun n : ℕ ↦
      ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + 2), m) : ℕ) : ℝ) / (n : ℝ) ^ (2 + 1))
      atTop (nhds 0) := by
  have hev := erdos_935_parts_i_of_abc_le_two h (1 / 2) (by norm_num) 2 (by norm_num) le_rfl
  have hlim : Tendsto (fun n : ℕ ↦ (n : ℝ) ^ (-(1 / 2 : ℝ))) atTop (nhds 0) :=
    (tendsto_rpow_neg_atTop (by norm_num)).comp tendsto_natCast_atTop_atTop
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hlim
  · filter_upwards with n
    positivity
  · filter_upwards [hev, eventually_ge_atTop 1] with n hn h1
    have hnpos : (0 : ℝ) < n := by exact_mod_cast h1
    rw [div_le_iff₀ (by positivity)]
    calc ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + 2), m) : ℕ) : ℝ)
        ≤ (n : ℝ) ^ (2 + 1 / 2 : ℝ) := hn.le
      _ = (n : ℝ) ^ (-(1 / 2 : ℝ)) * (n : ℝ) ^ (2 + 1) := by
          rw [← Real.rpow_natCast, ← Real.rpow_add hnpos]
          norm_num

/-- The inductive step `ℓ → ℓ + 1`. -/
lemma step (ℓ : ℕ)
    (ih : Tendsto (fun n : ℕ ↦
      ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) / (n : ℝ) ^ (ℓ + 1))
      atTop (nhds 0)) :
    Tendsto (fun n : ℕ ↦
      ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + (ℓ + 1)), m) : ℕ) : ℝ) / (n : ℝ) ^ (ℓ + 1 + 1))
      atTop (nhds 0) := by
  set C : ℝ := ((ℓ : ℝ) + 1) ^ (ℓ + 1) with hC
  have h1 : Tendsto (fun n : ℕ ↦ 1 + ((ℓ : ℝ) + 1) / (n : ℝ)) atTop (nhds 1) := by
    have := tendsto_const_div_atTop_nhds_zero_nat ((ℓ : ℝ) + 1)
    simpa using tendsto_const_nhds.add this
  have hlim : Tendsto (fun n : ℕ ↦
      ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) / (n : ℝ) ^ (ℓ + 1) * C *
        (1 + ((ℓ : ℝ) + 1) / (n : ℝ))) atTop (nhds 0) := by
    simpa using (ih.mul_const C).mul h1
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hlim
  · filter_upwards with n
    positivity
  · filter_upwards [eventually_ge_atTop 1] with n hn
    have hnpos : (0 : ℝ) < n := by exact_mod_cast hn
    have key := B_succ_le n ℓ hn
    have keyR : ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + (ℓ + 1)), m) : ℕ) : ℝ) ≤
        ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) * ((n : ℝ) + ℓ + 1) * C := by
      have := (Nat.cast_le (α := ℝ)).mpr key
      push_cast at this
      simpa [hC] using this
    rw [div_le_iff₀ (by positivity)]
    calc ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + (ℓ + 1)), m) : ℕ) : ℝ)
        ≤ ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) * ((n : ℝ) + ℓ + 1) * C :=
          keyR
      _ = ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) / (n : ℝ) ^ (ℓ + 1) * C *
            (1 + ((ℓ : ℝ) + 1) / (n : ℝ)) * (n : ℝ) ^ (ℓ + 1 + 1) := by
          field_simp
          ring

/-- **Erdős 935 (iii) from abc.** Conclusion verbatim as `Erdos935.erdos_935.parts.iii` in
formal-conjectures; hypothesis Alpöge's `AbcInequality`. -/
theorem erdos_935_parts_iii_of_abc (h : AbcInequality) :
    ∀ ℓ : ℕ, 2 ≤ ℓ → Tendsto
      (fun n : ℕ ↦ ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) / (n : ℝ) ^ (ℓ + 1))
      atTop (nhds 0) := by
  intro ℓ hℓ
  induction ℓ, hℓ using Nat.le_induction with
  | base => exact base_case h
  | succ ℓ _ ih => exact step ℓ ih

end Erdos935iii

#print axioms Erdos935iii.erdos_935_parts_iii_of_abc
