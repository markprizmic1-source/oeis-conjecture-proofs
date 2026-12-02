# A001523 (stacks) — C. Reid's conjecture a(n) - a(n-1) = A342528(n-1): proved

**Status:** proved, with a bijective step and the crank partial-fraction identity.
**Check:** `scripts/top1000/check_a001523.py` (the conjecture for n < 160, and each intermediate theta-quotient formula below, all exactly).

## Claim (C. Reid, Nov 26 2026)

For n >= 2, a(n) - a(n-1) = A342528(n-1).
- a(n) = A001523(n) counts stacks, that is, unimodal compositions of n.
- A342528(n) counts compositions q of n with q(i) >= q(i+2) for all i.

## Notation

- U(x) = Sum a(n) x^n = 1 + Sum_{m>=1} x^m/((x;x)_{m-1}(x;x)_m). The peak is the first occurrence of the largest part m. The parts before it are < m and the parts after it are <= m.
- For a composition counted by A342528, the odd-position parts form a partition λ and the even-position parts form a partition μ, with ℓ(λ) - ℓ(μ) ∈ {0, 1}. This gives G(x) = Sum A342528(n) x^n = F_0 + F_1, where

      F_d = Sum_k x^(2k+d)/((x;x)_{k+d}(x;x)_k)

  is the g.f. of pairs of partitions whose lengths differ by exactly d. This matches A. Howroyd's formula in the entry.

## Step 1: a bijection for stacks

**Claim.** U - 1 = (1/(x;x)_inf^2 - F_0)/2.

Equivalently, stacks of n correspond bijectively to pairs of partitions (λ, μ) with |λ| + |μ| = n and ℓ(λ) > ℓ(μ). By symmetry these are half of the pairs with unequal lengths.

Given a stack with peak m, left part L (parts < m) and right part R (parts <= m):
- put λ = conj(R ∪ {m}), which has exactly m parts;
- put μ = conj(L), which has at most m - 1 parts.

The inverse sets m = ℓ(λ), removes one part m from conj(λ) to recover R, and sets L = conj(μ).

## Step 2: theta quotients

The crank generating function has the classical partial-fraction form (F. Garvan, Trans. AMS 305 (1988)):

    Prod_{j>=1} 1/((1 - y x^j)(1 - x^j/y)) = ((1 - y)/(x;x)_inf^2) Sum_{n ∈ Z} (-1)^n x^(n(n+1)/2)/(1 - y x^n).

Expand in the annulus |x| < |y| < 1/|x|. The n = 0 term is exactly 1. For n >= 1 use 1/(1 - y x^n) = Sum_{m>=0} y^m x^(nm); for n <= -1 use 1/(1 - y x^n) = -Sum_{m>=1} y^(-m) x^(-nm). The coefficients of y^0 and y^1 on the left are F_0 and F_1, which gives

    (x;x)^2 F_0 = 1 + 2 S,   where S = Sum_{n>=1} (-1)^n x^(n(n+1)/2),
    (x;x)^2 F_1 = Sum_{n>=1} (-1)^n (x^(n(n+3)/2) - x^(n(n+1)/2)).

## Step 3: conclusion

From Step 1, (x;x)^2 (U - 1) = (1 - (1 + 2S))/2 = -S. This is M. Somos's formula for stacks, now proved.

From Step 2, and using n(n+1)/2 = (n-1)(n+2)/2 + 1 to rewrite S = -x Sum_{j>=0} (-1)^j x^(j(j+3)/2), we get

    (x;x)^2 G = (x;x)^2 (F_0 + F_1) = (1 - x) Sum_{j>=0} (-1)^j x^(j(j+3)/2) = -(1 - x) S/x.

Hence (1 - x)(U - 1) = -(1 - x)S/(x;x)^2 = x G.

The coefficient of x^n on the left is a(n) - a(n-1), and on the right it is A342528(n-1), for n >= 2. (At n = 1 the left side is 0 rather than 1, because of the constant term.) QED.

## Remark

Step 1 also gives a short bijective proof of the classical stacks formula (Auluck 1951; Somos's %F line), and Step 2 gives a theta-quotient formula for A342528:

    A342528(x) = (1 - x) Sum_{j>=0} (-1)^j x^(j(j+3)/2) / (x;x)_inf^2.
