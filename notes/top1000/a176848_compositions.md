# A176848 — Barker's conjectural g.f.: proved

**Status:** proved, using the standard composition g.f.
**Check:** `scripts/top1000/check_batch3.py` (40 terms from the recurrence).

**Claim (C. Barker, May 15 2013).** The g.f. is (x-1)^2 (x^2+x+1)/(x^4 - 2x^3 - x + 1).

**Proof.** Compositions in which a part j comes in c_j kinds have g.f. 1/(1 - Sum_j c_j x^j). Here c_j = floor(j/3), so

    Sum_j floor(j/3) x^j = x^3/((1-x)(1-x^3)).

The g.f. is therefore (1-x)(1-x^3)/((1-x)(1-x^3) - x^3). The numerator is (1-x)^2(1+x+x^2), and the denominator is 1 - x - 2x^3 + x^4. QED.
