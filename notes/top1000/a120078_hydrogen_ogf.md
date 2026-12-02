# A120078 and A027451: the denominators A(n) = (lcm(1..n)/n)²

**Sequences.**
- A120078 (rank 97 in the December 2026 ranking) is the coefficient triangle of the numerator polynomials in the column o.g.f.s of the hydrogen-spectrum rationals 1/n² − 1/m² (A120072/A120073).
- A027451 is the diagonal of A027447. A027447 lists the numerators of A³, where A[i, j] = 1/i for j ≤ i, with each row written over its least common denominator.

**Conjectures.**
1. A120078: the o.g.f.s have the form G(x, n) = −dilog(1−x) + x·P(n, x)/(A(n)·n²·(1−x)), with A(n) = 1, 1, 4, 9, 144, 100, 3600, … "conjectured to be A027451(n)".
2. A120078: the signed row sums are conjectured to equal A027451(n).
3. A027451 states a(n) = (lcm(1..n)/n)² (Meijer), with no proof given.
4. A027451, comment: "It appears that a(n) = denominator of n²·Σ_{k=1..n} 1/k²" (Detlefs).

**Status.**
- 1 and 2 are **proved**.
- Meijer's formula 3 is **proved**; 1 and 2 rest on it.
- Detlefs's guess 4 is **false**. The first counterexample is n = 11: the denominator of 121·H_11^(2) is 1270080, while A027451(11) = 6350400.

## Proofs

**The o.g.f.** Fix n and write f(k) = 1/k² − 1/(k−1)². Then

Σ_{m>n} (1/n² − 1/m²) xᵐ = −Li₂(x) + Σ_{m≤n} xᵐ/m² + x^{n+1}/(n²(1−x)).

Over the common denominator 1 − x, the rational part is x·(1 + Σ_{k=2..n} f(k)x^{k−1})/(1 − x): the x^{n+1} terms cancel, and the rest telescopes.
- In lowest terms f(k) = −(2k−1)/(k(k−1))², because 2k − 1 is prime to both k and k − 1.
- lcm_{2≤k≤n} k(k−1) = lcm(1..n). The factors k and k − 1 are coprime, and k = p^e attains each prime power p^e ≤ n.
- So the least common denominator of 1, f(2), …, f(n) is lcm(1..n)².

Hence P(n, x) = lcm(1..n)²·(1 + Σ f(k)x^{k−1}) is exactly the triangle's row (this is Greubel's formula), and A(n)·n² = lcm(1..n)². The signed row sum lcm(1..n)²·(1 + Σ_{k=2..n} f(k)) telescopes to lcm(1..n)²/n². So both conjectures follow from

  **A027451(n) = (lcm(1..n)/n)².**

**Meijer's formula.**
1. *Row n of A³.* (A³)[n, j] = S_j/n, where S_j = Σ_{j≤k≤i≤n} 1/(ik). The diagonal entry is 1/n³. So A027451(n) = L_n/n³, where L_n is the least common denominator of S_1/n, …, S_n/n.
2. *Upper bound.* Every term 1/(ik) has denominator dividing lcm(1..n)², so L_n divides n·lcm(1..n)².
3. *Lower bound.* Take a prime p ≤ n and let p^e ≤ n < p^{e+1}, c = ⌊n/p^e⌋ (so 1 ≤ c < p), and j = c·p^e. Among the terms of S_j, only i = k = c·p^e has p-adic valuation −2e: every other pair contains a factor in (cp^e, n], which is not divisible by p^e. So v_p(S_j) = −2e, and the denominator of S_j/n has p-exponent 2e + v_p(n).
4. *Conclusion.* This holds for every prime p ≤ n, so L_n = n·lcm(1..n)² and A027451(n) = (lcm(1..n)/n)². ∎

**Why Detlefs's guess fails.** In H_n^(2) the terms with p-adic valuation −2e sum to p^{−2e}·Σ_{a≤c} 1/a², which can vanish modulo p.
- For p = 5 and c = 2 we get 1 + 1/4 = 5/4. Hence v_5(H_11^(2)) = −1, while v_5(A027451(11)) = 2.
- The failures for n < 50 are n = 11–14, 21–27 and 43–49.

## Check

`scripts/top1000/check_a120078_a027451.py` checks the following:
- L_n = n·lcm(1..n)² and A027451's data, for n ≤ 60;
- the rows of A120078, their least common denominator, the signed row sums and the o.g.f. identity, as power series, for n ≤ 12;
- the list of failures of Detlefs's guess.

## Suggested OEIS edits

- **A120078:** replace "conjectured to be A027451(n)" (twice) by statements: A(n) = lcm(1..n)²/n² = A027451(n), and the signed row sums telescope to A027451(n). Link this note.
- **A027451:** add a proof reference for a(n) = (lcm(1..n)/n)². Change Detlefs's comment to: "a(n) = denominator of n²·Sum_{k=1..n} 1/k² fails first at n = 11 (1270080 vs 6350400)."
