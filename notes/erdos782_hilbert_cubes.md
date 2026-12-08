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

## Version 2 (2026-12-08, strengthened)
- Covers every presentation (repeated generators allowed; BEU26 remark that dimension depends on the presentation).
- Explicit conditional bounds: d ≤ max(B(2)/4+1, 2) in general (factor 4 from (±x, ±y) plus the two rational points at infinity); d ≤ max(log₂ B(2), 2) when the 2^d sums are distinct.
- (i)⇒(ii) now cited as a theorem of Brown–Erdős–Freedman (AP ⇒ QP ⇒ CP ⇒ C ⇒ DW; Zbl 0699.10069).
- Lean: `lean/erdos782/Erdos782.lean`, theorem `Erdos782.cube_dim_le` (no sorry; axioms propext, Classical.choice, Quot.sound). Hypotheses: uniform bound hB, Fermat's four-squares theorem hFermat.
- Added AABL12, DiEl15, CMY26; quasi-progression computation `scripts/dec2026/erdos782_quasiprog.py` (not used in the proof).

## Published
- Zenodo v2: doi:10.5281/zenodo.24976397 (concept doi:10.5281/zenodo.24976396), published 2026-12-08 14:09:16 UTC; file md5 d22c94d900c638492ff6b920dcbaeaa3.

## Version 3 (2026-12-08): route through ranks
- Lemma: Jac(C_{a1,a2}) ~ E1 × E2 over Q (Kani–Rosen; involutions (x,y)↦(−x,±y)), E1: Y²=(U+a1)(U+a2)(U+a1+a2), E2: W²=U(U+a1)(U+a2)(U+a1+a2); checked numerically a_p(C)=a_p(E1)+a_p(E2), p<400.
- Theorem (unconditional, via Dimitrov–Gao–Habegger + Kühne): d ≤ c^{1+ρ}/4 + 1, ρ = rk E1 + rk E2 for any pair b_i<b_j; 2^d ≤ c^{1+ρ} for distinct elements.
- Corollary: if all but finitely many elliptic curves over Q with full 2-torsion have rank ≤ R (PPVW heuristic predicts R=21), then #782 is answered no in both parts — independent of Lang.
- Remark: no reduction of Lang to bounded dimension found (twist direction; variety of d-cubes is a CI of 2^d−d−1 quadrics in P^{2^d−1}, K = O(2^d−2d−2), general type for d ≥ 4 if singularities mild).
- Zenodo v3: doi:10.5281/zenodo.24977247, published 2026-12-08 14:30:37 UTC; md5 5ac8a61e05e012b1e0190921f55bd490.

## Version 4 (2026-12-08): Alpöge's UniformMordellCount suffices directly
- Alpöge's `statements_only/UniformMordellCount.lean` (sha256 9bc7b753…1166): every smooth proper geometrically integral curve of genus g ≥ 2 over a number field F has #C(F) ≤ G(g + [F:Q]), G = degreeBound (explicit).
- New Corollary: under that single statement, d ≤ max(G(3)/4+1, 2), and both parts of #782 are no — no Lang/CHM needed, explicit bound.
- Zenodo v4: doi:10.5281/zenodo.24978217, published 2026-12-08 14:49:50 UTC; md5 a3282fb83d69e56567cca626b27f096b.
- Zenodo v5 (after independent review): doi:10.5281/zenodo.24979505, published 2026-12-08 15:33:21 UTC; md5 08e15cf58f80c8b0d42afa00e1665d87.
