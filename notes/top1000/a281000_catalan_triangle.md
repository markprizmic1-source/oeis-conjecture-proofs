# A281000 — three conjectures for T(n,k) = C(2n+1,2k+1)·Catalan(n-k): (1) and (3) proved; (2) proved after correcting its indexing

**Status:**
- (1) proved;
- (3) proved;
- (2) false as written. The k = 0 term calls for A103365(0), which does not exist (offset 1), and with the signed data the alternating sum is not [n=0]. The corrected statement is proved.

**Check:** `scripts/top1000/check_batch3.py` (n < 16; A103365 is recomputed as the first column of the inverse Narayana triangle).

## Setup

Let phi(t) = Sum_m C(m) t^(2m)/(2m)! = Sum_m t^(2m)/(m!(m+1)!) = I_1(2t)/t. Since T(n,k) = (2n+1)! / (2k+1)! · C(n-k)/(2(n-k))!, column k of T has e.g.f. (t^(2k+1)/(2k+1)!) phi(t).

So T acts on odd e.g.f.s as multiplication by phi. Explicitly, if Y(t) = Sum y_k t^(2k+1)/(2k+1)!, then Sum_n (Sum_k T(n,k) y_k) t^(2n+1)/(2n+1)! = phi(t) Y(t).

## A103365 and 1/phi

Let N(n,k) be the Narayana triangle and put w(n) = n!(n-1)!. Then N(n,k) = w(n) v_{n-k}/w(k) with v_j = 1/(j!(j+1)!). Hence N^(-1)(n,k) = (w(n)/w(k)) psi~_{n-k}, where Sum psi~_j x^j = 1/Sum_j x^j/(j!(j+1)!).

So A103365(n) = N^(-1)(n,1) = n!(n-1)! psi~_{n-1}. Writing 1/phi(t) = Sum_m psi_m t^(2m)/(2m)!, this gives

    psi_m = (2m)! psi~_m = C(m) A103365(m+1).

## (3) The inverse matrix

T^(-1) acts as multiplication by 1/phi, so T^(-1)(n,k) = C(2n+1,2k+1) psi_{n-k} = T(n,k) A103365(n+1-k). QED (3).

## (2), corrected

Take y_k = (2k+1) psi_k = (2k+1) C(k) A103365(k+1). Then Y(t) = Sum_k psi_k t^(2k+1)/(2k)! = t/phi(t). So phi Y = t, which means

    Sum_k T(n,k) (2k+1) C(k) A103365(k+1) = [n=0].

Equivalently, Sum_k (-1)^k T(n,k)(2k+1)C(k)|A103365(k+1)| = [n=0], because A103365(k+1) = (-1)^k |A103365(k+1)|. This is presumably what was intended. QED.

## (1) Antidiagonal sums

Put j = n - 2k. Then T(n-k,k) = C(n+1+j, n+1-j) C(j). So the n-th antidiagonal sum is the part of the large Schröder sum S(n+1) = Sum_j C(n+1+j, 2j) C(j) with j ≡ n (mod 2).

The two parity halves are equal, because for m >= 1, Sum_j (-1)^j C(m+j, 2j) C(j) = 0. Indeed

    Sum_{m,j} (-1)^j C(m+j,2j) C(j) x^m = (1/(1-x)) c(-x/(1-x)^2) = (1/(1-x))(1-x) = 1,

where c is the Catalan g.f. and sqrt(1 + 4x/(1-x)^2) = (1+x)/(1-x). So the antidiagonal sum is S(n+1)/2 = A001003(n+1). QED (1).
