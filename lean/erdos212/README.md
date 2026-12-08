# Erdős #212 (Erdős–Ulam): no dense rational-distance set, from Zariski non-density (Lean 4)

`Erdos212.lean` proves

```
theorem Erdos212.not_erdos_212_of_notZariskiDense (h : NotZariskiDense) : ¬ Erdos212Statement
```

- `Erdos212Statement` is the body of `Erdos212.erdos_212` in google-deepmind/formal-conjectures, word for word:
  `∃ u : Set ℂ, Dense u ∧ u.Pairwise fun c₁ c₂ => dist c₁ c₂ ∈ Set.range Rat.cast`.
- `NotZariskiDense` says that every rational-distance set lies in the zero set of a nonzero `MvPolynomial (Fin 2) ℝ`. This is the theorem of Tao (2014, Remark 5) and Shaffaf (2018), conditional on Bombieri–Lang for surfaces of general type over ℚ, which L. Alpöge announced as proved on 7–8 Dec 2026.
- The unconditional core lemma is `not_dense_of_subset_zeroSet`: the zero set of a nonzero real polynomial contains no dense set. It needs no Solymosi–de Zeeuw.
- No `sorry`. `#print axioms` gives `[propext, Classical.choice, Quot.sound]`.
- Toolchain: Lean v4.33.1, with the same Mathlib commit as `lean/erdos935`. Build with `lake exe cache get && lake build`.

**Not formalized:** Bombieri–Lang ⟹ `NotZariskiDense` (Tao's Theorem 4, which says the distance surfaces are of general type). Mathlib cannot yet state "general type".

Paper: [`paper/erdos212_erdos_ulam.pdf`](../../paper/erdos212_erdos_ulam.pdf).
