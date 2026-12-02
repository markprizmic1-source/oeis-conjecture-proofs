# A209863: from a(2) on, the number of fixed points of A209861 per binary block is even

**Status:** Proved. This is a short corollary of A209860, whose conjecture is proved in Lean in the OMA corpus (Open Math Agents). The A209863 comment ("If true, then all the terms from a(2) onward are even") is therefore settled.

Script: `scripts/top1000/check_a209863_a319687_a307107.py`.

## Statement

a(n) is the number of fixed points of the permutation A209861 in the block [2^(n−1), 2^n − 1].

The comment says: if the conjecture of A209860 holds (the fixed-point set is closed under A054429), then a(n) is even for n ≥ 2.

## Proof

1. **The hypothesis is a theorem.** OMA's Lean files `oeis-a209860.lean`, `oeis-a209861.lean` and `oeis-a209862.lean` (no `sorry`) prove that A209861 commutes with A054429. The idea of their proof is as follows.
   - The tree code A209642(n) of a block element is 1^w followed by a tail, where w is the Hamming weight of n.
   - Codes of equal weight compare by the reverse order of the input bits.
   - Complementing the bits below the leading 1, which is what A054429 does, therefore reverses the rank inside a block.

   Hence f is a fixed point of A209861 if and only if A054429(f) is.

2. **Pairing.** On the block [2^(m−1), 2^m − 1], A054429 is x ↦ 3·2^(m−1) − 1 − x. A fixed point would need 2x = 3·2^(m−1) − 1, which is odd when m ≥ 2, so there is none. So A054429 is a fixed-point-free involution on the set of fixed points of A209861 in each block with m ≥ 2. That set therefore has even size. ∎

## Checks

- The script recomputes A209861 as the rank of A209642(n) for n < 2^16 and the commutation with A054429.
- It recovers the data a(0..16) = 1, 1, 2, 4, 6, 6, 6, 8, 8, 8, 12, 8, 10, 8, 10, 6, 6.
- It confirms the pairing.

The same tree-code formula also proves G. Wiseman's empirical description in A209862: block m lists the numbers by the size of their set of lower 1-bits, then lexicographically.
