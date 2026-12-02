# A298826 (and A298825) — the closed form behind the conjectures

**Status:** settled. The entry lists conjectures by D. Suteu, M. Granvik, R. Oudra, S. F. Clark, V. Kotesovec and W. Schulte, and A298825 repeats one of them. All but one are true; they follow from the closed form below. Granvik's longer "conjectured formula" with b(n) = 4·A056911(n) is false for every choice of its constant.

## Definition, unwound

From A298674/A298825: T(n,k) = Σ_{j|n, j|k} μ(j) j, A298825(n) = Σ_{j=1..n} Σ_{d|n} T(j,d)·T(j+2, n/d), and a(n) = A298825(n)/n.

## Theorem

a is multiplicative, with a(2^e) = e − 1 and a(p^e) = 1 − e for odd primes p (e ≥ 1). Its Dirichlet series is

  Σ a(n) n^{−s} = ζ(s)² · (1 − 2·2^{−s} + 2·4^{−s}) · Π_{p odd} (1 − 2p^{−s}).

## Proof

Fix d | n and put d′ = n/d. The map j ↦ T(j,d)·T(j+2,d′) has period lcm(d, d′), which divides n, so (1/n)Σ_{j=1..n} is the average over one period. Expand T(j,d) = Σ_{e|d, e|j} μ(e)e and T(j+2,d′) = Σ_{f|d′, f|j+2} μ(f)f.

The congruences j ≡ 0 (mod e) and j ≡ −2 (mod f) are solvable iff gcd(e,f) | 2, and then they hold on a fraction 1/lcm(e,f) of residues. So the average is Σ_{e|d, f|d′} μ(e)μ(f) gcd(e,f)·[gcd(e,f) | 2]. Writing d = eu and d′ = fv,

  a(n) = Σ_{e·u·f·v = n} μ(e)μ(f) w(gcd(e,f)),  w(1) = 1, w(2) = 2, w(g) = 0 otherwise.

So a = 1 ∗ 1 ∗ G with G(m) = Σ_{ef=m} μ(e)μ(f)w(gcd(e,f)). Here w is multiplicative on squarefree arguments, so G has an Euler product:

* at odd p (e_p, f_p not both 1): 1 − 2p^{−s};
* at p = 2: 1 − 2·2^{−s} + 2·4^{−s}.

Multiplying by ζ(s)² gives local series (1−2X)/(1−X)² = Σ_k (1−k)X^k at odd p, and (1 − 2X + 2X²)/(1−X)², whose coefficients are 1, 0, 1, 2, …, e−1, …, at p = 2. ∎

## Consequences: the conjectures in the entry

* **Schulte:** a(p^e) = (−1)^p (e−1). True; this is the theorem.
* **Suteu:** a(n) = (−1)^{n+1} Σ_{d|n} A076479(d). True, because Σ_{d|n} (−1)^{ω(d)} = Π(1 − e_p) and the sign (−1)^{n+1} converts the factor 1 − e at p = 2.
* **Oudra:** a(n) = (−1)^{n+1} Σ_{d|n} μ(d)τ(d)τ(n/d). True; the local factor is τ(p^e) − 2τ(p^{e−1}) = 1 − e.
* **Granvik's and Clark's Dirichlet g.f.s.** Both equal the series above. At p = 2, (1 − 2^{1−s})(1 + 2^{1−s}/(2^s − 2)) = 1 − 2^{1−s} + 2^{1−2s}.
* **Kotesovec:** |a(n)| = A361430(n). True.
* **Granvik:** a(n) ≠ 0 exactly when n is powerful (A001694). True; the same holds for A298825.
* **Granvik:** Σ_{n≤k} a(n)/n converges. True. Since a is supported on powerful numbers and |a(n)| ≤ τ(n), the series converges absolutely, to the Dirichlet series at s = 1:

  Σ a(n)/n = 2 Π_{p≥3} p(p−2)/(p−1)² = 2C₂ = 1.32032367…,

  twice the twin prime constant. This matches the heuristic in the comments and Granvik's numerical 1.31897 at k = 30000.
* **Granvik's formula** "c(n) = τ(n)μ(n) + [n ∈ 4·A056911]·λ(n)·2/3, a = c ∗ τ" is **false**. For n = 4 it gives −1/3, whereas a(4) = 1. Replacing 2/3 by any constant κ does not help: n = 4 forces κ = 2, and then n = 12 gives 2 ≠ 0 = a(12).

## Verification

`scripts/top1000/check_a298826.py` computes a(n) from the matrix definition for n ≤ 400. It checks the closed form, every conjecture above, and the failure of the c(n)-formula. It also compares the partial sums with 2C₂.
