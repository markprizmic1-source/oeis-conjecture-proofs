# A226513 rows (A226515, A226738, A226739, A226740): Bala's S-fractions — proved

**Status:** proved for every row n >= 0 at once. The rows are moment sequences of the negative binomial (Meixner) distribution with c = 1/2, and the claim is the classical Meixner J-fraction, contracted to an S-fraction.
**Verification script:** `scripts/top1000/check_sfractions_batch1.py`

## The claims (P. Bala, Aug 27 2023)

- **A226513**, row n of T(n,k) = k! [x^k] (2 - e^x)^(-(n+1)):

      Sum_k T(n,k) x^k = 1/(1 - (n+1)x/(1 - 2x/(1 - (n+2)x/(1 - 4x/(1 - (n+3)x/(1 - 6x/(1 - ...)))))))

- **A226515, A226738, A226739, A226740** are rows 2, 3, 4 and 5 of that array. Their claims are the same S-fraction with n = 2, 3, 4, 5. For example, A226515 starts 1/(1 - 3x/(1 - 2x/(1 - 4x/(1 - 4x/(1 - 5x/(1 - 6x/ ...)))))).

## Theorem

Let beta > 0. Let mu_k(beta) be the coefficients of the e.g.f. (2 - e^t)^(-beta) = Sum_k mu_k(beta) t^k/k!. Then, as formal power series,

    Sum_k mu_k(beta) x^k = 1/(1 - a_1 x/(1 - a_2 x/(1 - a_3 x/ ...))),
    a_{2j+1} = beta + j,   a_{2j+2} = 2(j + 1).

Both sides are formal power series whose coefficients are polynomials in beta. So the identity extends to all beta, as an identity of polynomials.

**Proof.**

1. *The moments.* Let X have the negative binomial law P(X = x) = (1-c)^beta (beta)_x c^x / x! on x = 0, 1, 2, ..., with 0 < c < 1. Its moment generating function is E[e^(tX)] = ((1-c)/(1 - c e^t))^beta. For c = 1/2 this is (2 - e^t)^(-beta). So mu_k(beta) = E[X^k].

2. *The J-fraction.* The orthogonal polynomials of this law are the Meixner polynomials M_n(x; beta, c). Their monic form satisfies the classical three-term recurrence

       x p_n = p_{n+1} + b_n p_n + lambda_n p_{n-1},
       b_n = (n + (n + beta)c)/(1 - c),   lambda_n = n(n + beta - 1)c/(1 - c)^2.

   See Koekoek, Lesky and Swarttouw, *Hypergeometric Orthogonal Polynomials and Their q-Analogues*, §9.10 (Meixner), or Chihara, *An Introduction to Orthogonal Polynomials*, Ch. VI. By the standard correspondence between orthogonal polynomials and continued fractions (Stieltjes; Flajolet 1980; Viennot), the moment series is

       Sum_k mu_k x^k = 1/(1 - b_0 x - lambda_1 x^2/(1 - b_1 x - lambda_2 x^2/(1 - ...))).

   At c = 1/2 this gives b_n = 3n + beta and lambda_n = 2n(n + beta - 1).

3. *Contraction to an S-fraction.* An S-fraction with partial numerators a_1, a_2, ... is equal, as a formal power series, to the J-fraction with b_n = a_{2n} + a_{2n+1} (where a_0 = 0) and lambda_n = a_{2n-1} a_{2n}. Take a_{2j+1} = beta + j and a_{2j+2} = 2(j + 1). Then:
   - b_n = 2n + (beta + n) = 3n + beta.
   - lambda_n = (beta + n - 1) * 2n.

   These are the Meixner values above. QED.

## The OEIS rows

- For row n of A226513 take beta = n + 1. Then a_1 = n + 1, a_2 = 2, a_3 = n + 2, a_4 = 4, and so on, which is Bala's continued fraction.
- Rows 2, 3, 4, 5 (beta = 3, 4, 5, 6) are A226515, A226738, A226739 and A226740. For A226515 we get 3, 2, 4, 4, 5, 6, ..., with general terms (n+2)x and 2nx as in the entry. The others match the same way.
- The data of A226515 is reproduced from Sum_i S2(k,i) i! C(2+i,i) as a check.

## Check

The script computes the exact S-fraction coefficients from 36 terms, for beta = 1, 2, 3, 4, 5, 6 and also beta = 1/2 and 7/3. All 35 coefficients match a_{2j+1} = beta + j, a_{2j+2} = 2(j+1) in each case.

## Remark

At beta = 1 (row 0, the Fubini numbers A000670) this is the known J-fraction b_n = 3n + 1, lambda_n = 2n^2.
