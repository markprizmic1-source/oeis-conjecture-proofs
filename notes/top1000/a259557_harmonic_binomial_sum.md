# A259557 — Bala's harmonic-number sum for binomial(4n-1, 2n): proved

**Status:** proved, by differentiating a generalized Chu–Vandermonde identity.
**Check:** `scripts/top1000/check_batch2.py` verifies the identity in exact arithmetic for n = 1..60.

## Claim (P. Bala, Nov 27 2026)

For n >= 1, with H(m) = 1 + 1/2 + ... + 1/m,

    S(n) := Sum_{j=-n..n} C(2n, n+j)^2 * j * (H(n+j) - H(n-j)) = C(4n-1, 2n) = a(n).

## Proof

Use C(x, c) = Gamma(x+1)/(Gamma(c+1) Gamma(x-c+1)) for complex c. Since 1/Gamma is entire, this is an entire function of c. Pascal's rule C(x+1, c) = C(x, c) + C(x, c-1) holds identically. Induction on the integer N >= 0 then gives, for all complex x and c,

    (V)  Sum_{k=0..N} C(N, k) C(x, c - k) = C(x + N, c).

Fix n >= 1 and define, for complex e,

    f(e) = Sum_{k=0..2n} (k - n) C(2n, k) C(2n, 2n - e - k).

At e = 0 the summand with k = n + j is j C(2n, n+j)^2. Its derivative uses

    d/de C(2n, n - j - e) = C(2n, n - j - e) * (psi(n - j - e + 1) - psi(n + j + e + 1)),

whose value at e = 0 is C(2n, n-j) (H(n-j) - H(n+j)). Therefore f'(0) = -S(n).

Now evaluate f in closed form.
- From (V) with N = x = 2n and c = 2n - e: Sum_k C(2n,k) C(2n, 2n-e-k) = C(4n, 2n-e).
- Using k C(2n,k) = 2n C(2n-1, k-1) and then (V) with N = 2n-1: Sum_k k C(2n,k) C(2n, 2n-e-k) = 2n C(4n-1, 2n-1-e).

Hence

    f(e) = 2n C(4n-1, 2n-1-e) - n C(4n, 2n-e).

In general (d/de) C(N, M - e) at e = 0 equals C(N, M) (psi(M+1) - psi(N-M+1)). So:
- d/de C(4n-1, 2n-1-e) at 0 = C(4n-1, 2n-1)(psi(2n) - psi(2n+1)) = -C(4n-1, 2n-1)/(2n);
- d/de C(4n, 2n-e) at 0 = C(4n, 2n)(psi(2n+1) - psi(2n+1)) = 0.

So f'(0) = -C(4n-1, 2n-1) = -C(4n-1, 2n), which gives S(n) = C(4n-1, 2n). QED.

## Remark

The same differentiation trick turns any balanced Vandermonde-type sum into a harmonic-number identity. Other entries of Bala's "Sum C(2n,n+j)^2 j (H(n+j) - H(n-j))" family can be handled the same way.
