# Hypothesis Q at p = 5: Bala's p^{3r+3} conjectures for A352655, A357506, A357507 at p = 5

This continues proof.md, proof_Q.md and proof_Q2.md; notation is as there.

**Result.** For p = 5 and every ν ≥ 1, with N = ±5^ν:

- **(Q\*)** 𝔅(5N) − 𝔅(N) ≡ 3d₃N³(2𝔅(N) − 𝔅(N−1)) (mod 5^{3ν+6});
- **(Q\*′)** 𝔅′(5N) − 𝔅′(N) ≡ (d₃/2)N³(17𝔅′(N) − 𝔅′(N−1)) (mod 5^{3ν+6}).

**Consequence.** By the same deduction as in proof_Q.md §1 and proof_Q2.md §1, together with Theorem 2 of proof.md, Hypothesis Q and **Bala's conjectures for A352655, A357506 and A357507 hold at p = 5 for all r ≥ 2.** Combined with proof_Q.md and proof_Q2.md, they hold for **every prime p ≥ 5**.

The proof is **computer-assisted**. Every quantity is either an exact identity in Q(N), or a 5-adic constant computed in exact modular arithmetic with a certified precision (about 5^77). All scripts are in `p5/`; `p5/run_all.sh` reproduces everything in about 3 minutes.

## Why p = 5 needed a separate argument

The generic argument of proof_Q.md/proof_Q2.md breaks at p = 5 in four places:

- H(4) ≢ 0 (mod 5);
- v₅(d₅) = 3;
- the factor 1/5 in 5M₁ = N(3𝔅 + 𝔅′);
- the pole at N = 5 in the A005258 moment formulas.

The fix is to replace every generic valuation bound by **exact 5-adic values** of the constants, treat ν = 1, 2 by direct computation, and use the remaining slack for ν ≥ 3.

## 0. Set-up

The block decomposition of proof_Q.md §2 / proof_Q2.md §2 gives, for all N ∈ ℤ,

  𝔅(5N) − 𝔅(N) = Σ_{(a,b)} κ_{ab} N^a M_b(N),  Φ(N,j) − 1 = Σ κ_{ab} N^a j^b,

where Φ = e^Ψ·P(5N,5j), and similarly with primes for A005259 (Ψ′, P′). Here P′_s carries the **square** of (X+Y+1)↑_s/(Y+1)↑_s.

- `p5/kappa.py` computes all κ_{ab} with a + b ≤ 50 modulo 5^77.
  - d_t is truncated at n ≤ 92; the tail has valuation ≥ 80, which the script asserts.
  - In exp(Ψ), division by m! loses at most v₅(16!) = 3 digits.
- **Check** (`decomp_check.py`): the truncated double series reproduces 𝔅(5N) − 𝔅(N) and 𝔅′(5N) − 𝔅′(N) to 5^52 or better at N = ±5 and N = ±25.

## 1. Valuation facts (all proved)

**(V1) The d_t.** For odd t ≥ 3, v(d_t) ≥ 4t/7.
- For t ≤ 51 this is computed. The values are v(d₃) = 3, v(d₅) = 3, v(d₇) = 7, v(d₉) = 8, v(d₁₁) = 11, ….
- For t > 51 it follows from v(d_t) ≥ t − 2 − log₅t (proof.md, Lemma 2 series, using v(B_k) ≥ −1).

**(V2) The coefficients κ_{ab}.** For a + b = t, v(κ_{ab}) ≥ ⌈41t/84⌉.
- Ψ has integer-combination coefficients times d_t, so each Ψ-monomial of degree t has v ≥ 4t/7.
- A monomial of Ψ^m/m! of degree t_E has v ≥ (4/7)t_E − v(m!) ≥ (4/7)t_E − (m−1)/4 ≥ (41/84)t_E, since m ≤ t_E/3.
- P − 1 is a power series in X = 5N, Y = 5j with 5-integral coefficients, because its denominators are Y+i with i ≤ 4. So its degree-s monomials have v ≥ s.
- Multiplying gives the bound. It is also checked against the computed κ for t ≤ 50; the true values are much larger, ≈ 0.78t.

**(V3) The a = 0 column, exactly.** κ_{0b} = (b−1)(−1)^b 5^b H(b), with H(b) = Σ_{k<5} k^{−b}; so v(κ_{0b}) ≥ b.
- This holds because Φ(0,j) = P(0,5j) = Σ_s (5j/(5j+s))².
- It is checked against the computation.

