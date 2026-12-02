# A204217 — Pol's conjecture (total number of parts in partitions into consecutive parts): proved

**Status:** proved, by reading off the g.f.
**Check:** `scripts/top1000/check_batch5.py` (brute force, n <= 300).

**Claim (O. E. Pol, Apr 23 2017).** The coefficients of Sum_{n>=1} n x^(n(n+1)/2)/(1 - x^n) count the total number of parts in all partitions of N into consecutive parts.

**Proof.** A partition of N into exactly k consecutive parts has the form m + (m+1) + ... + (m+k-1) with m >= 1, that is, N = km + k(k-1)/2. So N - k(k+1)/2 = k(m-1) >= 0 and k divides it, and there is exactly one such partition when that happens.

The number of these partitions is therefore [x^N] x^(k(k+1)/2)/(1 - x^k). Each has k parts, so the total number of parts is

    [x^N] Sum_k k x^(k(k+1)/2)/(1 - x^k),

which is the g.f. of A204217. QED.
