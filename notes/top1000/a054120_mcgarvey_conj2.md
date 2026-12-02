# A054120 — McGarvey's second conjecture: proved (assuming the first, proved by R. J. Hendel in 2015)

**Status:** proved, given conjecture 1, which R. J. Hendel's comment in the entry proves.
**Check:** `scripts/top1000/check_batch5.py` (rows n <= 40 built from the definition; this independently confirms both conjectures there).

**Claim (G. McGarvey, 2007).** T(n,k) = A081577(n,k) - A081577(n-2,k-1), where A081577 is the Pascal-(1,2,1) array, read by antidiagonals, with g.f. 1/(1 - u - v - 2uv).

**Proof.** Index the triangle as a square array: S(i,j) = T(i+j, j). Conjecture 1 (Hendel) says

    S(i,j) = S(i, j-1) + 2 S(i-1, j-1) + S(i-1, j)   for i, j >= 1,

except at (i,j) = (1,1), where S(1,1) = T(2,1) = 3 instead of the value 4 that the recurrence gives. The borders are S(i,0) = S(0,j) = 1.

The Pascal-(1,2,1) array P has the same recurrence with no exception and the same borders, and (1 - u - v - 2uv) Sum P(i,j) u^i v^j = 1. For S the only extra term is the defect -uv, so

    Sum S(i,j) u^i v^j = (1 - uv)/(1 - u - v - 2uv).

This is R. J. Mathar's 2022 observation. Hence S(i,j) = P(i,j) - P(i-1,j-1). In triangle coordinates this is T(n,k) = A081577(n,k) - A081577(n-2,k-1). QED.
