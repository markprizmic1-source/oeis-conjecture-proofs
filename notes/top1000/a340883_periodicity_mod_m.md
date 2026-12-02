# A340883 — periodicity modulo m: conjecture 1 is false as stated, conjecture 2 is true

a(n) = Σ_{k=0..n−1} 2^{k²} Π_{j=k+1..n−1}(4^j − 1), so a(1), a(2), … = 1, 5, 91, 6245, …

**Status:**
- **Conjecture 1** says a(n) mod m is eventually periodic, with pre-period 0 or 1 and minimal period dividing φ(m). It is **disproved**: for m = 64 the pre-period is 2.
- **What is true:** a(n) mod m is always eventually periodic with period dividing φ(m), and for odd m it is purely periodic.
- **Conjecture 2** (the period mod nm is the lcm of the periods mod n and mod m, for coprime n, m) is **true**.

## Recurrence

Splitting off the factor j = n gives a(n+1) = (4^n − 1)·a(n) + 2^{n²}, with a(1) = 1.

## Odd m: purely periodic, with period dividing ord_m(2), which divides φ(m)

Let L = ord_m(4) and write n − 1 = Lt + r with 0 ≤ r < L, and M = Lt.

1. **Dropping early terms.** For k < M, the product contains the factor 4^M − 1 ≡ 0 (mod m), so only the terms with k = M + i, 0 ≤ i ≤ r, survive.
2. **Shifting.** Since 4^M ≡ 1, we have 2^{(M+i)²} = 2^{M²}·4^{Mi}·2^{i²} ≡ 2^{M²}2^{i²} and Π_{j=M+i+1..M+r}(4^j−1) ≡ Π_{j=i+1..r}(4^j−1). Hence

   a(n) ≡ 2^{L²t²}·a(r+1) (mod m).

3. **The prefactor.** If ord_m(2) = L, or if L is even, then 2^{L²t²} ≡ 1. Otherwise ord_m(2) = 2L with L odd, and 2^{L²t²} is 1 for t even and 2^L for t odd.
4. **Conclusion.** a(n) mod m is purely periodic, with period L or 2L dividing ord_m(2), which divides λ(m) and hence φ(m).

## m = 2^e: periodic with period at most 2 from n = ⌈e/2⌉ + 1 on

Put s = ⌈e/2⌉. Modulo 2^e, 2^{k²} ≡ 0 for k² ≥ e, and 4^j − 1 ≡ −1 for j ≥ s. So for n ≥ s + 1,

  a(n) ≡ (−1)^{n−s}·Σ_{k²<e} 2^{k²} Π_{j=k+1..s−1}(4^j − 1).

Modulo 2 the sequence is constantly 1.

## General m and conjecture 2

The sequence mod m has a given period from some point on exactly when its reductions mod the coprime factors do. So the minimal period mod nm is lcm(period mod n, period mod m) for coprime n, m. This is conjecture 2. Combined with the two cases above, the eventual period always divides φ(m).

## Counterexample to "pre-period 0 or 1"

Modulo 64 the sequence is 1, 5, 27, 37, 27, 37, 27, 37, … The minimal period is 2, but a(2) = 5 ≠ a(4) = 37, so the pre-period is 2. Modulo 128 and modulo 256 the pre-period is 3. For m < 400, every violation occurs at a multiple of 64.

## Verification

`scripts/top1000/check_a340883.py` checks the following:

- the recurrence against the defining sum for n < 25;
- pure periodicity with period dividing ord_m(2) for odd m < 600;
- period dividing φ(m) for all m < 600;
- the lcm rule for coprime pairs;
- the mod-64 counterexample.
