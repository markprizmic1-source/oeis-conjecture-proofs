# Legendre/Kummer parity batch: A361033, A361034, A361035, A000139, A007228

Notation: s(m) is the binary digit sum. Legendre's formula gives v₂(m!) = m − s(m).

### A361033, A361034, A361035
Here a(n) = K·(4n)!/(n!·(n+j)!³), where K = 3, 2520, 9979200 for j = 1, 2, 3. The 2-adic valuations of K are 0, 3, 6, i.e. 3(j−1).

  v₂(a(n)) = 3(j−1) + (4n − s(n)) − (n − s(n)) − 3(n + j − s(n+j)) = 3(s(n+j) − 1).

So a(n) is odd iff n + j is a power of 2. This gives the three conjectures: n = 2^k − 1, 2^k − 2, 2^k − 3. ∎

### A000139: a(n) = 2(3n)!/((2n+1)!(n+1)!)
**Conjecture (Bala).** a(n) is odd iff n ∈ A022341 = {4m+1 : m fibbinary}.

**Proof.** Using s(2n+1) = s(n) + 1:

  v₂ = 1 + (3n − s(3n)) − (2n+1 − s(n) − 1) − (n+1 − s(n+1)) = s(n) + s(n+1) − s(3n).

Let t = v₂(n+1), the number of trailing 1s of n, so s(n+1) = s(n) + 1 − t. Let c = s(n) + s(2n) − s(3n) be the number of carries in n + 2n. Then v₂ = c + 1 − t. Now split by t.
- *t = 0 (n even).* v₂ ≥ 1.
- *t ≥ 2.* The low t + 1 binary positions of n + 2n already produce carries at positions 1, …, t. So c ≥ t and v₂ ≥ 1.
- *t = 1.* v₂ = c, which is 0 iff n and 2n have disjoint binary supports, i.e. n is fibbinary. An odd fibbinary n is ≡ 1 (mod 4). ∎

### A007228: a(n) = 3·C(4n, n)/(n+1)
**Conjecture (Bala).** For n ≥ 1, a(n) is odd iff n = 4m + 3 with C(4m+3, m) odd (m ∈ A263133).

**Proof.** v₂(C(4n, n)) is the number of carries in n + 3n, which equals s(n) + s(3n) − s(4n) = s(3n). So v₂(a(n)) = s(3n) − v₂(n+1). Let t = v₂(n+1). The proof splits by t.
- *t = 0, n ≥ 1.* v₂ = s(3n) ≥ 1.
- *t = 1.* Write n = 2u + 1 with u even. Then s(3n) = s(3u+1) + 1 ≥ 2, so v₂ ≥ 1.
- *t ≥ 2.* Then n = 4M + 3, and we compare with C(4M+3, M):
  - v₂(C(4M+3, M)) = s(M) + s(3M+3) − s(4M+3) = s(3M+3) − 2.
  - s(3n) = s(12M + 9) = s(3M+2) + 1.
  - Since x − 1 lowers the digit sum by 1 − v₂(x), s(3M+2) = s(3M+3) − 1 + v₂(M+1).
  - v₂(n+1) = 2 + v₂(M+1).

  Hence v₂(a(4M+3)) = s(3M+3) − 2 = v₂(C(4M+3, M)). ∎

All five statements were checked by direct computation for n < 300 (n < 600 for A000139 and A007228), and against the OEIS data.
