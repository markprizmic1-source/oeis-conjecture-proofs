# Erdős Problem #782: both parts answered "no" under Lang's conjecture, so settled once Alpöge's announced Vojta theorem is verified

Mark Vladimir Prizmic, 8 December 2026. Paper: [`paper/erdos782_hilbert_cubes.pdf`](../paper/erdos782_hilbert_cubes.pdf).

**Problem** (Brown–Erdős–Freedman; erdosproblems.com/782):
- (i) Do the squares contain arbitrarily long quasi-progressions of bounded diameter?
- (ii) Do they contain arbitrarily large Hilbert cubes a₀+{0,b₁}+⋯+{0,b_d}?

The site records that (i) yes ⇒ (ii) yes, and that the answer to (ii) is no under Bombieri–Lang (Cilleruelo–Granville).

**Result.** Assume Lang's conjecture for varieties of general type over ℚ, in all dimensions.
1. The squares contain no Hilbert cube of dimension greater than B(2)+1, where B(2) is the Caporaso–Harris–Mazur uniform bound for genus-2 curves over ℚ.
2. Hence (ii) is no, and therefore (i) is no as well.

**Proof sketch** (full details in the paper):
1. Normalize so that all bᵢ > 0.
2. If all bᵢ are equal, the cube is an arithmetic progression of squares, so d ≤ 2 (Fermat).
3. Otherwise take b₁ < b₂. Each s in a₀+{0,b₃}+⋯+{0,b_d} (at least d−1 distinct values) gives an integer point (√s, y) on y² = (x²+b₁)(x²+b₂)(x²+b₁+b₂).
4. That curve has genus 2, since the six roots are distinct.
5. By uniformity, d−1 ≤ B(2).

**Status.** Conditional. Alpöge announced Vojta's conjecture, including Bombieri–Lang, on 7–8 Dec 2026, with statement files only. Uniformity needs Lang in **all** dimensions, so check that his statement covers that.

**Credit.** The cube argument is Cilleruelo–Granville's, the (i)⇒(ii) reduction is Brown–Erdős–Freedman's, uniformity is Caporaso–Harris–Mazur's, and the input is Alpöge's. Claimed here: the complete write-up including the degenerate case, and the observation that **both** parts of #782 fall.
