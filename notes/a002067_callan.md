# A002067: Callan's Hafnian and Dyck-path conjectures

**Not new.** Sorry-free Lean proofs already exist in [lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents) (`proofs/oeis-a002067.lean`). They were adapted from The Omega Institute's [trureturing](https://github.com/The-Omega-Institute/trureturing) (`PerfectMatchings/CallanA002067Dyck.lean`, `CallanA002067Hafnian.lean`). We found them after finishing. Below is a short independent proof. We make no priority claim.

Let a(0) = 1 and a(n) = Σ_{k=0}^{n−1} C(2n,2k) a(k) a(n−k−1), so a = 1, 1, 7, 127, 4369, … D. Callan (2017) conjectured two descriptions of a(n):
1. a(n) = Hf(u(i,j)), with u(i,j) = i for 1 ≤ i < j ≤ 2n. Equivalently, a(n) is the sum over perfect matchings of [2n] of Π_{pairs {i<j}} i.
2. a(n) is the total weight of Dyck n-paths, where each upstep contributes (its position) × (the height of its upper end).

## Step 1: the Hafnian counts increasing triangular cacti
Take an increasing rooted triangular cactus on labels {0, …, 2n}, rooted at 0.
- Each triangle has a parent vertex v and two other vertices {i < j} with v < i.
- Map the cactus to (M, φ), where M is the matching formed by the pairs {i, j}, and φ sends each pair to its parent v ∈ {0, …, i−1}.
- This map is a bijection. Parents strictly decrease toward 0, so every choice of φ gives a valid cactus.
- A pair {i < j} has exactly i possible parents. Hence #cacti = Σ_M Π i = Hf.

## Step 2: the cacti are counted by a(n)
- By the symbolic method for increasing structures, the e.g.f. B of cacti counted by nodes satisfies B′ = exp(B²/2), with B(0) = 0.
- Let y = B and Y = ∫₀ y. The recurrence for a(n) is exactly the coefficient form of A = 1 + A·Y, where A = Σ a(n)x^{2n}/(2n)!. This determines A.
- Put u = y′ − 1 − y′Y. Since y″ = y y′², we get u′ = y y′·u. With u(0) = 0, this gives u ≡ 0.
- So y′ = A, and the number of cacti on 2n+1 nodes is a(n). This proves (1).

## Step 3: the Hafnian equals the Dyck weight
- Write the openers of a matching as a(1) < … < a(n). These are exactly the upstep positions of a Dyck path, since a(i) ≤ 2i−1.
- Exactly Π(2i − a(i)) matchings have a given opener set. To see this, assign closers from the largest opener down: there are 2i − a(i) free elements above a(i). This is Callan's Proposition 1 in arXiv:0906.1317.
- The height after the i-th upstep is 2i − a(i). So Hf = Σ_paths Π a(i)(2i − a(i)), which is the Dyck weight. This proves (2). ∎

## Checks
`scripts/a002067.py` confirms that the recurrence, the brute-force Hafnian, the Dyck weight, and the ODE coefficients agree for n ≤ 7.
