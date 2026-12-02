# A277506: maximal chains in the Hochschild lattices (Chapoton's conjecture)

**Bonus item.** Rank 1712, outside the top 1000.

**Status:** Chapoton's conjecture (Aug 2026) is proved. Along the way, the variant of the triword poset without the condition u₁ ≠ 2 is shown to have exactly k^k maximal chains.

Script: `scripts/top1000/check_a277506.py`.

## Statement

The Hochschild lattice Hoch(N) is the set Tri(N) of triwords u ∈ {0,1,2}^N, ordered componentwise (Combe; Mühle). A triword satisfies two conditions:

- **(T2)** u₁ ≠ 2;
- **(T3)** if u_i = 0, then u_j ≠ 1 for every j > i.

A277506 has e.g.f. 1/((1+W(−x))(1−x)), so a(n) = Σ_{k=0}^{n} (n!/k!)·k^k. F. Chapoton conjectured that a(n) is the number of maximal chains of Hoch(n+1). For example, Hoch(2) is the pentagon, which has 2 maximal chains.

## Proof

**1. Covers raise one coordinate.** Let u < v. Take the first index i with u_i < v_i, and raise u_i one step:

- from 1 to 2;
- from 0 to 1, if all earlier coordinates are nonzero;
- from 0 to 2, otherwise.

The result w is still a triword and satisfies u < w ≤ v. So every cover changes exactly one coordinate.

Concretely:

- A coordinate that is the first zero (all earlier coordinates nonzero) moves 0 → 1.
- A 1 moves 1 → 2.
- Any other zero moves 0 → 2 directly, since value 1 is forbidden there.

**2. Events.** Call coordinate j a *record* if every coordinate i < j became nonzero before j did. In a maximal chain:

- a record j has two events, A_j (0 → 1) and later B_j (1 → 2);
- a non-record j has one event, J_j (0 → 2).

In Hoch(N), coordinate 1 has only A₁, because of (T2).

**3. Hoch reduces to Tri′.** Let Tri′(k) be the poset without (T2), and let D(k) be its number of maximal chains. Consider a chain in Hoch(N) and look at the time of A₁.

- Before A₁, coordinate 1 is 0, so only jumps occur. They involve some set S ⊆ {2, …, N}, taken in any of |S|! orders.
- After A₁, the coordinates outside S run exactly a Tri′-process. Coordinate 1 and the jumped coordinates are nonzero and never equal 1, so they impose no constraints.

Hence C(N) = Σ_s C(N−1, s)·s!·D(N−1−s), which in e.g.f. form reads

Σ_N C(N)·x^{N−1}/(N−1)! = (1/(1−x))·Σ_k D(k)·x^k/k!.

**4. D(k) = k^k.** In Tri′(k), list the coordinates in the order c₁, …, c_k in which they become nonzero. Coordinate c_q is a record exactly when c_q is a right-to-left minimum of this sequence.

Given the order, the chains correspond to the ways of inserting each B after its A. Insert the B's in order of decreasing time. The record at time q_i (the i-th of r records) then has k − q_i + 1 + (r − i) slots.

Now build the sequence from the right, choosing at each length ℓ the relative rank of the new first element. That element is a record (rank 1) with weight ℓ + m, where m is the number of records so far. Otherwise there are ℓ − 1 choices, each of weight 1.

Track records with a variable y, writing W_ℓ(y) for the weighted count after ℓ steps. The recursion is

W_ℓ(y) = [(ℓ−1) + ℓy + y²∂_y]·W_{ℓ−1}(y), with W₀ = 1, and D(k) = W_k(1).

For F(x, y) = Σ W_ℓ·x^ℓ/ℓ! this is the PDE

(1 − x − xy)·F_x = yF + y²·F_y, with F(0, y) = 1.

The PDE determines the coefficients uniquely. Solving by characteristics gives F = 1/(y·w), where (1−w)·e^w = (x − 1 + y)·e^{1/y}/y. This solution is analytic near (x, y) = (0, 1), and the script checks the PDE symbolically.

At y = 1 the defining equation becomes (1−w)·e^w = e·x. Writing w = 1 − T gives T·e^{−T} = x, so T is the tree function and

Σ_k D(k)·x^k/k! = 1/(1 − T(x)) = Σ_k k^k·x^k/k!.

**5. Conclusion.** Since T(x) = −W(−x),

Σ_n C(n+1)·x^n/n! = 1/((1−x)(1+W(−x))),

which is the e.g.f. of A277506. So C(n+1) = a(n). ∎

## Checks

- Brute force over the posets gives the maximal-chain counts of Hoch(N) for N ≤ 8 (1, 2, 8, 51, 460, 5425, 79206, 1377985) and of Tri′(k) for k ≤ 7 (k^k).
- Every cover changes exactly one coordinate, and |Hoch(N)| = 2^{N−2}(N+3).
- The record/slot event model gives k^k for k ≤ 7.
- W_k(1) = k^k for k ≤ 15.
- The characteristic solution satisfies the PDE (symbolic residual 0).
