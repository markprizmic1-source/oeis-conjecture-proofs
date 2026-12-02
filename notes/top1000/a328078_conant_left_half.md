# A328078 / A328079: the left half of the Conant gasket is the previous generation

**Sequences.**
- A328078 counts the regions after n generations of Jim Conant's basket-weave dissection of a square ("Conant gasket").
- A328079 is its first-difference sequence; it is rank 7 in the December 2026 ranking.

**Conjectures in the entries.**
1. A328078, comment: "The left half of the dissection at generation n is essentially the same as the whole of the dissection at generation n−1": rotate it counterclockwise by 90°, reflect it, and compress.
2. A328078 and A328079: Barker's rational generating functions, with denominator (1 − x)(1 + x²)(1 − 2x²)(1 − x − 2x² + 2x³ − 4x⁴ + 4x⁶ − 4x⁷).

**Status.** **Partial.**
- Conjecture 1 is proved below.
- As a consequence, A328079(n) is the number of regions in the right half [1/2, 1] × [0, 1] at generation n + 1.
- Conjecture 2 (the g.f.) remains open here.

## Setting

**The rule.**
- Generation 2j − 1 draws the vertical lines at x = odd/2^j, each from the bottom edge upward.
- Generation 2j draws the horizontal lines at y = odd/2^j, each from the left edge rightward.

Each new line meets the existing perpendicular segments that cover it, say at h points. It draws the pieces between consecutive meeting points (with the edges of the square at the ends) alternately: draw, skip, draw, …. So it consists of ⌊h/2⌋ + 1 segments.

**Counting regions.**
- A new line never passes through an endpoint of an old segment. Old endpoints sit at coarser dyadic coordinates.
- So each new segment is a chord of a single region and splits it in two.
- Hence A328078(n) = 1 + (number of segments drawn in generations 1..n). `check_a328078_lefthalf.py` reproduces the entry's data with this count.

## Proof of Conjecture 1

**The map.** Let φ(x, y) = (y/2, x). It maps the unit square onto the left half [0, 1/2] × [0, 1].
- It sends the bottom, top, left and right edges of the square to the left edge, the right edge (the full line x = 1/2 drawn in generation 1), the bottom edge and the top edge of the half, respectively.
- It sends vertical lines drawn upward from the bottom to horizontal lines drawn rightward from the left edge, and vice versa.
- The vertical line x = odd/2^j (generation 2j − 1) goes to the horizontal line y = odd/2^j (generation 2j).
- The horizontal line y = odd/2^j (generation 2j) goes to the vertical line x = odd/2^{j+1} (generation 2j + 1).

So φ shifts generations by exactly one.

**The left half evolves on its own.** From generation 2 on, the part of every line inside the left half depends only on what is already drawn in the left half:
- A vertical line with x < 1/2 lies entirely in the left half.
- A horizontal line starts at x = 0, and its pattern on [0, 1/2] is fixed by the vertical segments it meets there. It always stops at the full line x = 1/2.
- What happens to the right of x = 1/2 never feeds back into the left half.

These are exactly the rules of the whole square, transported by φ, with x = 1/2 playing the role of the right edge.

**Conclusion.** By induction on n ≥ 1, the left half at generation n equals φ(whole dissection at generation n − 1). Generation 1 is the empty left half and the empty generation-0 square. ∎

**Consequence.** The line x = 1/2 is drawn in full, so no region crosses it. Therefore A328078(n) = A328078(n − 1) + R(n), where R(n) is the number of regions in the right half at generation n. In other words, A328079(n) = R(n + 1).

**A remark for the g.f.** Write V_x(y) ∈ {0, 1} for "the vertical line at x is drawn at height y" and H_y(x) similarly. The rule is linear over GF(2):

- V_x(y) = 1 + Σ H_{y'}(x), summed over y' < y with level(y') < level(x);
- H_y(x) = 1 + Σ V_{x'}(y), summed over x' < x with level(x') ≤ level(y).

Here level(t) is the j with t = odd/2^j. A line has an odd number of crossings exactly when it is not drawn next to the far edge. So A328078(n) = 1 + (#lines) + (#crossings − #odd lines)/2. This suggests a proof of Barker's g.f. through 2-dimensional automatic sequences, which we did not complete.

## Check

`scripts/top1000/check_a328078_lefthalf.py` (with `conant_sim.py`) checks two things on the exact dyadic grid:
- the image of the generation-(n−1) square under φ equals the left half of generation n, for 2 ≤ n ≤ 18;
- the region counts match A328078 for n ≤ 18.
