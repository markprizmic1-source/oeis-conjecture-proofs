# Weak Hall conjecture from Alpöge's abc statement (Lean 4 + Mathlib)

`WeakHall.lean` contains, in this order:

1. L. Alpöge's statement file `statements_only/AbcInequalityRationals.lean` (sha256
   `3272d992967acfe7799c9d401e6b77ae1fe6ff5dc43827cfd61ddfb9d7e8f1af`), word for word, except that the line
   `theorem statement : Statement := sorry` is removed.
2. The definitions `Hall.HallIneq` and `Hall.HallConjectureExp`, word for word from google-deepmind/formal-conjectures,
   `FormalConjectures/Wikipedia/Hall.lean` (commit `ebeedec`; file sha256
   `6bd8048a5d1dadc80ffd3125163c954872e72188099aa6f6f31f132d7cf15a69`). There
   `Hall.weak_hall_conjecture (ε : ℝ) (hε : ε > 0) : HallConjectureExp (2⁻¹ - ε)` is stated with `sorry`, and it is one
   of the problems in the repository's `FC100OpenSet2` list.
3. A proof, with no `sorry`, of

```lean
theorem WeakHallFromAlpoge.weak_hall_of_alpoge (h : AbcInequalityRationals.Statement) (ε : ℝ) (hε : ε > 0) :
    Hall.HallConjectureExp (2⁻¹ - ε)
```

that is: for every `ε > 0` there is `C > 0` with `|y² − x³| > C·|x|^{1/2−ε}` for all integers `x, y` with `y² ≠ x³`.
There is no coprimality assumption on `x, y`.

`#print axioms` gives `propext, Classical.choice, Quot.sound`. Lean v4.33.1, Mathlib
`0df444a360eaa60ab8c11dca51a86af692955474`. Build: `lake env lean WeakHall.lean`.

## The argument

Cases `x ≤ 0` and `y = 0` are elementary. For `x, |y| ≥ 1` put `X = x`, `Y = |y|`, `D = |Y² − X³| ≥ 1`,
`H = max(X³, Y²)`, and `g = gcd(X³, Y²)`, which divides `D`. Dividing the identity `min + D = max` by `g` gives a
coprime abc triple whose radical is at most `X · Y · D / g`. Alpöge's inequality with `ε = 1/(n+1)` gives
`H/g ≤ K (XYD/g)^{1+ε}`, hence `H ≤ K g^{−ε} (XYD)^{1+ε} ≤ K (XYD)^{1+ε}`: the factor `g` cancels (lemma `abc_gcd`).
With `X ≤ H^{1/3}` and `Y ≤ H^{1/2}`, taking logarithms gives `D ≥ K^{−1/(1+ε)} X^{1/2−3ε}` (lemma `hall_real`).
Choose `3ε ≤` the given exponent loss.

## Credit

That the abc conjecture implies the weak form of Hall's conjecture is classical; see, e.g., the introduction of
A. Dujella, *On Hall's conjecture* (arXiv:1005.3448), and R. Laniewski and K. Müller, *Weak Hall's conjecture,
approximation gains, and continued fractions* (arXiv:2609.35252, 2026), who also recover the implication for all
solutions, not only those with gcd(x, y) = 1. The mathematics is not new. What this file adds is a machine-checked derivation from Alpöge's exact statement to the exact formal-conjectures
statement, for all integers `x, y` (not only coprime ones). It is conditional on Alpöge's announced abc theorem, whose
proof had not been released when this file was written (9 December 2026).
