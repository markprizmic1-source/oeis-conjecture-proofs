# A254048 — "a(n) = A126760(A139391(n))": proved

**Status:** proved. The entry calls this a conjecture and says the proof "should be easy"; it is.
**Check:** `scripts/top1000/check_batch3.py` (n < 10^6).

**Claim (A. Karttunen).** For all n >= 1, A126760(A007494(n)) = A126760(A139391(n)).

**Proof.** Write f = A126760. Its definition gives f(2m) = f(3m) = f(m), so f(m) depends only on the {2,3}-free part of m.

- A139391(n) is the next odd term of the Collatz trajectory of n. So A139391(n) = oddpart(n) for n even, and A139391(n) = oddpart(3n+1) for n odd.
- A007494(n) = n + ceil(n/2).

**n = 2m.** A007494(n) = 3m, so f(3m) = f(m) = f(2m) = f(n) = f(oddpart(n)).

**n = 2m+1.** A007494(n) = 3m+2. Also 3n+1 = 6m+4 = 2(3m+2), so f(oddpart(3n+1)) = f(6m+4) = f(3m+2).

In both cases the two sides agree. QED.
