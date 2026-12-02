# A173102 — Barker's formulas and Hurt's double sum: proved

**Status:** proved.
**Check:** `scripts/top1000/check_batch4.py` (brute force for n <= 40; Hurt's double sum for n <= 200).

**Claims.**
- C. Barker: a(n) = (-1 + (-1)^n + 18n^2)/8, the order-4 recurrence, and the g.f. x(2+x)(1+2x)/((1-x)^3(1+x)).
- W. I. Hurt: a(n) = Sum_{i,j=1..n} ceiling((i+j-n+3)/2).

Here a(n) counts the solutions of x + y = z with 1 <= x <= y < z <= 3n.

**Proof.**

1. For each z, the admissible x are 1, ..., floor(z/2), with y = z - x. So a(n) = Sum_{z=2..3n} floor(z/2) = floor(9n^2/4). This equals (9n^2 - [n odd])/4, which is Barker's closed form.

2. Barker's closed form is a quasi-polynomial of period 2, so its g.f. and its recurrence (characteristic polynomial (x-1)^3(x+1)) follow.

3. Hurt's double sum, grouped by s = i + j, is Sum_{s=2..2n} min(s-1, 2n+1-s) ceiling((s-n+3)/2). On each parity class of n, the pieces are polynomial sums over arithmetic progressions whose endpoints are linear in n. So the double sum is a quasi-polynomial of period 2 and degree <= 3.

4. Two such quasi-polynomials that agree for 8 consecutive n are identical. They agree for all n <= 200. QED.
