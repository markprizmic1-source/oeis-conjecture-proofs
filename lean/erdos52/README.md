# Erdős #52 (sum-product) from Alpöge's announced `ErdosSzemeredi` statement

`Erdos52.lean` contains Alpöge's `statements_only/ErdosSzemeredi.lean` (from
https://alpo.ge/statements_only.tar.gz, retrieved 8 Dec 2026; file sha256
2d5088decf56c641885be63a178bd882cf7690d654696a39921437ce50d12384), with only its final line
`theorem statement : Statement := sorry` removed, followed by:

* `Erdos52FromAlpoge.erdos_52_of_alpoge : ErdosSzemeredi.Statement → Erdos52Statement`, where
  `Erdos52Statement` is word for word the statement of `Erdos52.erdos_52` in
  google-deepmind/formal-conjectures (commit ebeedec): for every 0 < ε < 1 there is C > 0 with
  max(|A+A|, |AA|) ≥ C |A|^(2−ε) for every finite A ⊆ ℤ.
* `Erdos52FromAlpoge.erdos_52_of_manyTerms` and `many_fold_int_of_manyTerms`: the same from the part `ManyTerms` alone.
* `Erdos52FromAlpoge.many_fold_int`: the m-fold Erdős–Szemerédi conjecture over ℤ (iterated sum/product sets), for every m ≥ 2.

No `sorry`; `#print axioms` gives `[propext, Classical.choice, Quot.sound]`.
The unmodified original is kept as `ErdosSzemeredi_alpoge_original.lean`.
Lean v4.33.1, Mathlib 0df444a360eaa60ab8c11dca51a86af692955474.

The mathematics is Alpöge's: his statement is the conjecture over number fields of bounded degree.
This file only checks, formally, that it specializes to the formal-conjectures statement of #52.
