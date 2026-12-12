# Unconditional Lean proofs from OpenAI's abc and ERH theorems (13 December 2026)

On 12 December 2026 OpenAI added Lean proofs of the *abc* conjecture and of the Extended Riemann Hypothesis to
[openai/math](https://github.com/openai/math) (commit `0a7d702`, merge of PR #8). The *abc* theorem is
`OAI.NumberTheory.ABC.abc.variants.lt_constant_mul`. Its statement is word for word
`ABC.abc.variants.lt_constant_mul` of google-deepmind/formal-conjectures.

This folder turns the *abc*-conditional results of this repository into unconditional Lean theorems:
OpenAI's theorem replaces the hypothesis. Earlier, that hypothesis was L. Alpöge's announced statement.

## Results

Every theorem below compiles with `#print axioms` = `[propext, Classical.choice, Quot.sound]`.
Each conclusion is the same statement as in the conditional version (the formal-conjectures statement, where there is one).

| Theorem | Statement | File |
|---|---|---|
| **`Unconditional.erdos_373`** | **Erdős #373: `n! = a₁!⋯a_k!` with `n − 1 > a₁ ≥ ⋯ ≥ a_k ≥ 2` has only finitely many solutions.** This is `Erdos373.S.Finite`, the open main statement `erdos_373` of formal-conjectures, with `S` copied verbatim | `Unconditional373.lean` |
| `Unconditional.erdos_935_parts_i_and_iii` | Erdős #935 (i) for every ℓ ≥ 1 and (iii) for every ℓ ≥ 2 (formal-conjectures `erdos_935.parts.i/iii`) | `Unconditional935.lean` |
| `Unconditional.erdos_367_parts_i` | Erdős #367 (i) for every k (formal-conjectures `erdos_367.parts.i`) | `Unconditional935.lean` |
| `Unconditional.erdos_137_finite` | Erdős #137: for k ≥ 3, the product of k consecutive integers is powerful only finitely often | `Unconditional935.lean` |
| `FermatCatalanUnconditional.fermat_catalan` | Fermat–Catalan conjecture (formal-conjectures `fermatCatalanConjecture`) | `UnconditionalFermatCatalan.lean` |
| `PillaiUnconditional.pillais_conjecture` | Pillai's conjecture (formal-conjectures `Catalan.pillais_conjecture`) | `UnconditionalPillai.lean` |
| `WeakHallUnconditional.weak_hall` | Weak Hall conjecture, exponent 1/2 − ε | `UnconditionalWeakHall.lean` |
| `NonWieferichUnconditional.infinite_not_wieferich` | Infinitely many non-Wieferich primes (Silverman's theorem from abc) | `UnconditionalNonWieferich.lean` |
| `BrocardUnconditional.brocard_dabrowski`, `brocard_finite` | x! + A = y² has finitely many solutions for every A ≥ 1; Brocard's n! + 1 = m² has finitely many | `UnconditionalBrocard.lean` |
| `Erdos977Unconditional.erdos_977_factorial` | Erdős #977 for n! + 1: P(n! + 1)/n → ∞ | `UnconditionalErdos977.lean` |

The mathematics of each implication is classical: Langevin and Granville for #935, #367 and #137 (with S. Hughes for #367);
Dąbrowski and Overholt for Brocard; Silverman for non-Wieferich primes; and the standard arguments for Fermat–Catalan,
Pillai and Hall. The papers in `paper/` give the credits. What is new here is the complete machine-checked
derivation from a proved *abc* theorem.

## Erdős #373

`Erdos373Abc.finite_of_abc` (repo markprizmic1-source/erdos373-abc-lean, commit 7645045; Palomar record
PALOMAR-2026-12-10-000029; formal-conjectures `erdos_373.variants.of_abc`, merged in PR #10113) proves finiteness
from the statement of formal-conjectures' `ABC.abc`. OpenAI proves that statement word for word (`OAI.NumberTheory.ABC.abc`).
`Unconditional.erdos_373` composes the two. The mathematics is Luca's (Math. Proc. Camb. Phil. Soc. 143 (2007) 533–542,
conditional on abc). The #373 package was written for Mathlib v4.36.0 and uses the prime number theorem. The files in
`Backport/` bring that theorem to OpenAI's Mathlib (see `Backport/README.md`). The #373 files themselves are unchanged,
except that the `module`/`public` keywords were removed and `Analysis.lean` imports `Backport.WeakPNT`.

## How the bridge works

Alpöge's statement has a specific tower constant. OpenAI's theorem has a different one, much larger than Alpöge's.
Every proof in this repository used the constant only through its positivity. So the hypothesis is weakened to
`WeakStatement` / `AbcInequality`: for each n, *some* positive T satisfies Alpöge's inequality with exponent 1 + 1/(n+1).
`OpenAIAbcBridge.abcWeak_of_oai` derives this from OpenAI's statement. The conditional theorems against Alpöge's
statement are kept: `weakStatement_of_statement` and `AbcInequality.of_alpoge` show that his statement implies the weak one.

`fermat_catalan_effective` (the explicit bound with Alpöge's constant) still assumes Alpöge's statement. It is not made unconditional.

## ERH

`ERHOpenAI.lean` restates the Artin (via Hooley) and Green #93 (via Breuillard–Varjú) bridges with OpenAI's
`OAI.NumberTheory.ERH.extended_riemann_hypothesis` as input. Its definitions are word for word formal-conjectures'
`ERH.ExtendedRiemannHypothesis`. `OAIERH.lean` discharges that input with OpenAI's theorem: `ArtinPrimitiveRootsConjecture.hooleyHypothesis a` (GRH for every Kummer field ℚ(ζ_k, a^{1/k})) holds unconditionally for every integer a. OpenAI's ERH closure (1,414 modules together with abc) compiled here in 34 minutes; `riemannHypothesis`, `generalized_riemann_hypothesis` and `extended_riemann_hypothesis` all have axioms `[propext, Classical.choice, Quot.sound]`. Hooley's and
Breuillard–Varjú's theorems remain explicit hypotheses, as before; they are not formalized.

## Verification

- OpenAI's modules were compiled independently here: Lean `v4.34.1`, Mathlib `d13f23b7`. The *abc* closure is 585 modules,
  about 117,000 lines, and needs only Mathlib. All files in the closure were scanned: no `sorry`, no `axiom`, no
  `native_decide`, `implemented_by` or `extern`. The theorem statements in `OAI/NumberTheory/ABC/Main.lean` match OpenAI's
  Comparator challenge file `ClassicalABC.lean`. The official `comparator` tool was not run.
- OpenAI's explicit constant (`Effective.cutoff`) is a tower of exponentials, so no computer search can use it.
  These results are qualitative.
- Nothing here has been refereed. OpenAI's proofs have not been checked by human mathematicians; the Lean check
  covers the formal statements only.

## Build

```sh
cd lean/openai_unconditional
scripts/fetch_oai.sh          # copies the needed openai/math modules (Apache-2.0)
lake exe cache get
lake build MarkPort.Unconditional373 MarkPort.Unconditional935 MarkPort.UnconditionalFermatCatalan MarkPort.UnconditionalPillai \
  MarkPort.UnconditionalWeakHall MarkPort.UnconditionalNonWieferich MarkPort.UnconditionalBrocard \
  MarkPort.UnconditionalErdos977
```

Mark Vladimir Prizmic, with the assistance of Claude (Anthropic).

Archived: Zenodo DOI [10.5281/zenodo.25134529](https://doi.org/10.5281/zenodo.25134529) (GitHub release `snapshot-2026-12-13`, commit 8e198ea, 12 Dec 2026 19:19 UTC).
