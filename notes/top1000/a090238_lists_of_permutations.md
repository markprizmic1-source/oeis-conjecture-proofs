# A090238 — Bala's conjectural o.g.f. and continued fraction: proved

**Status:** proved. Both of Bala's claims (May 27 2017) follow from the combinatorial definition and Euler's continued fraction.
**Verification script:** `scripts/top1000/check_sfractions_batch1.py`

## The claims

Let F(x) = Sum_{n>=0} n! x^n. The entry says:

1. "Conjectural o.g.f.: 1/(1 + t - t F(x))" for Sum_{n,k} T(n,k) t^k x^n.
2. "If true then a continued fraction representation of the o.g.f. is 1 - t + t/(1 - x/(1 - t x - x/(1 - 2x/(1 - 2x/(1 - 3x/(1 - 3x/(1 - ...)))))))".

## Proof of claim 1

T(n,k) counts lists of k unlabeled (nonempty) permutations of total length n. There are i! permutations of length i, so the column g.f. is (F(x) - 1)^k; the entry gives the same formula. Hence

    Sum_{n,k} T(n,k) t^k x^n = Sum_k t^k (F - 1)^k = 1/(1 - t(F - 1)) = 1/(1 + t - t F).

The same holds for the DELTA definition [0,2,1,3,2,4,...] DELTA [1,0,0,...]. That definition is the continued fraction 1/(1 - x t K) with K = 1/(1 - 2x/(1 - 1x/(1 - 3x/(1 - 2x/(1 - 4x/ ...))))). By Euler's continued fraction (below, with a = 2), K = Sum_{n>=0} (n+1)! x^n = (F - 1)/x. So the two definitions agree.

## Proof of claim 2

Euler's continued fraction (below, with a = 1) gives:

- F = 1/(1 - x F_1),
- F_1 = 1/(1 - x H),
- H = 1/(1 - 2x/(1 - 2x/(1 - 3x/(1 - 3x/ ...)))).

Put u = xH. Then F = (1 - u)/(1 - u - x), and

    1/(1 + t - tF) = (1 - u - x)/(1 - u - x - tx).

On the other side,

    1 - t + t/(1 - x/(1 - tx - u)) = [(1-t)(1 - tx - u - x) + t(1 - tx - u)]/(1 - tx - u - x)
                                   = (1 - u - x)/(1 - u - x - tx).

The two sides are identical. QED.

## Euler's continued fraction, with a short proof

For an indeterminate a,

    Sum_{n>=0} (a)_n x^n = 1/(1 - a x/(1 - 1x/(1 - (a+1)x/(1 - 2x/(1 - (a+2)x/ ...))))).

Here (a)_n is the rising factorial, so the partial numerators are a + j and j + 1.

Proof: let psi(a,b) = Sum (a)_n (b)_n x^n/n!. Then

- psi(a,b+1) = psi(a,b) + a x psi(a+1,b+1),
- psi(a+1,b) = psi(a,b) + b x psi(a+1,b+1).

Chaining these as in Gauss's argument gives

    psi(a,b+1)/psi(a,b) = 1/(1 - c_1 x/(1 - c_2 x/ ...)),   c_{2j+1} = a + j,   c_{2j+2} = b + 1 + j.

Now set b = 0, so that psi(a,0) = 1 and psi(a,1) = Sum (a)_n x^n.

## Check

The script compares both claims with the triangle, using the recurrence T(n,k) = T(n-1,k-1) + ((n+k-1)/k) T(n-1,k). It checks 30 rows at several rational values of t.
