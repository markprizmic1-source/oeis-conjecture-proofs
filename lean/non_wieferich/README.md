# Infinitely many non-Wieferich primes from Alpöge's abc statement (Lean 4 + Mathlib)

`NonWieferich.lean` contains L. Alpöge's `AbcInequalityRationals.lean` (sha256
`3272d992967acfe7799c9d401e6b77ae1fe6ff5dc43827cfd61ddfb9d7e8f1af`) word for word, minus the `sorry` line; the
definitions `IsWieferichPrimeBase` and `IsWieferichPrime` word for word from google-deepmind/formal-conjectures
(`FormalConjecturesForMathlib/NumberTheory/WieferichPrime.lean`, commit `ebeedec`, file sha256
`3f611bf4bb4b42ebf813d986c4445d852a128e066da8ae1ca207136f3b7b4814`); and a proof, with no `sorry`, of

```lean
theorem NonWieferichFromAlpoge.infinite_not_wieferich_of_alpoge (h : AbcInequalityRationals.Statement) :
    {p : ℕ | p.Prime ∧ ¬ IsWieferichPrime p}.Infinite
```

`#print axioms`: `propext, Classical.choice, Quot.sound`. Lean v4.33.1, Mathlib `0df444a3`.

Note: formal-conjectures asks whether there are infinitely many **Wieferich** primes (`WieferichPrime.infinite_isWieferichPrime`);
that is not touched. This file proves the complementary statement, that infinitely many primes are **not** Wieferich.

## The argument

1. `not_wieferich_of_exact`: a prime `p` with `p ∣ 2ⁿ − 1` and `p² ∤ 2ⁿ − 1` is not Wieferich. (If `2^{p−1} ≡ 1 mod p²`
   and `2ⁿ = 1 + pt`, then `1 ≡ (2^{p−1})ⁿ = (1 + pt)^{p−1} ≡ 1 + (p−1)pt (mod p²)`, so `p ∣ t`.)
2. `rad_sq_le`: `rad(m)² ≤ S(m) · m`, where `S(m)` is the product of the primes dividing `m` exactly once.
3. `two_pow_le`: abc on `1 + (2ⁿ − 1) = 2ⁿ` with `ε = 1/2` gives `2ⁿ ≤ 64 K⁴ S(2ⁿ − 1)³`.
4. If only finitely many primes were non-Wieferich, every `S(2ⁿ − 1)` would divide their product, a fixed number,
   contradicting step 3 for large `n`.

## Credit

J. H. Silverman, *Wieferich's criterion and the abc-conjecture*, J. Number Theory 30 (1988) 226–237. The mathematics is
Silverman's; the Lean derivation from Alpöge's exact statement is new. Conditional on Alpöge's announced abc theorem.
