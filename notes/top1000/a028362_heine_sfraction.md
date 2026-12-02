# A028362 — Bala's S-fraction for the self-dual code counts: proved

**Status:** proved. It is the case c = 0, b = 1 of Heine's continued fraction; a self-contained proof is below.
**Verification script:** `scripts/top1000/check_sfractions_batch1.py`

## The claim (P. Bala, Sep 27 2023)

With a(n) = Prod_{i=1..n-1} (2^i + 1) (offset 0, so a(0) = a(1) = 1, a(2) = 3, ...), the entry says:

> Conjectural o.g.f. as a continued fraction of Stieltjes type:
> 1/(1 - 3x/(1 - 2x/(1 - 10x/(1 - 12x/(1 - ... - 2^(n-1)(2^n+1)x/(1 - 2^n(2^n-1)x/(1 - ...)))))))

The continued fraction expands as 1 + 3x + 15x^2 + ..., so it is the o.g.f. of the shifted sequence:
Sum_{n>=0} a(n+1) x^n = Sum_{n>=0} (-2;2)_n x^n, where (u;q)_n = (1-u)(1-uq)...(1-uq^(n-1)).

## Theorem (Heine's continued fraction, c = 0)

For indeterminates a and q, as formal power series in x,

    Sum_{n>=0} (a;q)_n x^n = 1/(1 - c_1 x/(1 - c_2 x/(1 - c_3 x/(1 - ...)))),
    c_{2j+1} = q^j (1 - a q^j),   c_{2j+2} = a q^j (1 - q^{j+1})   (j >= 0).

**Proof.** Let phi(a,b) = Sum_{n>=0} (a;q)_n (b;q)_n x^n / (q;q)_n. Each phi has constant term 1, and phi(a,1) = 1.

Since (b;q)_n - (bq;q)_n = -b(1-q^n)(bq;q)_{n-1} and (a;q)_n = (1-a)(aq;q)_{n-1}, we get

    (R1)  phi(a,bq) = phi(a,b) + b(1-a) x phi(aq,bq).

Swapping a and b gives

    (R2)  phi(aq,b) = phi(a,b) + a(1-b) x phi(aq,bq).

Now consider the chain

    f_0 = phi(a,b),  f_1 = phi(a,bq),  f_2 = phi(aq,bq),  f_3 = phi(aq,bq^2),  f_4 = phi(aq^2,bq^2), ...

- (R1) at (aq^j, bq^j) gives f_{2j+1} = f_{2j} + b q^j (1 - a q^j) x f_{2j+2}.
- (R2) at (aq^j, bq^{j+1}) gives f_{2j+2} = f_{2j+1} + a q^j (1 - b q^{j+1}) x f_{2j+3}.

So in every case f_{k+1} = f_k + c_{k+1} x f_{k+2}. Put r_k = f_{k+1}/f_k, a power series with constant term 1. Dividing the relation by f_{k+1} gives 1/r_k = 1 - c_{k+1} x r_{k+1}, that is, r_k = 1/(1 - c_{k+1} x r_{k+1}).

Iterating, r_0 agrees with the k-th truncation of the continued fraction modulo x^k for every k. This gives

    phi(a,bq)/phi(a,b) = 1/(1 - c_1 x/(1 - c_2 x/ ...)),
    c_{2j+1} = b q^j (1 - a q^j),   c_{2j+2} = a q^j (1 - b q^{j+1}).

Set b = 1. Then phi(a,1) = 1 and phi(a,q) = Sum (a;q)_n x^n, because (q;q)_n/(q;q)_n = 1. QED.

## Corollary (Bala's conjecture)

Take q = 2 and a = -2. Then (a;q)_n = Prod_{i=1..n} (1 + 2^i) = a(n+1), and with n = j + 1:

- c_{2n-1} = 2^(n-1) (1 + 2^n) = 2^(n-1)(2^n + 1)
- c_{2n} = -2 * 2^(n-1) (1 - 2^n) = 2^n (2^n - 1)

These are exactly the partial numerators in the entry: 3, 2, 10, 12, 36, 56, 136, 240, ...

## Check

The script extracts the S-fraction coefficients of Sum a(n+1) x^n exactly, using rational arithmetic, from 40 terms. All 39 coefficients match. It also checks the general theorem at random rational (a, q).

## Remarks

- At q = 1 the theorem collapses to Sum (1-a)^n x^n, as it should.
- The same theorem gives the S-fraction of Sum (a;q)_n x^n for any other (a, q). Other OEIS entries of the form Prod (1 +- q^i) are corollaries too.
- Background: this is Heine's q-analogue of Gauss's continued fraction (E. Heine, 1846/47), specialised to c = 0. The proof above is self-contained.
