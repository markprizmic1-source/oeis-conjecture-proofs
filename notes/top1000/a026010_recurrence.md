# A026010 — Mathar's conjectural recurrence: proved

**Status:** proved. Reflection gives a three-binomial formula, so the sequence is hypergeometric on each parity class, and the recurrence reduces to one rational-function identity.
**Check:** `scripts/top1000/check_batch6.py` (DP up to n = 299, the closed form, the recurrence, and the symbolic identity).

**Claim (R. J. Mathar, Jun 20 2013).**

    (n+3) a(n) - 2 a(n-1) + (-5n-3) a(n-2) + 2 a(n-3) + 4(n-3) a(n-4) = 0.

**Proof.**

1. *Closed form.* a(n) counts walks of length n from height 2 that stay >= 0. By the reflection principle, a walk that touches -1 corresponds to a walk from -4. So

       a(n) = Sum_{e>=0} [C(n,(n+e-2)/2) - C(n,(n+e+4)/2)] = Sum_{t=ceil((n-2)/2)}^{ceil((n+4)/2)-1} C(n,t),

   which is a sum of three binomials. Hence a(2m) = h(m) := C(2m,m)(3m+1)/(m+1), and a(2m-1) = h(m)/2. These are Kociemba's formulas.

2. *Reduction.* Substitute these values into the recurrence.
   - For n = 2m it becomes 2[(m+1)h(m) - (5m+1)h(m-1) + (4m-6)h(m-2)] = 0.
   - For n = 2m-1 it becomes (m+1)h(m) - (5m+1)h(m-1) + (4m-6)h(m-2) = 0.

3. *The identity.* h(m)/h(m-1) = 2(2m-1)(3m+1)/((3m-2)(m+1)) is rational. Dividing by h(m-2) turns the bracket into a rational function of m, and it simplifies to 0 identically. QED.
