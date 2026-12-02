# A286050 and A286051: 2n − a(n) ∈ {0,1} for the {110→1}-transform of Thue–Morse

**Bonus item.** These are unranked companion entries.

**Status:** independent re-derivation; not counted as new. All 2 items here (A286050, A286051) already have complete Lean proofs or disproofs in the Open Math Agents repository.

**Prior art (Open Math Agents).** The Open Math Agents repository (github.com/open-math-agents; snapshot of 2 Dec 2026, 08:48 UTC, before this run started) contains complete Lean proofs or disproofs for A286050, A286051, in `proofs/oeis-aNNNNNN.lean` (`OMA.solution` or `OMA.disproof`). Those proofs predate this run. I missed them in my first prior-art check, which searched the proof filenames case-sensitively. The arguments and computations below are independent and agree with them.


**Credit.** Dekking proved the {011→1} analogue (A286047, A286048) in 2022. He used the reformulation used here: the transformed word is a concatenation of the 2-blocks 01 and 10. Here that property follows from a short direct argument.

Script: `scripts/top1000/check_a286050.py`. It regenerates A286049, A286050 and A286051 from the definition, checks the block description below on 2²¹ letters of x, and checks the inequality for about 7·10⁵ terms.

## Statement

Let x = A010060 be the Thue–Morse word, and let y = A286049 be its {110→1}-transform, i.e. every occurrence of 110 in x is replaced by 1. The word 110 has no border, so occurrences cannot overlap and the transform is well defined.

- A286050 lists the positions of 0 in y.
- A286051 lists the positions of 1 in y.

Kimberling conjectured that 2n − a(n) ∈ {0,1} for both.

## Proof

1. **x is a concatenation of aligned 2-blocks 01 and 10.** This holds because x = σ(x) with σ: 0→01, 1→10.
2. **Every occurrence of 110 starts inside a block.** An occurrence cannot start at a block boundary, because 11 is not a block. So it starts at the second letter of a block. That block ends in 1, so it is 01. The next block is then 10. Every occurrence therefore has the form 0[1 10], spanning a block pair (01)(10).
3. **The transform maps blocks to blocks.** Replacing 110 by 1 turns the block pair (01)(10) = 0110 into 01, which is again one block. Distinct pairs are disjoint, since a pair starts with 01 and ends with 10. All other blocks are left unchanged. So y is again a concatenation of aligned blocks 01 and 10.
4. **Conclusion.** Every block of y contains exactly one 0 and exactly one 1. So the n-th 0 and the n-th 1 of y both lie in block n, i.e. in positions 2n − 1 and 2n. Hence 2n − a(n) ∈ {0,1} for both sequences. ∎

The same argument shows that y is the image of the block sequence of x under the block-level rule (01)(10) → (01). The script compares this description with the direct transform.
