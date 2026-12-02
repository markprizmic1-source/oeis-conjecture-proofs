# A330445: a(n) ~ (n−1)!/log(2)^{n−1}

**Bonus item.** Rank 2610, outside the top 1000.

**Status:** The conjecture is proved, with relative error O(n^{−1/6}·log n). Convergence is slow: the ratio still fluctuates by about 6% at n ≈ 100–400.

Script: `scripts/top1000/check_a330445.py`.

## Statement

The e.g.f. is F(x) = Σ_{k≥1} log(1 + (e^x − 1)^k)/k. The conjecture is a(n) ~ (n−1)!/(log 2)^{n−1}.

The usual singularity analysis does not apply directly. As a function of u = e^x − 1 the series has a natural boundary on |u| = 1, and that boundary passes through the dominant point x = log 2. So the proof goes through the coefficients instead.

## Proof

**1. Exact formula.** Expand log(1 + v) = Σ_j (−1)^{j−1}v^j/j with v = u^k, and collect powers of u. This gives F = Σ_m δ(m)·u^m/m, where δ(m) = Σ_{j|m} (−1)^{j−1} is the number of odd divisors of m minus the number of even divisors. Since n!·[x^n](e^x − 1)^m = m!·S(n, m),

a(n) = Σ_m δ(m)·g(m), with g(m) = (m−1)!·S(n, m) and h(m) = m·g(m) = m!·S(n, m).

**2. Main term.** Let G = Σ_m g(m) = n!·[x^n](−log(2 − e^x)). This function has its dominant singularity at x = log 2, of type −log(1 − x/log 2). The other singularities, log 2 + 2πik, lie farther out. Hence

G = (n−1)!·(log 2)^{−n}·(1 + O(r^n)) for some r < 1.

So log 2·G = (n−1)!/(log 2)^{n−1}·(1 + O(r^n)).

**3. The remainder.** Let E = Σ_m (δ(m) − log 2)·g(m) and D(M) = Σ_{m≤M} δ(m) − M·log 2. Write T(x) = Σ_{k≤x} d(k) for the divisor summatory function. Since Σ_{m≤M} δ(m) = T(M) − 2T(M/2), Voronoi's bound Δ(x) = O(x^{1/3}·log x) gives D(M) = O(M^{1/3}·log M).

Abel summation then gives |E| ≤ max_{m≤n} |D(m)|·TV(g), where TV(g) = Σ_m |g(m+1) − g(m)| is the total variation of g. Three facts control TV(g):

- **Log-concavity.** The Fubini polynomials Σ_m m!·S(n, m)·x^m have only real zeros (Brenti). So h is log-concave, and the number of blocks of a uniformly random ordered set partition of [n] is a sum of independent Bernoulli variables.
- **Concentration.** That number of blocks has mean about n/(2·log 2) and variance σ² ≍ n. So max h = O(H/√n), where H = Σ_m h(m). By a Chernoff bound, the part of h with m < n/10 is O(H·e^{−cn}).
- **Bound.** Splitting the sum at m = n/10 gives TV(g) = O(max h/n + H/n² + H·e^{−cn}) = O(H/n^{3/2}).

Since G ≥ H/n,

|E|/G = O(n^{1/3}·log n · n · n^{−3/2}) = O(n^{−1/6}·log n) → 0.

**4. Conclusion.** a(n) = log 2·G + E = (n−1)!/(log 2)^{n−1}·(1 + O(n^{−1/6}·log n)). ∎

## Checks

- The exact formula reproduces the data a(1..12).
- The script computes the ratio a(n)/((n−1)!/log(2)^{n−1}):

  | n | ratio |
  |---|---|
  | 50 | 1.063 |
  | 100 | 0.944 |
  | 200 | 0.944 |
  | 300 | 0.939 |
  | 420 | 0.993 |

  These slow oscillations come from δ(m) averaged over a window of width about √n.
- |Σ_{k≤m} δ(k) − m·log 2| ≤ 1.6·m^{1/3} for all m ≤ 2·10⁵.
