# Erdős #935, parts (i) and (iii) for every ℓ, from Alpöge's abc statement (Lean 4)

**Headline (8 December 2026):** `Erdos935Complete.lean` proves

```
theorem erdos_935_parts_i_and_iii_of_abc (h : AbcStatement.AbcInequality) :
    (∀ ε : ℝ, 0 < ε → ∀ ℓ : ℕ, 1 ≤ ℓ → ∀ᶠ n : ℕ in atTop,
      ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) < (n : ℝ) ^ (2 + ε)) ∧
    (∀ ℓ : ℕ, 2 ≤ ℓ → Tendsto
      (fun n : ℕ ↦ ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) / (n : ℝ) ^ (ℓ + 1))
      atTop (nhds 0))
```

- The two conjuncts are `Erdos935.erdos_935.parts.i` and `Erdos935.erdos_935.parts.iii` from google-deepmind/formal-conjectures, word for word, for **every** ℓ.
- Part (ii) is unconditional (van Doorn). So, given abc, this settles every part of Erdős #935.
- No `sorry`. `#print axioms` gives `[propext, Classical.choice, Quot.sound]`.
- Build: `lake exe cache get && lake build Erdos935Complete`.

Part (i) for every ℓ is in `Erdos935All.lean`. It uses no Belyi maps. The abc triple is A = B + (A − B), where A = ∏_{i even} (X+i)^C(ℓ,i) and B = ∏_{i odd} (X+i)^C(ℓ,i). These are built by the recursion A_{ℓ+1} = A_ℓ · B_ℓ(X+1), B_{ℓ+1} = B_ℓ · A_ℓ(X+1). A and B have degree 2^(ℓ−1), and A − B has degree at most 2^(ℓ−1) − ℓ, because f(x)g(x+1) − g(x)f(x+1) always loses a degree. abc then gives rad(n⋯(n+ℓ)) ≫ n^(ℓ−δ), and Q₂ ≤ (P/rad P)² gives part (i). The gcd of A(n) and B(n) needs no bound: it cancels in the abc inequality. See `notes/erdos935_all_ell_explicit_identity.md`.

Credits: Feng et al. (arXiv:2601.22401, §4.2) noted that abc implies (iii). S. Hughes gave the abc argument for #367 (forum, 10 June 2026). The implication via Langevin's radical bound is classical. What is new here is the complete formal proof.

**Also (8 December 2026):** `Erdos367All.lean` proves `Erdos367.erdos_367.parts.i` from formal-conjectures, word for word, for **every** k ≥ 1, from the same abc hypothesis. It deduces this from part (i) of #935, via ∏ B₂(m) ≤ B₂(∏ m). There is no `sorry`, and the axioms are the standard three. Hughes gave the informal abc argument for #367 (forum, 10 June 2026).

---

# Erdős #935 (part (i) for ℓ ≤ 2, part (iii) for every ℓ ≥ 2) and #367 (part (i), k ≤ 3) from Alpöge's abc statement (Lean 4)

`Erdos935.lean` proves

```
theorem Erdos935Abc.erdos_935_parts_i_of_abc_le_two (h : AbcStatement.AbcInequality) :
    ∀ ε : ℝ, 0 < ε → ∀ ℓ : ℕ, 1 ≤ ℓ → ℓ ≤ 2 → ∀ᶠ n : ℕ in atTop,
      ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) < (n : ℝ) ^ (2 + ε)
```

- The hypothesis `AbcStatement.AbcInequality` is copied verbatim from Levent Alpöge's `statements_only/AbcInequalityRationals.lean` (7 Dec 2026).
- The conclusion is `Erdos935.erdos_935.parts.i` from google-deepmind/formal-conjectures, restricted to ℓ ≤ 2, with `Erdos367.B` copied verbatim.
- No `sorry`. `#print axioms` gives `[propext, Classical.choice, Quot.sound]`.
- Toolchain `leanprover/lean4:v4.33.1`, Mathlib `0df444a` (the formal-conjectures pin).

Build: `lake exe cache get && lake env lean Erdos935.lean`

