# A377979 — both of Bala's conjectures: proved, with a closed form for the series

**Status:** proved. The series is the even part, in p = q^(1/2), of (1+p)(p;p)_inf. So the exponents are the numbers ceil(g/2), where g runs over the generalized pentagonal numbers, and the sign pattern is Euler's.
**Check:** `scripts/top1000/check_a377979.py` (the closed form through q^599, both conjectures, and the data).

## Claims (P. Bala)

Let G(q) = (1 - q) Sum_{n>=0} q^(2n(n+1)) Prod_{k>=2n+1} (1 - q^k), whose exponents are listed in A377979.

1. Apart from the coefficient of q, every coefficient of G lies in {-1, 0, 1}.
2. From q^3 on, the signs of the nonzero coefficients follow the pattern + + - - + + - - ...

## Theorem

    G(q) = Sum_{n ∈ Z} (-1)^n q^(ceil(n(3n-1)/4)).

Equivalently, with p = q^(1/2), G(q) = (1/2)[ f(p) + f(-p) ] where f(p) = (1+p)(p;p)_inf.

## Proof

1. *Rewrite the sum.* Since Prod_{k>=2n+1} (1 - q^k) = (q;q)_inf/(q;q)_{2n}, we have G = (1-q)(q;q)_inf S with S = Sum_n q^(2n(n+1))/(q;q)_{2n}.

2. *S via Euler.* Euler's identity Sum_m q^(m(m-1)/2) z^m/(q;q)_m = (-z;q)_inf at z = ±q^(3/2) gives Sum_m (±1)^m q^(m(m+2)/2)/(q;q)_m = (∓q^(3/2);q)_inf. The terms with m = 2n are exactly those of S. So

       S = (1/2)[ (-q^(3/2);q)_inf + (q^(3/2);q)_inf ].

3. *Write in p.* Put p = q^(1/2) and E(p) = (p;p)_inf. Then:
   - (p^2;p^2)_inf (p^3;p^2)_inf = (p;p)_inf/(1-p) = E(p)/(1-p);
   - (p^2;p^2)_inf (-p^3;p^2)_inf = (p^2;p^2)_inf (-p;p^2)_inf/(1+p) = E(-p)/(1+p), because (-p;-p)_inf = (p^2;p^2)_inf (-p;p^2)_inf.

   Hence (q;q)_inf S = (1/2)[E(p)/(1-p) + E(-p)/(1+p)]. Multiplying by 1 - q = (1-p)(1+p) gives G = (1/2)[(1+p)E(p) + (1-p)E(-p)].

4. *Pentagonal expansion.* By Euler's pentagonal theorem, E(p) = Sum_n (-1)^n p^(g_n) with g_n = n(3n-1)/2. Write (1+p)E(p) = Sum_n (-1)^n (p^(g_n) + p^(g_n + 1)). Its even part keeps exactly one of p^(g_n), p^(g_n + 1), namely p^(2 ceil(g_n/2)). This gives the theorem. QED.

## The two conjectures

- **Conjecture 1.** The generalized pentagonal numbers are distinct, and ceil(g/2) = ceil(g'/2) with g < g' forces g' = g + 1. The only pentagonal numbers differing by 1 are 0, 1, 2. Since ceil(0/2) = 0 but ceil(1/2) = ceil(2/2) = 1, only g = 1 and g = 2 collide, both with sign -1. So the coefficient of q is -2, and every other coefficient is 0 or ±1.
- **Conjecture 2.** The map g -> ceil(g/2) is nondecreasing, so the exponents occur in the order of the pentagonal numbers: g_n < g_{-n} < g_{n+1}, with signs (-1)^n, (-1)^n, (-1)^(n+1), ... From q^3 = q^(ceil(g_2/2)) on, the signs therefore run + + - - + + - - ...

## Corollary

A377979 = { ceil(n(3n-1)/4) : n ∈ Z }, sorted, with the repeated value 1 listed once. A one-line program: sort the set ceil(g/2) over g in A001318.
