# Short proofs: A285972 (Mathar's conjecture) and A308187 (Irvine's conjecture); partial results for A284388 and A284391

**Bonus item.** These are unranked companion entries.

**Status:** independent re-derivation; not counted as new. All 4 items here (A284388, A284391, A285972, A308187) already have complete Lean proofs or disproofs in the Open Math Agents repository.

**Prior art (Open Math Agents).** The Open Math Agents repository (github.com/open-math-agents; snapshot of 2 Dec 2026, 08:48 UTC, before this run started) contains complete Lean proofs or disproofs for A284388, A284391, A285972, A308187, in `proofs/oeis-aNNNNNN.lean` (`OMA.solution` or `OMA.disproof`). Those proofs predate this run. I missed them in my first prior-art check, which searched the proof filenames case-sensitively. The arguments and computations below are independent and agree with them.


- A285972: proved.
- A308187: proved.
- A284388 and A284391: partial. The frequency conjecture is proved; the other conjectures in these entries remain open.

Script: `scripts/top1000/check_a285972_a308187.py`. It regenerates every word from its definition and checks the identities on 7·10⁵ letters.

## A285972: a(n) = A285960(n−1)

A285972 is the {10→1}-transform of the Thue–Morse word x, and A285960 is its {01→1}-transform. The words 01 and 10 have no border, so every occurrence is replaced.

- Every 0-run of x is followed by a 1. So {01→1} deletes the last 0 of every 0-run.
- Every 0-run except the initial one is preceded by a 1. So {10→1} deletes the first 0 of every 0-run except the initial one.

Deleting the first or the last 0 of a run gives the same word. So the two transforms agree everywhere except on the initial run "0", where x starts 011…. That run survives {10→1} and disappears under {01→1}.

Hence A285972 = 0, A285960(1), A285960(2), …, i.e. a(n) = A285960(n−1) for n ≥ 2. ∎

## A308187: characteristic function of A055938

The word is the fixed point of σ: a→aab, b→b, written with a = 0 and b = 1.

Let W_k = σ^k(a). Then W_k = W_{k−1} W_{k−1} b, and |W_k| = 2^{k+1} − 1.

**Claim:** with 0-indexed positions, the a's of W_k sit exactly at 2m − s₂(m) for 0 ≤ m < 2^k, where s₂(m) is the binary digit sum.

**Proof by induction.** For m = 2^{k−1} + m′ with 0 ≤ m′ < 2^{k−1}:

  2m − s₂(m) = (2^k − 1) + (2m′ − s₂(m′)) = |W_{k−1}| + (2m′ − s₂(m′)),

which is the position of an a in the second copy of W_{k−1}. The first copy is covered by the induction hypothesis.

Since 2m − s₂(m) = A005187(m), the a-positions are exactly A005187 and the b-positions are its complement, A055938. Hence, with the entry's offset 1, a(n) = 1 if and only if n − 1 ∈ A055938. The conjecture holds with this indexing. ∎

## A284388 and A284391: limiting frequency of 0's is 1/2 (partial)

Both words are fixed points of σ², where σ: 0→1, 1→001. The incidence matrix of σ is [[0,2],[1,1]]. It is primitive, with eigenvalues 2 and −1 and Perron vector (1,1). So both letters have frequency 1/2 in both limiting words (Perron–Frobenius). ∎

The run-length and self-similarity conjectures in these entries, by G. Beck and others, are not addressed here.
