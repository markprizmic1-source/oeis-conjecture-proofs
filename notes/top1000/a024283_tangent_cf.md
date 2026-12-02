# A024283 — Bala's conjectural continued fraction: proved

**Status:** proved. Contracting Bala's fraction gives a J-fraction, and the same J-fraction comes from the classical Stieltjes–Rogers S-fraction for the tangent numbers.
**Check:** `scripts/top1000/check_a024283.py` (26 terms; also checks both intermediate continued fractions).

## Claim (P. Bala, Nov 16 2020)

    Sum_{n>=1} a(n) x^n = x/(1 + x - 9x/(1 - 8x/(1 + x - 25x/(1 - 24x/(1 + x - ... - (2n+1)^2 x/(1 - 4n(n+1) x/(1 + x - ...))))))).

Here a(n) = (2n)! [x^(2n)] (1/2) tan(x)^2.

## Proof

1. *Tangent numbers.* Since tan^2 = (tan)' - 1, we have a(n) = T_{2n+1}/2, where T_{2n+1} = A000182(n+1) are the tangent numbers. The classical S-fraction (Stieltjes 1889, Rogers 1907; see Flajolet 1980) is

       F(x) := Sum_{n>=0} T_{2n+1} x^n = 1/(1 - α_1 x/(1 - α_2 x/ ...)),   α_k = k(k+1).

2. *Odd contraction.* For any S-fraction,

       F = 1 + α_1 x/(1 - (α_1+α_2) x - α_2 α_3 x^2/(1 - (α_3+α_4) x - α_4 α_5 x^2/ ...)).

   So G := (F - 1)/(2x) = Sum_{n>=1} a(n) x^(n-1) is the J-fraction with

       b_n = α_{2n+1} + α_{2n+2} = 8(n+1)^2,   λ_n = α_{2n} α_{2n+1} = 4n(n+1)(2n+1)^2.

3. *Contract Bala's fraction.* Put β_j = (2j+1)^2 and γ_j = 4j(j+1) = β_j - 1. Define S_j = 1 + x - β_j x/(1 - γ_j x/S_{j+1}), so that Bala's fraction is x/S_1. Using

       β x S/(S - γ x) = β x + β γ x^2/(S - γ x)

   and putting R_{j+1} = S_{j+1} - γ_j x, we get

       S_1 = 1 - 8x - β_1 γ_1 x^2/R_2,
       R_{j+1} = 1 - (γ_j + β_{j+1} - 1) x - β_{j+1} γ_{j+1} x^2/R_{j+2}.

   Here γ_j + β_{j+1} - 1 = 8(j+1)^2 and β_n γ_n = 4n(n+1)(2n+1)^2. So x/S_1 = x G.

All steps are identities of formal power series, because every tail has constant term 1. QED.
