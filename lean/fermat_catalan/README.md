# Fermat–Catalan from Alpöge's abc statement (Lean 4 + Mathlib)

`FermatCatalan.lean` contains, in this order:

1. L. Alpöge's statement file `statements_only/AbcInequalityRationals.lean` (sha256
   `3272d992967acfe7799c9d401e6b77ae1fe6ff5dc43827cfd61ddfb9d7e8f1af`), word for word,
   except that the line `theorem statement : Statement := sorry` is removed.
2. The definitions `FermatCatalanSet'`, `FermatCatalanSet` and `fermatCatalanConjecture`, word for word
   from google-deepmind/formal-conjectures, `FormalConjectures/Wikipedia/FermatCatalanConjecture.lean`
   (commit `ebeedec`; file sha256 `8f64dcbce7e19bbd289e07bc5a914415bca3d485fe1492ccf9b0ca32e9afd071`).
   Only the `module` / `public import` / `@[expose]` header lines are left out so that the file builds
   on plain Mathlib. `FermatCatalanConjecture.fermat_catalan` is one of the problems in that repository's
   `FC100OpenSet2` list.
3. A proof, with no `sorry`, of

```lean
theorem FermatCatalanFromAlpoge.fermat_catalan_of_alpoge
    (h : AbcInequalityRationals.Statement) : FermatCatalanConjecture.fermatCatalanConjecture
```

and two stronger forms:

* `fermat_catalan_effective`: every solution of `a^m + b^n = c^k` with `a, b, c ≥ 1`,
  `gcd(a, b) = 1` and `1/m + 1/n + 1/k < 1` has `c^k ≤ T^1764`, where `T = tower 3 582 = 2^2^2^582`
  is Alpöge's constant at `n = 41` (so `ε = 1/42`).
* `fermat_catalan_tuples_of_alpoge`: once the bases equal to 1 are excluded (they give the infinite
  family `1^m + 2^3 = 3^2`), there are only finitely many 6-tuples `(a, b, c, m, n, k)`.

`#print axioms` gives `propext, Classical.choice, Quot.sound` for all three. Lean v4.33.1,
Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`. Build: `lake env lean FermatCatalan.lean`.

## The argument

If `1/m + 1/n + 1/k < 1` then `1/m + 1/n + 1/k ≤ 1/2 + 1/3 + 1/7 = 41/42`. Put `A = a^m`, `B = b^n`,
`C = c^k`. Then `rad(ABC) ≤ abc ≤ C^{1/m + 1/n + 1/k} ≤ C^{41/42}`, and abc with `ε = 1/42` gives
`C ≤ T · C^{(41/42)(43/42)} = T · C^{1763/1764}`, so `C ≤ T^{1764}`.

## Credit

That the abc conjecture implies the Fermat–Catalan conjecture is classical and well known (see e.g.
the Wikipedia article on the Fermat–Catalan conjecture, and A. Granville and T. J. Tucker, "It's as
easy as abc", Notices AMS 49 (2002), 1224–1231). The mathematics here is not new. What this file adds is
a machine-checked derivation from Alpöge's exact Lean statement to the exact formal-conjectures
statement, with his explicit constant carried through. The result is conditional on Alpöge's
announced abc theorem, whose proof had not been released when this file was written (8 December 2026).
