# A260844: a(n)² divides a(n+1) (start r = 5)

**Sequence.** a(n) is the field discriminant of z_n = f(f(⋯f(5)⋯)) (n applications), where f(x) = [x; x, x, …] = (x + √(x² + 4))/2. The terms are 1, 29, 4205, 59075645525, … (rank 120 in the December 2026 ranking).

**Conjecture (in the entry).** a(n)² divides a(n+1) for n ≥ 1.

**Status.** Proved for every n ≥ 0. The proof is the one written for A260481 (start r = 1), in `a260481_tower_discriminants.md`. It works unchanged for **every odd start r**.

**Related entries.**
- r = 3 (A260457), together with the even starts r = 2 (A259440) and r = 4 (A260843), already has formal proofs in open-math-agents.
- For odd r this note covers A260481 (r = 1) and A260844 (r = 5).

## Proof

Let P_0(x) = x − r and P_n(x) = x^{2^{n−1}}·P_{n−1}(x − 1/x).

1. **A monic tower.** Exactly as for r = 1, P_n is monic of degree 2^n with integer coefficients, and P_n(z_n) = 0, because z_{n−1} = z_n − 1/z_n. Hence Q(z_{n−1}) ⊆ Q(z_n) = K_n, with index at most 2.

2. **Irreducible mod 2.** Since r is odd, P_0 ≡ x + 1 (mod 2). So the reductions P̄_n are exactly the polynomials P̄_n of the case r = 1. The trace argument there shows that P̄_n is irreducible over F₂: the roots w_k with w_0 = 1 and w_k² + w_{k−1}w_k + 1 = 0 satisfy Tr_{F_k/F₂}(1/w_k) = 1 at every level.

   Hence P_n is irreducible over Q, [K_n : Q] = 2^n, [K_n : K_{n−1}] = 2, and 2 is inert in K_n (by Dedekind's criterion).

3. **Totally real.** Every root of z² − yz − 1 with y real is real, so K_n is totally real and a(n) = disc(K_n) > 0.

4. **Tower formula.** d_{K_{n+1}} = d_{K_n}²·N_{K_n/Q}(𝔡_{K_{n+1}/K_n}). Hence a(n)² | a(n+1), and every a(n) is odd. ∎

The quotients a(n+1)/a(n)² are 29, 5, 3341, 2987981, 2801811118061, …; the entry lists the second through fourth of these.

## Check

`scripts/top1000/check_a260844.py` (PARI via cypari2) checks the following:
- P_n is monic of degree 2^n and irreducible mod 2 for n ≤ 12, and totally real for n ≤ 9.
- z_n is a root of P_n for n ≤ 6.
- nfdisc reproduces a(1..4).
- Divisibility holds for all listed terms up to a(5).

## Suggested OEIS edit

Replace "Conjecture:" with: "a(n+1) is divisible by a(n)^2. Since 5 is odd, the minimal polynomial P_n(x) = x^(2^(n-1))*P_{n-1}(x-1/x), P_0 = x-5, is irreducible mod 2. So Q(f^(n)(5)) has degree 2^n over Q, each step is a quadratic extension, and the tower formula for discriminants gives the divisibility (see A260481)."
