# A062747 — Bala's conjectural recurrence: proved

**Status:** proved, by direct algebra on the explicit sum.
**Check:** `scripts/top1000/check_batch2.py` (recurrence for n = 2..79, and the data).

**Claim (P. Bala, Mar 25 2020).**

    n(2n+1) a(n) = (4n-3)(13n-4) a(n-1) + 6(3n-1)(3n-2) a(n-2),   a(0) = 1, a(1) = 7.

**Proof.** The entry's formula is a(n) = 2 Sum_{j=0..n} (-1)^j C3(n-j) 4^(n-j) - (-1)^n, where C3(m) = C(3m,m)/(2m+1). Put u(n) = 4^n C3(n). Then:

- a(n) + a(n-1) = 2u(n), so a(n) = 2u(n) - 2u(n-1) + a(n-2);
- u is hypergeometric: n(2n+1) u(n) = 6(3n-1)(3n-2) u(n-1).

Let L(n) be the left side minus the right side of the claim. Substituting a(n) = 2u(n) - 2u(n-1) + a(n-2) and a(n-1) = 2u(n-1) - a(n-2):

- The coefficient of a(n-2) is n(2n+1) + (4n-3)(13n-4) - 6(3n-1)(3n-2) = 54n^2 - 54n + 12 - 54n^2 + 54n - 12 = 0.
- The remaining terms are 2n(2n+1)u(n) - [2n(2n+1) + 2(4n-3)(13n-4)] u(n-1) = [12(3n-1)(3n-2) - 4n^2 - 2n - 104n^2 + 110n - 24] u(n-1) = 0.

So L(n) = 0 for all n >= 2. QED.