**(V4) Crude moment bounds.** For N = ±5^ν and 1 ≤ j in the support, v(F(N,j)) = v(F′(N,j)) = 2(ν − v(j)). This is a carry count.
- Hence v(M_b) ≥ ν for b = 1, and v(M_b) ≥ 2ν for b ≥ 2.
- The same holds for M′_b.

**(V5) Structured moment bounds** (exact identities in Q(N); `moments.py`, checked for |N| ≤ 25 by `check_moments.py`).

*A005258.* Recall 5M₁ = N(3𝔅 + 𝔅′) and the recursion (N−1−m)M_{m+2} = …, which has integer coefficients (proof_Q.md, Lemma M).
- Claim: for b ≥ 3, M_b·5∏_{c=1}^{b−1}(N−c) ∈ N³ℤ[N]𝔅 + N³ℤ[N]𝔅′.
- Proof by induction on m: every right-hand-side term is N³·(…)/5 by the same case check as for p ≥ 7. The only inputs are M₁ ∈ N·ℤ⟨𝔅,𝔅′⟩/5 and M₂ ∈ N²·ℤ⟨𝔅,𝔅′⟩/(5(N−1)). The N-orders were also confirmed symbolically for b ≤ 14.
- Hence for 3 ≤ b ≤ 5^ν: **v(M_b(±5^ν)) ≥ 3ν − 1 − v((b−1)!)**, since v(N−c) = v(c) for c < 5^ν.

*A005259.* With W = N² + N, M′₂ ∈ 𝒮₂ and M′₃·2 ∈ 𝒮₃. Here 𝒮_k := N^kℤ[N]𝔅′ + N^kℤ[N]𝔅′(N−1) + N^{k−1}ℤ[N]M′₁.
- At m = 0, the N² terms in 𝔅′ cancel: −(2W−1)(17N+12)/12 − (N+1)² vanishes at N = 0.
- For m ≥ 1 every term of recursion (ii) lies in 𝒮₃, using W𝒮₂ ⊂ 𝒮₃.
- Hence M′_b ∈ 𝒮₃/(b−1)! for all b ≥ 3, and **v(M′_b(±5^ν)) ≥ 3ν − v((b−1)!)**, using v(M′₁) ≥ ν.
- Here the denominators (m+2) do not depend on N.

## 2. The low part (a + b ≤ 8): exact reduction plus certified constants

`lowpart.py` substitutes the exact moment formulas into Σ_{a+b≤8} κ_{ab}N^aM_b minus the target term.

**A005258.** The low part equals (R_U(N)𝔅 + R_V(N)𝔅′)/D(N), with D(N) = 5∏_{c=1}^{7}(N−c). The coefficients r_k of the polynomials R_U and R_V vanish exactly for k ≤ 2, which is structural (proof_Q.md §4). Their computed valuations are:

| k | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R_U | 12 | 10 | 6 | 5 | 5 | 5 | 6 | 5 | 5 | 5 | 8 | 8 | 10 |
| R_V | 12 | 10 | 6 | 5 | 5 | 5 | 6 | 5 | 5 | 5 | 9 | 8 | 10 |

For ν ≥ 2, v(D(±5^ν)) = 1 + v(7!) = 2. So v(low part) ≥ min_k(v(r_k) + kν) − 2 ≥ 3ν + 6 for every ν ≥ 1. The binding cases are k = 5 and k = 6; each bound is linear in ν with slope k − 3 ≥ 0.

**A005259.** The low part equals U′𝔅′ + V′𝔅′(N−1) + W′M′₁, with polynomial U′, V′, W′ and no N-denominators. The computed valuations are:

| k | 2 | 3 | 4 | 5 | 6 | ≥7 |
|---|---|---|---|---|---|---|
| U′ | — | 11 | 12 | 4 | 6 | ≥ 7 |
| V′ | — | 11 | 12 | 4 | 7 | ≥ 7 |
| W′ | 11 | 12 | 11 | 7 | 7 | ≥ 7 |

So v(U′), v(V′) ≥ 3ν + 6 and v(W′) ≥ 2ν + 6 for all ν ≥ 1. With v(M′₁) ≥ ν, this gives low part ≥ 3ν + 6.

`lowcheck.py` verifies both cases for 3 ≤ ν < 40. Since each bound is linear in ν with nonnegative slope, this covers all ν ≥ 3.

