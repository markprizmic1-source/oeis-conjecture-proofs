# Polynomial maps ℚ × ℚ → ℚ from Alpöge's statements (Lean 4 + Mathlib)

`PolyMaps.lean` contains, in this order:

1. L. Alpöge's statement files `statements_only/FueterPolyaExplicit.lean` (sha256
   `86a32ddbafe5c734f6c135d3c512ee8f8b90f5101b6bbc52ee867118e7df6849`) and
   `statements_only/FueterPolyaConjecture.lean` (sha256
   `6263827cc42b657f75d30de92c543551b585b21736f2eed80823429467f42a92`), word for word, except that each line
   `theorem statement : Statement := sorry` is removed (the second file's duplicate `import`/`set_option`
   header lines are merged into the first).
2. `Mathoverflow21003.Statement`, the statement of `Mathoverflow21003.mathoverflow_21003` from
   google-deepmind/formal-conjectures (`FormalConjectures/Mathoverflow/21003.lean`, commit `ebeedec`), word for
   word: there is `f ∈ ℚ[x, y]` with `fun x ↦ f.eval x` bijective.
3. Proofs, with no `sorry`, of

| Lean name | Statement |
|---|---|
| `not_mathoverflow_21003_of_noRatPairing` | Alpöge's proposition `NoRatPairing` alone refutes the formal-conjectures statement `mathoverflow_21003`: no polynomial `f(x, y) ∈ ℚ[x, y]` induces a bijection `ℚ × ℚ → ℚ` |
| `not_mathoverflow_21003_of_alpoge` | the same from the full `FueterPolyaConjecture.Statement` |
| `friedman_of_alpoge` | under `FueterPolyaExplicit.Statement`, some `f(x, y) ∈ ℚ[x, y]` induces an injection `ℚ × ℚ → ℚ` (namely `x^n + 3y^n` with `n = 2·T + 1`, `T = (2^·)^[6] 421`) |
| `zagier_type_injective` | Alpöge's statement itself, restated: `x^n + 3y^n` is injective on `ℚ × ℚ` for every odd `n ≥ (2^·)^[6] 421` |

`#print axioms` gives `propext, Classical.choice, Quot.sound`. Lean v4.33.1, Mathlib
`0df444a360eaa60ab8c11dca51a86af692955474`. Build: `lake env lean PolyMaps.lean`.

The mathematics is Alpöge's: his `FueterPolyaConjecture` statement contains `NoRatPairing` word for word,
and his `FueterPolyaExplicit` statement is the injectivity of `x^n + 3y^n`. What the file adds is the check
that these are exactly the open statements as they are recorded elsewhere (the MathOverflow 21003 entry of
formal-conjectures uses `Fin 2 → ℚ` rather than `ℚ × ℚ`).

## History of the two questions

* **Injection (Friedman's question).** Harvey Friedman asked whether some `f ∈ ℚ[x, y]` induces an injection
  `ℚ × ℚ → ℚ`; Don Zagier speculated that `x^7 + 3y^7` might already work. G. Cornelissen (C. R. Acad. Sci. Paris
  328 (1999), Remarque 10) observed that the four-term generalized abc conjecture of Browkin–Brzeziński gives
  `x^n + 3y^n` for large odd `n`, and B. Poonen
  (Acta Arith. 145 (2010) 123–127) showed that the Bombieri–Lang conjecture for surfaces gives some injective
  polynomial. Alpöge's statement gives `x^n + 3y^n` for odd `n` beyond a tower of six 2's on 421.
  **Zagier's `x^7 + 3y^7` is not covered and stays open.**
* **Bijection (MathOverflow 21003, asked by user Z.H.).** No polynomial bijection was expected. T. Tao (blog, 8 June 2019)
  and a Polymath-style project (G. Kalai, 9 June 2019) discussed ruling it out under Bombieri–Lang, and G. Bresciani,
  *A higher dimensional Hilbert irreducibility theorem*, Amer. J. Math. 147 (2025), no. 3, 779–794 (arXiv:2101.01090),
  proved that there is none if the weak Bombieri–Lang conjecture for surfaces holds. Alpöge's statement `NoRatPairing`
  says there is none.

Everything here is conditional on Alpöge's announced theorems, whose proofs had not been released when this
file was written (8 December 2026).
