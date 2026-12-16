# A186705: 25 points in the plane have at most 72 unit distances (conditional)

**Status: conditional, not refereed.** If the intermediate coverage of two published distributed searches holds (stated exactly below), then the largest number of unit-distance pairs among 25 points in the plane is **72**, so A186705(25) = 72. The OEIS entry currently lists terms only through a(21). The best upper bound in the literature is 78 (Alexeev, Mixon and Parshall, arXiv:2412.11914).

- Write-up: [A186705-25-conditional-proof.pdf](A186705-25-conditional-proof.pdf) (8 pages; the same text is in [package/Unit25.md](package/Unit25.md), [package/Reduction.md](package/Reduction.md) and [package/Rim.md](package/Rim.md)).
- Archived on Zenodo: https://doi.org/10.5281/zenodo.25303514 (repository snapshot of 17 December 2026).
- Checker, graph data and logs: [package/](package/). Run `node Unit25.cjs` in that folder with Node.js 18 or later. It needs no other software and takes about 20 seconds.

## The result

**Lower bound (known).** Let ω = (1+i√3)/2, v = (5+i√11)/6 and X = {0, 1, 2, ω, 1+ω}. The 25 points X + vX have 72 unit-distance pairs. This construction goes back to C. Schade (1993).

**Upper bound (new, conditional).** The argument has three parts.

1. The two distributed searches report how many graph classes survive their filters at three intermediate levels: 159 classes on 21 vertices, 892 on 22 and 31 on 23. The checker rebuilds all three lists and confirms that they are complete under those counts.
2. Exact extension tests on these lists give u(22) ≤ 60, u(23) ≤ 64 and u(24) ≤ 68 again, and then show that a 25-point set with 73 unit distances cannot have two adjacent degree-5 points.
3. A geometric lemma (pages 6 to 8) shows that any 73-edge example must contain a specific 3-point configuration. Deleting it leaves one of the 779 listed 22-point classes. None of the 209,448 candidate ways of putting the configuration back passes the linear test.

## What it depends on

1. The values of u(n) for n ≤ 21 and the five extremal 21-point graphs in Alexeev–Mixon–Parshall.
2. The soundness of the 398 forbidden graphs of the Artificial Wasteland project ([artwaste.land](https://artwaste.land/strata/every-edge-but-one/), [github.com/artwasteland/Maths](https://github.com/artwasteland/Maths)).
3. **The main assumption:** the 23-point and 24-point distributed searches of the same project, which established u(23) = 64 and u(24) = 68, cover every class at the intermediate levels above. Correct final answers for 23 and 24 points would **not** be enough on their own. We did not rerun those searches or compare our lists with their worker records.

## Review (17 December 2026)

- **Reproduced.** All 13 SHA-256 checksums match. `node Unit25.cjs` (Node 22) gives output identical to `Unit25.log` apart from CPU time, with 0 survivors at every stage. `node Rim.cjs` matches `rim.log`. See [rerun-2026-12-17-Unit25.log](rerun-2026-12-17-Unit25.log) and [rerun-2026-12-17-Rim.log](rerun-2026-12-17-Rim.log).
- **Construction.** Recounted separately: 25 distinct points with exactly 72 unit pairs.
- **Hand-checked the counting step** (page 7, 5 ≤ k ≤ 14). H ≥ 5k − m holds because the low points are independent and each middle point meets at most one low point. The Cauchy–Schwarz step and the bound Σ dᵢ(dᵢ−1) ≤ 2h(h−1) are correct. The quadratic has leading coefficient 1 − 2k < 0, so it is concave. The endpoint identity (7t+6)(6t+1) − 2t(t+5)(t+1) = 6 + 33t + (30−2t)t² checks out.
- **Not independently checked.** The geometric lemma on pages 6 and 8 (diamonds, the wheel, the four-low colouring argument) was read but not redone line by line. The second implementation mentioned on page 8 is not in the package.
- **Prior art (17 Dec 2026).** OEIS A186705 gives terms through a(21). The Artificial Wasteland site has u(22) = 60, u(23) = 64 and u(24) = 68, but no result for 25 points. The unit-distance-25 page at leapsinbounds.org gives 72 ≤ u(25) ≤ 78. We found no earlier claim of u(25) = 72.

## Credit

The argument and the checker were produced by OpenAI Codex (GPT) at Mark Prizmic's request. This review was done with Claude (Anthropic). The upper bound relies heavily on the Artificial Wasteland searches and data, and on Alexeev, Mixon and Parshall. Nothing here has been refereed.
