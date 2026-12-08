# Papers

Typeset write-ups. Each PDF has a LaTeX source next to it in [`paper/`](../paper/) and a checking script in [`scripts/`](../scripts/). None of these papers has been refereed.

| Paper | Sequences | Status |
|---|---|---|
| [Coincidences between solid and plane figurate numbers: a census of 460 cases by integral points](../paper/figurate_coincidences.pdf) | A307491, A307492, A226499, A309009, A353064, A378948 | **new** for A307491, A307492, A226499 and the octahedral squares (A309009); A353064 was first proved by Dujella, Győry and Pintér (2012) and A378948 follows from Alekseyev's A152463 (2008) |
| [Erdős Problems #367 and #935 under the abc conjecture, with Lean formalizations](../paper/erdos935_abc.pdf) | Erdős #935, #367 | the abc deduction was found independently (S. Hughes recorded it for #367 in June 2026); **new**: #935(iii) from a single family of abc triples, and Lean proofs from Alpöge's abc statement of #935(i) for ℓ ≤ 2, #935(iii) for every ℓ ≥ 2 and #367(i) for k ≤ 3 |
| [Erdős Problem #212 (Erdős–Ulam) under Bombieri–Lang and abc: conditional status after Alpöge's December 2026 announcement, with a Lean check of the final step](../paper/erdos212_erdos_ulam.pdf) | Erdős #212, #213, #130 | expository record (Tao, Shaffaf, Pasten, Solymosi–de Zeeuw, ABT): #212 is answered negatively once Alpöge's announced Bombieri–Lang or number-field abc is released and checked; release-day checklist; what changes on erdosproblems.com; **Lean proof** (no sorry) that Zariski non-density (even only for countable, somewhere-dense sets) ⟹ every rational-distance set is nowhere dense ⟹ ¬erdos_212. v5, after six review passes. Zenodo v5: [10.5281/zenodo.24974526](https://doi.org/10.5281/zenodo.24974526) (all versions: [10.5281/zenodo.24972729](https://doi.org/10.5281/zenodo.24972729)) |
| [Erdős Problem #782 (squares: quasi-progressions and Hilbert cubes) under Lang's conjecture: a complete proof, a Lean check of the reduction, and the status after Alpöge's December 2026 announcement](../paper/erdos782_hilbert_cubes.pdf) — Zenodo [doi:10.5281/zenodo.24976397](https://doi.org/10.5281/zenodo.24976397) | Erdős #782 | both parts answered **no** under Lang's conjecture in all dimensions; every presentation, explicit bound d ≤ max(B(2)/4+1, 2); Lean check of the reduction ([lean/erdos782](../lean/erdos782)); conditional until Alpöge's Vojta theorem is verified |
| [Proof of Bala's supercongruence for A333593 and its two-parameter generalization](../paper/a333593_supercongruence.pdf) | A333593 | **new** |
| [Sun's conjecture 6n+1 = x²+3y²+54z² holds under GRH](../paper/a286885_ternary_grh.pdf) | A286885 | **new** (conditional on GRH; verified unconditionally to 2.1·10¹²) |
| [The numerators of the Hankel transform of 1/(pn+1)](../paper/a122251_hankel.pdf) | A122251, A122250 | **new** |
| [A product formula for the "Catbert" determinants](../paper/a296056_catbert.pdf) | A296056 | new product formula; integrality already followed from Richardson (2020) |
| [Proofs of conjectured generating functions for five OEIS sequences](../paper/five_oeis_conjectures.pdf) | A048285, A225114, A167638, A237757, A118301, A118302 | proofs; A048285 may be a reformulation of Penaud–Roques (2002) |
| [Periodicity modulo k of five sequences of Bala, and a counterexample at k = 4](../paper/bala2_periodicity.pdf) | A179929, A276371, A365777, A365782, A365794 | proofs for k ≠ 4, plus a counterexample at k = 4 (found first by AttaQ for two of the entries) |
| [A short proof of Bala's supercongruences for A183069, A333592, A003161 and A003162](../paper/a183069_supercongruence.pdf) | A183069, A333592, A003161, A003162 | independent proof (first proved by Wentao Li in Lean) |
| [Periodicity modulo k of A370092: an independent proof](../paper/a370092_periodicity.pdf) | A370092, A000670 | independent proof (first proved by P. Danesh) |
| [Bala's periodicity conjectures for OEIS sequences with e.g.f. G(eˣ−1)](../paper/bala_egf_periodicity.pdf) | 26 entries | corollaries of Danesh's theorem, checked entry by entry |
| [A short elementary proof of Bala's congruences for A277060](../paper/a277060_short_proof.pdf) | A277060 | independent proof (first proved by A. R. Epstein) |
| [A supercongruence for the lattice-path numbers of A208425](../paper/a208425_supercongruence.pdf) | A208425 | weaker independent result; the full conjecture was proved by Pan and Sun |
| [Prime congruences for symmetric and totally symmetric plane partitions](../paper/pp_congruences.pdf) | A049505, A005157, A008793 | independent proofs (Lean proofs already in open-math-agents) |

Longer Markdown write-ups that never became papers, for example the A244973 supercongruence via Coleman integration and the A357508 p^{3r+3} family, are listed in [highlights.md](highlights.md).
