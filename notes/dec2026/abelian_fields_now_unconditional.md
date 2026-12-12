# Classifications of abelian fields that are now unconditional

Mark Vladimir Prizmic, 13 December 2026.

**Observation.** If K is an abelian number field, its Dedekind zeta function is a product of Dirichlet L-functions: ζ_K(s) = ∏_χ L(s, χ*), over the primitive characters χ* attached to K. So GRH for all Dirichlet L-functions, proved in Lean by Levent Alpöge (20 Nov 2026) and certified by the Lean FRO and the Mathlib Initiative (21 Nov 2026; Lean statement `DirichletLZerosOnLine`, all `DirichletCharacter ℂ N`), implies GRH for ζ_K for every abelian K, and in particular rules out Siegel zeros of quadratic characters. Any result proved "assuming GRH" (or ERH, or "no Siegel zeros") whose only analytic input is GRH for Dirichlet L-functions or for Dedekind zeta functions of abelian fields is therefore unconditional. Nothing here uses OpenAI's December 2026 preprints.

Each item below states what the paper assumes and why the certified result covers it. Check the paper's exact hypothesis before citing any item as unconditional; the reasons given are ours.

## 1. Norm-Euclidean cyclic fields of prime degree (Lezowski–McGown)

P. Lezowski and K. J. McGown, *The Euclidean algorithm in quintic and septic cyclic fields*, Math. Comp. 86 (2017), 2535–2549, arXiv:1601.03433. Assuming GRH they prove:
- a cyclic field of degree 5 is norm-Euclidean iff Δ = 11⁴, 31⁴, 41⁴;
- a cyclic field of degree 7 is norm-Euclidean iff Δ = 29⁶, 43⁶;
- there are no norm-Euclidean cyclic fields of degrees 19, 31, 37, 43, 47, 59, 67, 71, 73, 79, 97;
- (Theorem 1.5) for the other prime degrees ℓ < 100 every norm-Euclidean cyclic field is in their Table 1.1.

Why it is covered: every field involved is cyclic, hence abelian. The GRH inputs are the conductor bounds of McGown (J. Théor. Nombres Bordeaux 24 (2012), "Assume the GRH for ζ_K(s)", K Galois of odd prime degree, i.e. cyclic) and Bach (Math. Comp. 55 (1990), least character non-residues), both about Dirichlet characters or ζ_K of these cyclic K. The computational parts of the paper do not depend on GRH (abstract). We have not read every lemma; the conclusion should be checked against Section 5 of the paper.

Still open after this (the "push" target): Table 1.1's candidates of degree ≥ 11 (ℓ = 11: f = 23, 67, 331; ℓ = 13: 53, 131; ℓ = 17: 137; ℓ = 23: 47, 139; ℓ = 29: 59; ℓ = 41: 83; ℓ = 53: 107; ℓ = 61: 367; ℓ = 83: 167, 499; ℓ = 89: 179). The paper says degree 11 is out of reach of its Euclidean-minimum algorithm. G. K. Bagger, *Norm-Euclideanity in cyclic fields*, arXiv:2610.30621 (Oct 2026), gives unconditional conductor bounds (≈10⁴⁴–10⁵⁰), which do not reach these.

## 2. Imaginary quadratic fields with class groups of small exponent (Elsenhans–Klüners–Nicolae)

A.-S. Elsenhans, J. Klüners, F. Nicolae, *Imaginary quadratic number fields with class groups of small exponent*, Acta Arith. 193 (2020), 217–233, arXiv:1803.02056: assuming that no Siegel zeros exist, they compute all fundamental D < 0 whose class group exponent divides 8 (and, unconditionally, all |D| ≤ 3.1·10²⁰ with exponent ≤ 8). Klüners–Komatsu cite it as giving complete lists for exponent ≤ 5 and 8 under ERH. The Siegel-zero hypothesis concerns real Dirichlet characters, so these lists are now complete. (OpenAI's preprint *Uniform exclusion of Landau–Siegel zeros*, 1 Oct 2026, would also give it, but is not needed.)

## 3. Imaginary multiquadratic fields with class group of exponent 3 and 5 (Klüners–Komatsu)

J. Klüners and T. Komatsu, arXiv:2004.03308: complete lists under ERH for every n. Multiquadratic fields are abelian, so the ERH they use is covered.

## OEIS

No OEIS entries for the exponent-3, 4, 5, 8 lists or for norm-Euclidean cyclic quintic/septic fields were found by text search (13 Dec 2026); A316743 (exponent 2) already has keyword `full`. These would be new sequences built from the published data.

## 4. First look at the open Lezowski–McGown candidates (13 Dec)

PARI (`polsubcyclo`, `bnfinit`; GRH-conditional, but these fields are abelian, so covered) for the degree-ℓ cyclic field of conductor f:

| ℓ | f | class number | residue degree of 2, 3, 5, 7, 11, 13 |
|---|---|---|---|
| 11 | 23 | 1 | all inert (11) |
| 11 | 67 | 1 | all inert (11) |
| 11 | 331 | 1 | 2 splits completely; 3, 5, 7, 11, 13 inert |
| 13 | 53 | 1 | all inert (13) |
| 13 | 131 | 1 | all inert (13) |
| 17 | 137 | 1 | all inert (17) |
| 23 | 47 | 1 | all inert (23) |
| 23 | 139 | 1 | all inert (23) |
| 29 | 59 | 1 | all inert (29) |

All have class number 1, so none is excluded for that reason; with almost every small prime inert, the usual residue-class obstruction (an element class mod a small prime missed by units and small-norm elements) does not apply, which is why they survive Lezowski–McGown's tests. Deciding them needs the Euclidean minimum (Cerri / Lezowski algorithm) in degree ≥ 11, which Lezowski–McGown describe as out of reach of their implementation. Not attempted further here.
