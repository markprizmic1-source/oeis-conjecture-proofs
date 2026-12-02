# A094294 — Mathar's homogeneous recurrence: proved

**Status:** proved, by eliminating the inhomogeneous term.
**Check:** `scripts/top1000/check_batch6.py` (n <= 199).

**Claim (R. J. Mathar, Sep 10 2015).** (-n+3) a(n) + (n^2-2n-2) a(n-1) - (n-1)(n-2) a(n-2) = 0.

**Proof.** The definition a(n) = n a(n-1) - n + 2 gives two identities:

- n - 2 = n a(n-1) - a(n);
- n - 3 = (n-1) a(n-2) - a(n-1).

Multiply the first by n - 3 and the second by n - 2, and subtract. This gives

    -(n-3) a(n) + (n(n-3) + n - 2) a(n-1) - (n-1)(n-2) a(n-2) = 0.

Since n(n-3) + n - 2 = n^2 - 2n - 2, this is the claim. QED.
