# A189628: the table of fifteen (3,3) morphisms — every identification checked

**Sequence.** A189628 is the fixed point of 0 → 001, 1 → 010 (rank 94 in the December 2026 ranking).

The entry's comment tabulates the 15 morphisms 0 → u, 1 → v with u, v of length 3. For each it lists four sequences: the fixed point (from a(0) = 0), the positions of 0, the positions of 1, and the partial sums. It adds: "Some lower-numbered entries are conjectural."

**Status.** **Corrected and settled.**
- Every identification in the table holds, except one reference: in the row 0 → 001, 1 → 101, the positions of 1 are **A026232**, not A026323. (A026323 is an irregular triangle.)
- Three entries agree only after the first term of the cited sequence is dropped: A026179, A005843 and A004526 in their rows, and A026138 in the row 0 → 010, 1 → 110.

The proofs below also settle these open questions:
- Mathar's two questions in A189640: yes, the zeros are A026138 and the ones are A026232.
- Mathar's question in A189673: yes, it is A137893 shifted by one.
- Mathar's remark in A026232: yes, it is A026227 shifted left.
- A first characterization of the permutation A026166, which Dekking (JIS 23 (2020) 20.4.7) left "to the interested reader".

Positions are 1-indexed: a(0) sits at position 1. This is the convention of A189629 and the other entries. Write D1 and D2 for the sets of k ≥ 1 whose last nonzero ternary digit is 1, respectively 2. Note that A026225 = D1.

## The fixed points involved

**A080846** (0 → 010, 1 → 011). Since β(c) = 01c, the fixed point satisfies a(3j+1) = 0, a(3j+2) = 1 and a(3j+3) = a(j+1). So its zeros are at D1 (= A026225) and its ones at D2 (= A026179 without its first term 1).

**A189640** (0 → 001, 1 → 101). A189640 = 0·A080846; Dekking's proof is in A189640. So its zeros are at {1} ∪ (D1 + 1) and its ones at D2 + 1.

**A189673** (0 → 010, 1 → 110). Let σ(a) = a·10 and τ(a) = 10·a, so τ: 0 → 100, 1 → 101 is the morphism of A137893.
- For every finite word u, 10·σ(u) = τ(u)·10.
- Hence 10·σ(y) = τ(y) = y for the fixed point y = A137893.
- So σ(0y) = 0·10·σ(y) = 0y, which means A189673 = 0·A137893.

A137893 is A080846 with 0 and 1 interchanged. So A189673 has zeros at {1} ∪ (D2 + 1) and ones at D1 + 1.

**A116178** (0 → 001, 1 → 011). The morphism is c ↦ 0c1. This is exactly Stewart's choral recursion a(3n) = 0, a(3n+1) = a(n), a(3n+2) = 1, with a(0) = 0.

**A064990** (0 → 001, 1 → 110). The morphism τ′ satisfies τ′(c̄) = complement of τ′(c). Induction gives τ′^{k+1}(0) = A_k A_k B_k, which is the defining construction.

**The parity row** (0 → 010, 1 → 101) is 0101…, which is trivial.

## The permutations

All three are left-right fillings: Π(1) = 1, and value m goes to position m − h if that position is free, otherwise to m + h.

**A026136** (h = ⌊m/2⌋). Munn's proof in A026136 gives, for k ≥ 1:
- Π(3k) = 2k,
- Π(3k+2) = 6k+3, and Π(2) = 3,
- Π(3k+1) = 6k+1 if k ∈ D1, and 2k+1 if k ∈ D2.

**A026142** (h = ⌊(m+1)/2⌋). Munn's proof in A026142 gives, for k ≥ 1, Π(3k+1) = 6k+2 and Π(3k+2) = 2k+1. Also Π(3k) ∈ {6k, 2k}.

