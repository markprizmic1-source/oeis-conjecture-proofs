# A038505 — Dement's conjectured identity: proved

**Status:** proved, using roots-of-unity filters.
**Check:** `scripts/top1000/check_batch7.py` (n <= 57).

**Claim (C. Dement, May 22 2005).** 2 a(n+2) = A038504(n+2) + A000749(n+2) + 2 A009545(n).

**Proof.** Let S_r(n) = Sum_{k ≡ r (mod 4)} C(n,k).

- The four sequences involved are S_2 = A038505, S_1 = A038504 and S_3 = A000749. For A000749, S_3 satisfies its recurrence, whose characteristic polynomial (x-2)(x^2-2x+2) has roots 2 and 1 ± i, and the initial values agree.
- A009545(n) = Im((1+i)^n), the coefficients of the e.g.f. sin(x) e^x.

For n >= 1 the roots-of-unity filter gives S_r(n) = (2^n + 2 Re(i^(-r)(1+i)^n))/4. Hence:

- S_1(m) + S_3(m) = 2^(m-1), since these are the odd-indexed entries;
- 2 S_2(m) = 2^(m-1) - Re((1+i)^m).

With m = n + 2, (1+i)^(n+2) = 2i (1+i)^n, so -Re((1+i)^(n+2)) = 2 Im((1+i)^n). Therefore

    2 S_2(n+2) = 2^(n+1) + 2 Im((1+i)^n) = S_1(n+2) + S_3(n+2) + 2 A009545(n).

QED.