The underlying abc deduction was obtained independently; S. Hughes had recorded the same radical-bound argument earlier for the equivalent Problem #367 (forum thread, 10 June 2026). This file is a formal verification of the ℓ ≤ 2 case. Once Alpöge's proof of `AbcInequalityRationals.statement` is released, applying this theorem to it gives part (i) for ℓ ≤ 2 unconditionally. For all ℓ, see `notes/erdos935_abc_ell2.md`; that case needs Langevin's theorem, which is not yet formalized here.

## Erdős #367, part (i), k ≤ 3

`Erdos367Abc.lean` (imports `Erdos935`) proves

```
theorem Erdos367Abc.erdos_367_parts_i_of_abc_le_three (h : AbcStatement.AbcInequality) :
    ∀ k : ℕ, 1 ≤ k → k ≤ 3 →
    ∃ e : ℕ → ℝ, e =o[atTop] (1 : ℕ → ℝ) ∧
      ∀ᶠ n in atTop, ((∏ m ∈ .Ico n (n + k), Erdos367.B 2 m : ℕ) : ℝ) ≤ (n : ℝ) ^ (2 + e n)
```

- The conclusion is `Erdos367.erdos_367.parts.i` from formal-conjectures, restricted to `k ≤ 3`.
- No `sorry`. Axioms: `[propext, Classical.choice, Quot.sound]`.
- Build: `lake exe cache get && lake build`.
- Write-up: `notes/erdos367_abc.md`. The abc deduction for all k is due to S. Hughes (#367 forum thread, 10 June 2026).

## Erdős #935, part (iii), every ℓ ≥ 2

`Erdos935iii.lean` (imports `Erdos367Abc`) proves

```
theorem Erdos935iii.erdos_935_parts_iii_of_abc (h : AbcStatement.AbcInequality) :
    ∀ ℓ : ℕ, 2 ≤ ℓ → Tendsto
      (fun n : ℕ ↦ ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) / (n : ℝ) ^ (ℓ + 1))
      atTop (nhds 0)
```

- The conclusion is `Erdos935.erdos_935.parts.iii` from formal-conjectures, word for word, for **every** ℓ ≥ 2 (no restriction on ℓ).
- Proof: the case ℓ = 2 comes from part (i) for ℓ = 2 with ε = 1/2. The step ℓ → ℓ + 1 uses two elementary facts: Q₂(ab) ≤ Q₂(a)·b·gcd(a, b), checked prime by prime; and gcd(n⋯(n+ℓ), n+ℓ+1) ≤ (ℓ+1)^(ℓ+1). Langevin's theorem is not needed for part (iii).
- No `sorry`. `#print axioms` gives `[propext, Classical.choice, Quot.sound]`.
- Build: `lake exe cache get && lake build Erdos935iii` (or `lake env lean Erdos935iii.lean` after building `Erdos367Abc`).
- The informal implication abc ⇒ (iii) is in [Fe26, §4.2] (Feng et al., arXiv:2601.22401). This file is a formal proof of it.

## Erdős #137 under abc (8 Dec 2026)

`Erdos137.lean`: `Erdos137Abc.erdos_137_finite_of_abc` — from Alpöge's `AbcStatement.AbcInequality`, for every k ≥ 3 the set of n with (n+1)⋯(n+k) powerful is finite. The product is written exactly as in `Erdos137.erdos_137` (formal-conjectures), and `Nat.Full`/`Nat.Powerful` are copied verbatim from formal-conjectures. Proof: a powerful product is its own powerful part B₂, which is ≥ m³, while `erdos_935_parts_i_of_abc` gives B₂ < m^(5/2) for large m. No `sorry`; axioms propext, Classical.choice, Quot.sound.

`Erdos137Check.lean` includes Alpöge's original `AbcInequalityRationals.lean` (final `sorry` removed), checks `AbcInequalityRationals.Statement ↔ AbcStatement.AbcInequality` by `Iff.rfl`, and gives `erdos_137_finite_of_alpoge` with Alpöge's statement as the hypothesis.

**Prior art.** The abc consequences proved here (#935(i), and #137 finiteness) also follow from Langevin's abc bound rad(n(n+1)⋯(n+k−1)) ≫ n^{k−1−ε} (Langevin 1993–94; Granville, IMRN 1998; Shorey–Tijdeman arXiv:1612.05438, Thm 8.1(b)). The contribution here is the formal derivation from Alpöge's explicit statement.
