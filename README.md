# Proofs of conjectures from the OEIS

Short, self-contained proofs of conjectured generating functions recorded in the [OEIS](https://oeis.org). Each comes with a script that checks it against the data.

Paper: [`paper/five_oeis_conjectures.pdf`](paper/five_oeis_conjectures.pdf)

| Sequence | Conjecture (by) | Proof idea | Script |
|---|---|---|---|
| [A048285](https://oeis.org/A048285) | Dyck paths with nondecreasing peaks: Σ (x(1−x))ⁿ / Π_{i=2..n+1} (1−2x+xⁱ) (P. Bala, 2017) | recursion on the height of each peak, plus 1−2x+xⁱ = (1−x)(1−x−…−x^{i−1}) | `scripts/a048285.py` |
| [A225114](https://oeis.org/A225114) | skew partitions without empty rows/columns: 1/(2 − S), where S is the continued fraction with numerators x,x,x²,x²,… (M. Kurkov, 2024) | split into connected components (parallelogram polyominoes); odd contraction of S gives the Bousquet-Mélou–Viennot J-fraction | `scripts/a225114.py` |
| [A167638](https://oeis.org/A167638) | 1 + x³·exp(Σ g(n,x) x^{2n}/n) (P. Bala, 2024) | logarithmic g.f. of Σ_k C(n,k)² y^k, then algebra | `scripts/a167638.py` |
| [A237757](https://oeis.org/A237757) | Σ q^{2(n+1)²} / (q;q)_{2n+1} (P. Bala, 2021) | partitions into exactly 2m parts ≥ m, minus those with all parts ≥ m+1 | `scripts/a237757.py` |
| [A118301](https://oeis.org/A118301), [A118302](https://oeis.org/A118302) | limits of alternating sums of 1/(x;x²)ₙ (P. Bala, 2021) | telescoping, then Fine's refinement of Euler's partition theorem | `scripts/a118301.py`, `scripts/fine_refinement.py` |

See also the separate repositories:
- [isthmus-free-toroidal-maps](https://github.com/markprizmic1-source/isthmus-free-toroidal-maps) (proof of the conjectured g.f. for [A343093](https://oeis.org/A343093))
- [cyclic-latin-transversals](https://github.com/markprizmic1-source/cyclic-latin-transversals) (new terms of [A006717](https://oeis.org/A006717)/[A003111](https://oeis.org/A003111))

## Author
Mark Vladimir Prizmic (markvprizmic@alumni.ucla.edu). The proofs, computer checks and draft were produced with the assistance of Claude (Anthropic).

## License
Text: CC BY 4.0. Code: MIT.
