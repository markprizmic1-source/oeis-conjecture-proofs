# Erdős Problem #212 (Erdős–Ulam): no dense rational-distance set, from Alpöge's Bombieri–Lang

Mark Vladimir Prizmic, 8 Dec 2026

> **Superseded** by the paper [`paper/erdos212_erdos_ulam.pdf`](../paper/erdos212_erdos_ulam.pdf) (revised after three independent reviews). Kept unchanged otherwise as the first public record.
>
> **Status.** This note derives a negative answer to [Erdős #212](https://www.erdosproblems.com/212) from the Bombieri–Lang conjecture for surfaces. On 7–8 Dec 2026 Levent Alpöge announced that he and a colleague have proved it, as part of Vojta's conjecture. He released Lean statement files only; the proofs are announced as coming soon. The argument below becomes unconditional once that proof is out. Until then it is a theorem conditional on Bombieri–Lang, and it rests on that announcement.
>
> **Priority.** The deduction is not ours. "Bombieri–Lang implies no" is due to Tao (blog, 20 Dec 2014; short proof by S. Kovács, 2018) and, independently, Shaffaf (Discrete Comput. Geom. 60 (2018) 283–293). The step from "finite union of curves" to "not dense" uses Solymosi–de Zeeuw (Discrete Comput. Geom. 43 (2010) 393–401). This note only records that Alpöge's announced theorem supplies the hypothesis, and writes the chain out in full.

## The problem

Erdős #212, asked by Ulam in 1945: is there a dense subset of ℝ² in which every pairwise distance is rational? Erdős expected the answer to be no.

## Result

**Theorem** (from Bombieri–Lang for surfaces, announced as proved by Alpöge, Dec 2026). No subset of ℝ² that is dense in the Euclidean topology has all of its pairwise distances rational. So the answer to Erdős #212 is **no**.

## Proof

Let S ⊂ ℝ² be a rational-distance set, meaning that every pairwise distance in S is rational.

1. **Shaffaf; Tao.** If the Bombieri–Lang conjecture holds for surfaces, then S lies in a finite union of real algebraic curves C₁ ∪ … ∪ C_k. The surfaces involved are the "distance surfaces": the points at rational distance from a few fixed points of S. They are of general type, so by Bombieri–Lang their rational points are not Zariski dense.
2. **Solymosi–de Zeeuw.** An irreducible real algebraic curve that is neither a line nor a circle contains only finitely many points of a rational-distance set.
3. By step 2, each component C_i that is not a line or a circle meets S in finitely many points. So S ⊂ L₁ ∪ … ∪ L_a ∪ Γ₁ ∪ … ∪ Γ_b ∪ F, with lines L_j, circles Γ_j and a finite set F.
4. The right side is closed, and as a finite union of lines, circles and points it has empty interior. So its complement is a non-empty open set that contains no point of S. Hence S is not dense in ℝ². ∎

**Second route, through abc.** Pasten (*Definability of Frobenius orbits and a result on rational distance sets*, Monatsh. Math., 2017) proved that the abc conjecture also implies a negative answer. Alpöge's 7 Dec announcement includes abc, and his `AbcInequalityRationals` statement file is public. Before using this route, check which form of abc Pasten needs: over ℚ, or over number fields.

## What to check when the proofs are released

- That Alpöge's Bombieri–Lang (or Vojta) statement covers surfaces of general type over the number fields used in Shaffaf's and Tao's argument.
- Formal version: state Shaffaf's or Tao's reduction against Alpöge's Lean statement, and match the result with the problem's formalization in google-deepmind/formal-conjectures, if one exists.
