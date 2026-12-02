# A204021 — Bala's three conjectures (o.g.f., explicit coefficients, link with A211957): proved

**Status:** proved, from a determinant recurrence obtained by one row and one column operation.
**Check:** `scripts/top1000/check_batch2.py` (n <= 8, symbolic: recurrence, Chebyshev form, explicit coefficients).

## Claims (P. Bala, May 01 2012)

Let q_n(x) = det(M_n - x I), where M_n = [min(2i-1, 2j-1)]_{i,j<=n}. Row n of the triangle lists the coefficients of q_n in increasing powers of x. The claims are:

1. The triangle is a signed version of the row reverse of A211957. Equivalently, T(n,k) = (-1)^k (n/(n-k)) 2^(n-k-1) C(2n-k-1, k) for k < n, and Sum_k T(n,k) x^(n-k) = (1/2)(-1)^n (b(2n,-2x) + 1)/b(n,-2x), where b(n,x) are the Morgan–Voyce polynomials.
2. The o.g.f. is t(1 - x - x^2 t)/(1 - 2t(1-x) + t^2 x^2).

## Proof

**Recurrence.** Let A = M_n - xI.
- Subtract row n-1 from row n: the new row n is (0, ..., 0, x, 2 - x).
- Then subtract column n-1 from column n: the new column n is (0, ..., 0, x, 2 - 2x)^T, and the top-left block is still M_{n-1} - xI.

Expanding along the last row gives

    q_n = 2(1-x) q_{n-1} - x^2 q_{n-2}   (n >= 2),   q_0 = 1,   q_1 = 1 - x.

**Claim 2.** Solving the recurrence gives Sum_{n>=0} q_n t^n = (1 - (1-x)t)/(1 - 2(1-x)t + x^2 t^2). Subtracting q_0 = 1 gives exactly Bala's o.g.f.

**Claim 1.** Put r_n(x) = x^n q_n(1/x). Then r_n = 2(x-1) r_{n-1} - r_{n-2}, with r_0 = 1 and r_1 = x - 1. So r_n = T_n(x-1) = (-1)^n T_n(1-x), where T_n is the Chebyshev polynomial of the first kind.

On the other side, put x + 2 = s + 1/s. The Morgan–Voyce recurrence gives b(n,x) = (s^(n+1) + s^(-n))/(s+1). One checks (s^(2n+1) + s^(-2n) + s + 1) = s^(-2n)(s^(2n) + 1)(s^(2n+1) + 1), so

    (1/2)(b(2n,x) + 1)/b(n,x) = (s^n + s^(-n))/2 = T_n((x+2)/2).

Hence (1/2)(b(2n,2y) + 1)/b(n,2y) = T_n(1 + y). So the rows of A211957 are the coefficients of T_n(1+y), and

    (1/2)(-1)^n (b(2n,-2x) + 1)/b(n,-2x) = (-1)^n T_n(1-x) = r_n(x).

This is the claimed reversal identity. The explicit coefficient formula follows by expanding T_n(1-x) = 2F1(-n, n; 1/2; x/2). QED.

## Remark

The same recurrence gives J. Song's description of the zeros: q_n(x) = 0 iff T_n(1 - 1/x) = 0.