## 3. The high part (a + b > 8): every term separately, for ν ≥ 3

We need v(κ_{ab}N^aM_b(N)) ≥ 3ν + 6.

- **9 ≤ t = a + b ≤ 50.** Use the computed κ with (V4) for b ≤ 2 and (V5) for b ≥ 3. Here b ≤ 50 < 5³, so (V5) applies.
  - The margin is linear in ν with slope ≥ 0:
    - b ≥ 3: slope a;
    - b = 2: slope a − 1 ≥ 6;
    - b = 1: slope a − 2;
    - b = 0: slope a − 3, with a ≥ 9.
  - So it suffices to check ν = 3. `highpart.py` checks ν = 3, …, 9: the minimum margin is 3 for A005258 and 4 for A005259.
- **t > 50, a = 0.** By (V3), v ≥ b.
  - If b ≤ 5^ν: b + 3ν − 1 − v((b−1)!) ≥ 3ν + 6, since b − 7 ≥ (b−2)/4 ≥ v((b−1)!).
  - If b > 5^ν (A005258 only): by (V4), b + 2ν ≥ 3ν + 6, since b > 5^ν ≥ ν + 6.
- **t > 50, a ≥ 1, b ≥ 3, b ≤ 5^ν.** By (V2), (V5) and v((b−1)!) ≤ (t−3)/4: 41t/84 + 3 − 1 − (t−3)/4 − 6 ≥ 0.238t − 3.25 > 0.
- **t > 50, b > 5^ν (A005258), or b ≤ 2.** By (V4), the margin is ≥ 41t/84 + (a−1)ν − 6 > 0.
- `highpart.py` also sanity-checks the analytic region numerically for t ≤ 3000 and ν ≤ 8.

The terms are summed ultrametrically, and the series converges because v(κ) → ∞.

## 4. Small ν: direct computation

`direct.py` computes, in exact big integers, B(5^{ν+1}), B(5^{ν+1}−1), B′(5^{ν+1}), B′(5^{ν+1}−1), together with d₃ mod 5^77.

| ν | N | v(E) | v(E′) | needed |
|---|---|---|---|---|
| 1 | ±5 | 10 | 9 | 9 |
| 2 | ±25 | 15 | 14 | 12 |
| 3 | ±125 | 20 | 19 | 15 |
| 4 | ±625 | 25 | 24 | 18 |

ν = 3 and 4 are redundant cross-checks.

The same script also confirms:
- the base facts B(5) ≡ 3, B(4) ≡ 1, B′(5) ≡ 5, B′(4) ≡ 1 (mod 125);
- Bala's three congruences directly for r = 2, 3, 4, 5.

## 5. Conclusion

- ν = 1, 2 are covered by §4.
- For ν ≥ 3, §2 and §3 give v(E(±5^ν)), v(E′(±5^ν)) ≥ 3ν + 6. That is Q\* and Q\*′ at p = 5.
- The deduction of Q and of the three conjectures is then exactly as for p ≥ 7. The derivative terms carry the factors 3γ − β ≡ 0 and 5γ′ − β′ ≡ 0 (mod 5³), and the quadratic terms have v ≥ 6r. ∎

## Caveats (honest status)

- **Computer-assisted.** The certificate rests on:
  - the exact modular computation of the κ_{ab} (deg ≤ 50, precision 5^77; the tail error of d_t is asserted in code);
  - exact sympy rational-function algebra for the moment reductions;
  - the analytic bounds (V1)–(V5) for the infinite tail.
- **Bug caught and fixed.** A first run used the A005258 block factor for A005259, and decomp_check.py caught the mismatch at 5^7. After the fix, both decompositions agree to 5^52 or better.
- **Not refereed.** The inherited parts (the Γ_p block decomposition, Lemma 2, moment identities (i) and (ii)) are as in proof_Q.md and proof_Q2.md. Those were re-verified numerically here, including for negative N.

## Files (`p5/`)

| File | Contents |
|---|---|
| kappa.py | certified κ_{ab} and d_t; writes kappa_80_50.pkl |
| moments.py, check_moments.py | exact moment reductions and their numeric check |
| decomp_check.py | expansion vs. true values |
| lowpart.py, lowcheck.py | §2 |
| highpart.py | §3 |
| direct.py | §4 |
| run_all.sh | runs everything |
