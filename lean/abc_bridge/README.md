# Bridge: Alpöge's abc statement ⇒ formal-conjectures `ABC.abc`

`AbcBridge.lean` = Alpöge's `statements_only/AbcInequalityRationals.lean` (sha256
3272d992967acfe7799c9d401e6b77ae1fe6ff5dc43827cfd61ddfb9d7e8f1af; final `sorry` line removed), followed by
`AbcBridge.abc` and `AbcBridge.abc_lt_constant_mul`, which are word for word `ABC.abc` and
`ABC.abc.variants.lt_constant_mul` from google-deepmind/formal-conjectures (`FormalConjectures/Wikipedia/ABC.lean`,
commit ebeedec), with `radical` copied verbatim, proved from `AbcInequalityRationals.AbcStatement.AbcInequality`.

Use: any Lean proof that assumes `ABC.abc` (e.g. existing proofs for Erdős #393 and #936) can take
`AbcBridge.abc h` instead, with `h` Alpöge's theorem once released.

No `sorry`; axioms propext, Classical.choice, Quot.sound. Lean v4.33.1, Mathlib 0df444a3.