**A026166** (h = ⌊(m−1)/2⌋). This case is new. Value 2k has L = k+1 and R = 3k−1. Value 2k+1 has L = k+1 and R = 3k+1.
1. **Odd values go right.** Every odd value 2k+1 ≥ 3 goes to R = 3k+1. When 2k+1 is placed, position k+1 is already filled, either by 2k or by an earlier value.
2. **When 2k goes left.** Let E_k mean that 2k goes to L = k+1.
   - If k ≡ 2 (mod 3), position k+1 is never a right target, so E_k holds.
   - If k ≡ 0 (mod 3), position k+1 has already been taken by 2(k/3)+1, so E_k fails.
   - If k ≡ 1 (mod 3), position k+1 = 3k′−1 with k′ = (k+2)/3 is filled exactly when 2k′ went right. So E_k = E_{k′}, with E_1 true.

   By induction, E_k holds iff k = 1 or k − 1 ∈ D1.
3. **Values by position.** The values are therefore
   - Π(3k) = 6k − 2,
   - Π(3k+1) = 2k + 1,
   - Π(3k+2) = 6k + 2 if k = 0 or k ∈ D1, and 2k + 2 if k ∈ D2.

   Each position receives exactly one value, so the filling is a permutation.

## The derived sequences

**A026226** = {n : A026136(n) = A026166(n)}. Comparing position by position, the values at 3k and 3k+2 never agree (by size and parity). At 3k+1 they agree iff k ∈ D2. Hence

  A026226 = {1} ∪ {3k+1 : k ∈ D2}  ⇒  **A026227** = (A026226 + 2)/3 = {1} ∪ (D2 + 1).

**A026231** = {n : A026166(n) = A026142(n) + 1}. The only agreement is at 3k+2 with Π_166(3k+2) = 2k+2, that is, k ∈ D2. Hence

  A026231 = {3k+2 : k ∈ D2}  ⇒  **A026232** = (A026231 + 1)/3 = D2 + 1.

**A026138** (records of A026136). We have Π(n) ≤ 2n − 1, with equality exactly at n = 1, at n = 3k+2, and at n = 3k+1 with k ∈ D1. All other values are smaller than the value at the preceding position of the form 3j+2. So the records sit at {1} ∪ (D1 + 1). Dekking proves the same characterization in the paper cited above.

**A026179.** Dekking's Proposition 12 shows that its terms after the first are D2.

## Conclusion

Comparing with the fixed points above:
- A189640: zeros = A026138 and ones = A026232.
- A189673: zeros = A026227 and ones = A026138 minus its first term.
- A080846: zeros = A026225 and ones = A026179 minus its first term.

The remaining rows of the table are Kimberling's own definitions. ∎

## Check

`scripts/top1000/check_a189628.py` checks the following:
- It reproduces all four OEIS permutations' data from the filling algorithms.
- It verifies the per-position formulas for A026136, A026166 and A026142 for n < 3^10.
- It verifies the descriptions of A026226 and A026231 and the data of A026227 and A026232.
- It confirms A189640 = 0·A080846 and A189673 = 0·(complement of A080846).
- It confirms every positional identification, and the A116178 and A064990 rows.

A separate run checks all 60 table entries against the fixed points (`a189628_table.py`). Only A026323 fails, and A026232 is the correct reference.

## Suggested OEIS edits

- **A189628:** in the row 0->001, 1->101 replace A026323 by A026232. Replace "Some lower-numbered entries are conjectural" with "All identifications are correct (up to the initial term of A026179, A026138, A005843, A004526 where noted); see link."
- **A189640:** answer both questions: yes.
- **A189673:** A189673(n+1) = A137893(n), because 10·σ(u) = τ(u)·10 for σ(a) = a10 and τ(a) = 10a.
- **A026232:** a(n) = A026227(n+1).
- **A026166:** add the explicit formula a(3k) = 6k-2, a(3k+1) = 2k+1, and a(3k+2) = 6k+2 or 2k+2 according to the last nonzero ternary digit of k.
