# Gaps in Kimberling's "2x, 3x" and "3x, 4x" sequences (A325498, A325499, A325524, A325525)

## Claims

C. Kimberling (2019) lists greedy sequences: a(n) is the least number that is not f(a(m)) or g(a(m)) for any m < n, for pairs of maps f, g (guide in A325417). For the two purely multiplicative pairs, the difference sequences carry these conjectures:

| entry | differences of | conjecture |
|---|---|---|
| A325498 | A036668 (2x, 3x) | every term is in {1, 2, 3, 4} |
| A325499 | A325424, its complement | every term is in {1, …, 7} |
| A325524 | A325431 (3x, 4x) | every term is in {1, 2, 3} |
| A325525 | A325432, its complement | every term is in {1, …, 7, 9}; 8 is missing |

**Prior work.** open-math-agents has Lean proofs of all four. Ours is an independent, uniform argument.

## Status: PROVED (independently)

**Membership depends only on the 2- and 3-adic valuations.** A036668 is the set of k with v₂(k) + v₃(k) even (the Hati numbers; its definition), and the greedy "2x, 3x" sequence is this set. A325431 is the set of k with v₃(k) + ⌊v₂(k)/2⌋ even. Indeed, multiplying by 3 or by 4 changes the parity of v₃ + ⌊v₂/2⌋. And a number with this quantity odd has v₃ ≥ 1 or v₂ ≥ 2, so it is 3x or 4x for a smaller x in the set. Both descriptions are checked against the greedy definitions to 20000.

**Exact gap sets.** A window of 12 consecutive integers contains at most one multiple of 32 and at most one multiple of 27. For every other element j of the window, v₂(j) < 5 and v₃(j) < 3, so v₂(j) and v₃(j) are fixed by the window's start modulo 864 = 32·27. For the (at most two) exceptional elements, only the parity of v₂ (respectively ⌊v₂/2⌋) and of v₃ matters, and every combination of parities occurs for some start in the residue class. Running through the 864 residues and the four parity choices therefore lists every possible pattern of members in a window, and so every gap between consecutive members:

- gaps of A036668: exactly {1, 2, 3, 4};
- gaps of A325424: exactly {1, …, 7};
- gaps of A325431: exactly {1, 2, 3};
- gaps of A325432: exactly {1, …, 7, 9}.

These are the four conjectures, and each gap value listed does occur.

## Verification

`scripts/dec2026b/kimberling_2x3x_3x4x.py` checks the two descriptions against the greedy sequences, computes the four gap sets by the residue argument, and compares them with the gaps of the actual sequences to 20000.
