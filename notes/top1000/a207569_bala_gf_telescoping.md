# A207569: two of Bala's conjectural g.f.s are the same series; all three agree with the g.f. through x⁵⁹

**Status:** partial, not counted.

- **Proved here:** Bala's two conjectural g.f.s C1 (Dec 2020) and C3 (Jan 2021) are identical formal power series. So one proof would settle both.
- **Checked:** C1, C2 and C3 all agree with the actual g.f. A(x) = Σ_n ∏_{k=1}^n ((1+x)^{2k−1} − 1) through x⁵⁹, with exact arithmetic.
- **Open:** that any of them equals A(x).

Script: `scripts/top1000/check_a207569_partial.py`.

## Setup

Put q = −1/(1+x) and P_n = ∏_{k=1}^n (1 + q^k). Then

- C1 = Σ_{n≥0} (−1)^n P_n;
- C3 = ½(1 + Σ_{n≥0} (1+x)^{−(n+1)} ∏_{k≤n} (1 + (−1)^k (1+x)^{−k})) = ½(1 − Σ_{n≥0} (−1)^n q^{n+1} P_n).

**Convergence.** For odd k, 1 + q^k = 1 − (1+x)^{−k} = O(x). So P_n = O(x^{⌈n/2⌉}) and all series converge x-adically.

## Proof that C1 = C3

Use P_{n+1} − P_n = q^{n+1} P_n and sum by parts:

  Σ_{n=0}^{N} (−1)^n q^{n+1} P_n = 1 − 2 Σ_{n=0}^{N} (−1)^n P_n − (−1)^{N+1} P_{N+1}.

The last term tends to 0 x-adically. So Σ_{n≥0} (−1)^n q^{n+1} P_n = 1 − 2·C1, and therefore C3 = ½(1 − (1 − 2·C1)) = C1. ∎

## What remains

The conjecture C1 = A(x) is a "strange identity" of Kontsevich–Zagier type; compare A053250 and A215066. Bala's C2 is a squared-product variant. Neither was proved here.
