# A325173 — Barker's formula and Spezia's e.g.f.: proved

**Status:** proved, by an elementary factorization.
**Check:** `scripts/top1000/check_batch2.py`.

**Claims.**
- a(n) = n^2 (n^2 + 2)^2 (C. Barker).
- E.g.f. exp(x) x (9 + 63x + 114x^2 + 69x^3 + 15x^4 + x^5) (S. Spezia, "conjectured ... after Colin Barker").

The terms are the squares of the form m + (m+1)^2 + (m+2)^3 with m >= 0.

**Proof.** First, m + (m+1)^2 + (m+2)^3 = m^3 + 7m^2 + 15m + 9 = (m+1)(m+3)^2.

Since m + 3 > 0, this is a perfect square iff m + 1 is a square. Writing m + 1 = n^2 with n >= 1, the value is n^2 (n^2+2)^2. The values increase with n, so a(n) = n^2 (n^2+2)^2.

For the e.g.f., n^2(n^2+2)^2 = n^6 + 4n^4 + 4n^2, and Sum_n n^r x^n/n! = e^x Sum_k S2(r,k) x^k. Collecting the Stirling numbers:
- S2(6,k) = 1, 31, 90, 65, 15, 1;
- 4 S2(4,k) = 4, 28, 24, 4;
- 4 S2(2,k) = 4, 4.

Summing by k gives the coefficients 9, 63, 114, 69, 15, 1 for k = 1, ..., 6. QED.
