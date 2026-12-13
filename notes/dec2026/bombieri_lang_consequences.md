# Consequences of the claimed proof of Bombieri–Lang (December 2026)

Mark Vladimir Prizmic, 13 December 2026. This is a survey note. Nothing here is new mathematics.

## Status of the input

L. Alpöge announced on 7 December 2026 proofs of Vojta's conjecture and, with it, of the Bombieri–Lang conjecture. The Lean development behind the announcement was released by OpenAI on 12 December 2026 in [openai/math](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1), commit `0a7d702ba75db81ba09de7600adeefcd637588c1`, with the preprint "Vojta's conjecture and strong Bombieri–Lang", 11 December 2026. None of it is refereed. OpenAI's release notes say the proof checkers were not run while preparing the update.

The release contains two statements of the kind needed below.

- **Strong Bombieri–Lang.** [`lean/OAI/NumberTheory/Vojta/Statements.lean`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Vojta/Statements.lean), `StrongBombieriLang`. Let X be projective and geometrically integral over a field K that is finitely generated over ℚ, and let the pair (X, D) be of log general type. Then for every finitely generated extension K′ of K, only finitely many K′-points lie outside E. Here E is the union of the positive-dimensional subvarieties that are not of general type. Part (ii) is the analogous statement for integral points over finitely generated ℤ-algebras.
- **Lang's geometric conjecture.** [`lean/OAI/NumberTheory/Vojta/Comparison/Projective.lean`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Vojta/Comparison/Projective.lean), `moreFacts`. It proves that E is closed and that `E π D ≠ Set.univ`, that is, E is a proper closed subset.

Together these give **weak Bombieri–Lang in every dimension over every field finitely generated over ℚ**: rational points on a variety of general type are not Zariski dense.

**Caveat on definitions.** "General type", "big" and E are OpenAI's own Lean definitions. Their agreement with the standard notions should be read before anyone relies on the statements below.

## Results proved assuming Bombieri–Lang

If the claim is correct, each of these becomes unconditional, because each was proved from exactly the hypothesis listed.

| Result | Reference | Hypothesis used |
|---|---|---|
| **Uniform boundedness.** For each number field K and g ≥ 2 there is B(g, K) such that every curve of genus g over K has at most B(g, K) rational points. | L. Caporaso, J. Harris, B. Mazur, *Uniformity of rational points*, J. Amer. Math. Soc. 10 (1997) 1–35, doi:10.1090/S0894-0347-97-00195-1. The argument was corrected in *Uniformity of rational points: an up-date and corrections*, Tunis. J. Math. 4 (2022) 183–201, doi:10.2140/tunis.2022.4.183. | Lang's conjecture for varieties of general type over K; the 2022 correction discusses which form is used. |
| **Uniform boundedness over fields of bounded degree.** B(g, d) works for every number field of degree d. | P. L. Pacelli, *Uniform boundedness for rational points*, arXiv:alg-geom/9601004 (1996). Extends D. Abramovich, C. R. Acad. Sci. Paris 321 (1995) 755–758. | Lang's conjecture. |
| **Uniformity on varieties of general type.** Requires the fibered power conjecture as well as Lang. | D. Abramovich, J. F. Voloch, *Lang's conjectures, fibered powers, and uniformity*, New York J. Math. 2 (1996) 20–34. | Lang's conjecture **plus** the fibered power conjecture (CHM Conjecture H). This one is not unconditional yet. |
| **Serre's uniformity question.** For each d there is P(d) such that for every non-CM elliptic curve E over a number field of degree ≤ d and every prime p > P(d), the mod-p image contains SL₂(𝔽_p). | G. C. Ţurcaş, *On Serre's uniformity question and the Bombieri–Lang conjecture*, arXiv:2612.13015 (8–9 Dec 2026). The paper already cites Alpöge's announcement. | Weak Bombieri–Lang. |
| **Polynomial injection ℚ × ℚ → ℚ** (Harvey Friedman's question). | B. Poonen, *Multivariable polynomial injections on rational numbers*, Acta Arith. 145 (2010) 123–127, doi:10.4064/aa145-2-2. | Bombieri–Lang for surfaces over the number field. The polynomial is Poonen's, not Zagier's x⁷ + 3y⁷. |
| **No polynomial bijection ℚ × ℚ → ℚ.** | G. Bresciani, *A higher dimensional Hilbert irreducibility theorem*, Amer. J. Math., arXiv:2101.01090. Completes a strategy of T. Tao (blog, 8 June 2019). | Weak Bombieri–Lang in every dimension over fields finitely generated over ℚ. This is exactly the scope of OpenAI's statement. |
| **Erdős–Ulam problem (Erdős Problem 212).** There is no dense set in the plane with all pairwise distances rational. | J. Shaffaf, 2018; T. Tao, blog, 2014; K. Ascher, L. Braune, A. Turchet, *The Erdős–Ulam problem, Lang's conjecture, and uniformity*, arXiv:1901.02616 (adds uniformity). | Bombieri–Lang for surfaces, or Lang's conjecture for the uniform version. Formal Conjectures reference PR: google-deepmind/formal-conjectures#10393. |
| **Büchi's n-squares problem.** | P. Vojta, *Diagonal quadratic forms and Hilbert's tenth problem*, Contemp. Math. 270 (2000) 261–274. | Weak Bombieri–Lang for surfaces. **Note:** S. Y. Xiao, arXiv:2412.16740 (v3, June 2025), claims an unconditional proof, so this one may already be settled independently. |
| **Rational points on X₀⁵ + X₁⁵ + X₂⁵ + X₃⁵ = 0** and on X₀ᵈ + X₁ᵈ = X₂ᵈ + X₃ᵈ for d ≥ 6 are not Zariski dense. | MathOverflow question 484861; formal-conjectures PR #9916 (open); general hypersurface version in PR #5314 (open). | These are special cases of weak Bombieri–Lang. |

## What is not covered

- **Zagier's x⁷ + 3y⁷.** Strong Bombieri–Lang shows only that the surface x⁷ + 3y⁷ = z⁷ + 3w⁷ has finitely many rational points off its exceptional curves. Proving that this particular polynomial is injective needs those finitely many points to be found, and nothing here makes the bound effective.
- **Results that need effective bounds.** OpenAI's effective abc constant is a 5-fold tower, so it decides no finite search.

## Suggested use

These are transfers. The work belongs to the papers above, and the input is unrefereed. The honest wording for any public record (Formal Conjectures, OEIS, Wikipedia) is:

> "follows from [paper] together with the Bombieri–Lang conjecture, whose proof was announced by Alpöge (7 Dec 2026) and released with a Lean formalization by OpenAI (preprint, 11 Dec 2026, not yet refereed)."

Formal Conjectures will not change a status on this basis until there is a Palomar entry or the papers are accepted. See the maintainer's comments on #10390 and #10393.
