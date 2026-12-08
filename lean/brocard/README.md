# Brocard's problem and Dabrowski's equation `x! + A = y²` from Alpöge's abc statement (Lean 4 + Mathlib)

`Brocard.lean` contains L. Alpöge's `AbcInequalityRationals.lean` (sha256
`3272d992967acfe7799c9d401e6b77ae1fe6ff5dc43827cfd61ddfb9d7e8f1af`) word for word, minus the `sorry` line, followed
by proofs, with no `sorry`, of

```lean
theorem BrocardFromAlpoge.brocard_dabrowski_of_alpoge (h : AbcInequalityRationals.Statement) (A : ℕ) (hA : 0 < A) :
    {p : ℕ × ℕ | p.1 ! + A = p.2 ^ 2}.Finite

theorem BrocardFromAlpoge.brocard_finite_of_alpoge (h : AbcInequalityRationals.Statement) :
    {n | ∃ m, n ! + 1 = m ^ 2}.Finite
```

The second set is the left-hand side of `Erdos398.erdos_398` in google-deepmind/formal-conjectures
(`{n | ∃ m, n ! + 1 = m ^ 2} = {4, 5, 7}`, Brocard's problem). Finiteness does **not** decide whether the set is exactly
`{4, 5, 7}`; it shows there are only finitely many solutions.

`#print axioms`: `propext, Classical.choice, Quot.sound`. Lean v4.33.1, Mathlib `0df444a3`.

## The argument

`abc_gcd` on `x! + A = y²` (every prime of `x!·y²` divides `primorial(x)·y`, and `primorial(x) ≤ 4^x`) gives
`y² ≤ K (4^x y A)^{3/2}` with `K = tower₃(102)` at `ε = 1/2`; squaring gives `y ≤ K² A³ 64^x`, so
`x! < y² ≤ K⁴ A⁶ 4096^x`, which fails for large `x` (Mathlib's `FloorSemiring.eventually_mul_pow_lt_factorial_sub`).

## Credit

M. Overholt, *The Diophantine equation n! + 1 = m²*, Bull. London Math. Soc. 25 (1993) 104 (a weak form of Szpiro's
conjecture implies finitely many solutions for `A = 1`), and A. Dąbrowski, *On the Diophantine equation x! + A = y²*,
Nieuw Arch. Wisk. (4) 14 (1996) 321–324 (finitely many solutions **unconditionally** when `A` is not a perfect square;
for square `A`, under a weak form of the abc conjecture). So the new content of `brocard_dabrowski_of_alpoge` is the case
of square `A` (including Brocard's `A = 1`), made unconditional by Alpöge's abc, plus the Lean derivation from his exact
statement. Conditional on Alpöge's announced abc theorem.
