# Pillai's conjecture from Alpöge's abc statement (Lean 4 + Mathlib)

`Pillai.lean` contains L. Alpöge's statement file `statements_only/AbcInequalityRationals.lean` (sha256
`3272d992967acfe7799c9d401e6b77ae1fe6ff5dc43827cfd61ddfb9d7e8f1af`) word for word, minus the line
`theorem statement : Statement := sorry`, followed by a proof, with no `sorry`, of

```lean
theorem PillaiFromAlpoge.pillais_conjecture_of_alpoge (h : AbcInequalityRationals.Statement)
    (a b c : ℕ) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    { (x, y, m, n) : (ℕ × ℕ × ℕ × ℕ) |
      1 < x ∧ 1 < y ∧ 1 < m ∧ 1 < n ∧ (m, n) ≠ (2, 2) ∧
      a * x^n - b * y^m = c }.Finite
```

The binders and conclusion are, word for word, those of `Catalan.pillais_conjecture` in google-deepmind/formal-conjectures
(`FormalConjectures/Wikipedia/Catalan.lean`, commit `ebeedec`, file sha256
`64ffdb7d5d1b7323d356f64fab050cfa9442dbe2243cffc17fb12ca2aa975ca4`), where it is stated with `sorry` and marked
`research open`. So: for fixed positive `a, b, c`, the equation `a xⁿ − b yᵐ = c` has only finitely many solutions
with `x, y, m, n > 1` and `(m, n) ≠ (2, 2)`.

`#print axioms`: `propext, Classical.choice, Quot.sound`. Lean v4.33.1, Mathlib `0df444a3`.

## The argument

Put `A = b yᵐ`, `C = a xⁿ`, so `A + c = C`. The lemma `abc_gcd` (abc without a coprimality hypothesis: divide by
`gcd(A, C)`, which divides `c`, and the gcd cancels) gives `a xⁿ ≤ K (a b c x y)^{13/12}` with Alpöge's
`K = tower₃(222)` at `ε = 1/12`. Since `1/m + 1/n ≤ 5/6` when `(m, n) ≠ (2, 2)`, `x ≤ H^{1/n}` and `y ≤ H^{1/m}` with
`H = a xⁿ`, logarithms give `H ≤ exp((72/7)(log K + (13/12) log(abc)))`. All of `x, y, m, n` are at most `H`.

## Credit

That the abc conjecture implies Pillai's conjecture is classical (see e.g. M. Waldschmidt, *Perfect powers: Pillai's
works and their developments*, arXiv:0908.4031). The mathematics is not new; the machine-checked derivation from
Alpöge's exact statement to the exact formal-conjectures statement is. Conditional on Alpöge's announced abc theorem
(proof not public as of 9 December 2026).
