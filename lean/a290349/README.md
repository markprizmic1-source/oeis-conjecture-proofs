# Congruent numbers from the converses of Tunnell's theorem, and OEIS A290349 (Lean 4)

This repository proves in Lean 4 with Mathlib that the two converses of Tunnell's theorem, as stated in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures)
(`CongruentNumber.Tunnell_odd_converse` and `CongruentNumber.Tunnell_even_converse`, taken as explicit
hypotheses), imply the following:

| Theorem (`Challenge.lean` / `Solution.lean`) | Statement |
|---|---|
| `CongruentNumber.congruentNumber_of_mod_eight_of_tunnell` | every squarefree n ≡ 5, 6, 7 (mod 8) is congruent |
| `CongruentNumber.a290349_exists_of_tunnell` | for n ≥ 1, some m ∈ {1, 2, 3, 5} makes m·n congruent |
| `CongruentNumber.a290349_of_tunnell` | the least m ≥ 1 with m·n congruent ([OEIS A290349](https://oeis.org/A290349)) lies in {1, 2, 3, 5} |

The converses of Tunnell's theorem follow from the rank part of the Birch and Swinnerton-Dyer
conjecture. OpenAI posted a proof of that rank part for every elliptic curve over Q on 19 December 2026
([preprint](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf),
unrefereed). The Lean proof does not use that preprint.

## How the proof goes

- `A290349Congruent/Main.lean`, first part:
  - For n ≡ 5, 7 (mod 8), neither 2x² + y² + 32z² nor 2x² + y² + 8z² represents n. This is checked in ZMod 8.
  - For n ≡ 6 (mod 8), neither 8x² + 2y² + 64z² nor 8x² + 2y² + 16z² represents n. This is checked in ZMod 16.
  - So in both cases Tunnell's identity holds as 0 = 0, and the converse gives that n is congruent.
- Second part:
  - Being congruent is unchanged by multiplying by a nonzero square.
  - For squarefree s and m ∈ {1, 2, 3, 5}, the squarefree kernel of m·s is m·s or s/m, so its residue mod 8 depends only on s mod 240.
  - A `decide` check over all residues r < 240 with 4 ∤ r finds an m whose kernel is ≡ 5, 6, 7 (mod 8).
  - The value 4 never occurs, because 4n is congruent exactly when n is.

## Checking

```
lake exe cache get
lake build
```

`#print axioms` gives `propext`, `Classical.choice`, `Quot.sound` for all three theorems. There is no
`sorry` outside `Challenge.lean`.

## License

MIT. The definitions copied from formal-conjectures are Apache-2.0.
