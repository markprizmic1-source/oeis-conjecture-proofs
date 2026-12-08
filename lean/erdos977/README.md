# Erdős Problem 977 (factorial variant) from Alpöge's abc statement: P(n! + 1)/n → ∞ (Lean 4 + Mathlib)

`Erdos977.lean` contains L. Alpöge's statement file `statements_only/AbcInequalityRationals.lean` (sha256
`3272d992967acfe7799c9d401e6b77ae1fe6ff5dc43827cfd61ddfb9d7e8f1af`) word for word, minus the line
`theorem statement : Statement := sorry`; the definition `Nat.maxPrimeFac` and the lemma `Nat.le_maxPrimeFac` from
google-deepmind/formal-conjectures (`FormalConjecturesForMathlib/Data/Nat/MaxPrimeFac.lean`, commit `ebeedec`, sha256
`9bda7e76…7923`), word for word; and a proof, with no `sorry`, of

```lean
theorem Erdos977FromAlpoge.erdos_977_factorial_of_alpoge (h : AbcInequalityRationals.Statement) :
    Tendsto (fun n : ℕ ↦ (Nat.maxPrimeFac (n.factorial + 1) : ℝ) / n) atTop atTop
```

The conclusion is, word for word, formal-conjectures' `Erdos977.erdos_977.variants.factorial`
(`FormalConjectures/ErdosProblems/977.lean`, sha256 `ff746d4f…06ef4`), stated there with `sorry` and marked
`research open` ("is it true that P(n!+1)/n → ∞? This appears to be open still").

`#print axioms`: `propext, Classical.choice, Quot.sound`. Lean v4.33.1, Mathlib `0df444a3`.

## The argument

Let `P = P(n! + 1)`. Every prime factor of `n!(n! + 1)` is at most `n + P`, so `rad(n!(n! + 1)) ≤ primorial(n + P) ≤ 4^(n+P)`.
Alpöge's inequality with index 1 (`ε = 1/2`, `K = tower₃(102)`) applied to `1 + n! = n! + 1` gives
`n! < K² · 64^(n+P)`. If `P ≤ C n` for a fixed `C`, the right side is at most `K² · (64^(C+1))^n`, which `n!` exceeds for
all large `n`. So `P > C n` for all large `n`, for every `C`.

## Credit

Murty and Wong (2002) proved the stronger `P(n! + 1) > (1 + o(1)) n log n` under the abc conjecture; erdosproblems.com
and formal-conjectures cite them. The short argument above gives only `P/n → ∞`. The mathematics is not new; the
machine-checked derivation from Alpöge's exact statement to the exact formal-conjectures statement is. Conditional on
Alpöge's announced abc theorem (proof not public as of 9 December 2026).
