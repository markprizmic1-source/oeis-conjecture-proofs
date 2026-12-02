# A267090 — the three conjectures: proved (the first one, read in its evident sense)

**Status:** proved. These are direct binary computations.
**Check:** `scripts/top1000/check_batch5.py` (n <= 60).

Row k of the (n+1) X (n+1) square has 0's in columns k and n-k and 1's elsewhere, so

    T(n,k) = (2^(n+1) - 1) - 2^(n-k) - 2^k   for k ≠ n-k,
    T(n,k) = (2^(n+1) - 1) - 2^k             for k = n-k.

The three claims follow.

- **(i)** T(n,0) = 2^(n+1) - 1 - 2^n - 1 = 2^n - 2 for n >= 1, which is 2·A000225(n-1) = A000918(n). The entry's phrase "A000225/2" cannot be meant literally, since (2^n - 1)/2 is not an integer; the evident meaning is A000225 doubled, with a shift.
- **(ii)** For n = 2m: T(2m, m) = 2^(2m+1) - 1 - 2^m = A129868(m).
- **(iii)** For n = 2m+1: T(2m+1, m) = T(2m+1, m+1) = 2^(2m+2) - 1 - 2^(m+1) - 2^m = A220236(m).

QED.
