# A205497 family (zig-zag Eulerian numbers): column g.f.s, ratio limits, and two formula typos

**Bonus item.** These entries rank 1439–2806 in the open-problem list, so they sit outside the top 1000. They were settled in the same run.

**Status:** A205495 proved; A205496 g.f. corrected (2 coefficients); A205497 Conj. 5.4 corrected (sign of x^14); rest prior art.

| Entry | Rank | Status |
|---|---|---|
| A205495 | 1439 | **Proved**: Conjectures 1 and 2 hold. |
| A205496 | 1440 | **Corrected**: the printed g.f. has two wrong numerator coefficients. With them fixed, Conjectures 1 and 2 hold. |
| A205492 | 1555 | Prior art: column 2 is treated by Xin and Zhong (2023). Re-verified here. |
| A205493 | 2577 | Prior art: column 3 is treated by Xin and Zhong (2023). Data re-verified here. |
| A205497 | 2806 | **Corrected**: the column-3 g.f. in %F Conjecture 5.4 has a sign error. Conjectures 1–4 are prior art. |

Script: `scripts/top1000/check_a205497_family.py`. Independent check: `scripts/top1000/zigzag_dp.py`.

## Setting

Let Z_N be the zig-zag poset p₁ < p₂ > p₃ < p₄ > ⋯ with the natural labelling (minimal elements first). Its P-Eulerian polynomial is

W(Z_N, x) = Σ_k T(N,k) x^k.

T(N,k) is the A205497 triangle, as identified in K. Petersen's 2024 comment in that entry. Jeffery's array is M_{n,k} = T(n+k+2, k).

The conjectures concerned are:

- a(n) = M_{n,k} = M_{k,n}, for k = 2, 3, 5, 6 (A205492, A205493, A205495, A205496);
- lim a(n+1)/a(n) = U_k(cos(π/(2k+3))), stated in the w = 2cos(π/(2k+3)) forms printed in those entries;
- the explicit rational g.f.s printed in A205492 %N, A205495 %F, A205496 %F and A205497 %F 5.1–5.5.

## Prior art

- **Symmetry M_{n,k} = M_{k,n}.** This is the palindromicity of W(Z_N). It holds because Z_N is graded: Stanley, *Ordered structures and partitions* (1972). See also Lee and Ju, arXiv:1503.05658 (2015), and Petersen and Zhuang, *Zig-zag Eulerian polynomials*, Europ. J. Combin. 124 (2025), which gives γ-nonnegativity via Brändén.
- **The general column-g.f. structure and the limit.** G. Xin and Y. Zhong, *Proving some conjectures on Kekulé numbers for certain benzenoids by using Chebyshev polynomials*, Adv. Appl. Math. (2023), arXiv:2201.02376, Section 5. This covers A205497 Conjectures 1–4 and columns 0–4. Their symmetry proof is a sketch, and their limit is written with an index slip, π/(2m+1).
- **Not covered by that work.** It does not name A205492–A205496 and does not treat columns 5 and 6. The two typos below are, as far as we can tell, new.

## Proof

**1. Stanley's formula.** For any naturally labelled poset P with p elements,

Σ_{m≥0} Ω(P, m+1) x^m = W(P,x)/(1−x)^{p+1}.

Hence T(N,k) = Σ_{j=0}^{k} (−1)^j C(N+1, j) Ω(Z_N, k+1−j).

**2. Transfer matrix.** Ω(Z_N, m) counts weak zig-zag words w₁ ≤ w₂ ≥ w₃ ≤ ⋯ over [m]. Replace each even-position letter w by m+1−w. This is a bijection onto the words over [m] whose adjacent letters sum to at most m+1. So

Ω(Z_N, m) = 1ᵀ J_m^{N−1} 1,

where J_m[a][b] = [a+b ≤ m+1] is the "unit-primitive" matrix. It follows that

G_m(x) := Σ_N Ω(Z_N, m) x^N = 1 + x·1ᵀ(I − xJ_m)^{−1}1,

whose denominator is P_m(x) = det(I − xJ_m).

*Aside.* With A050446's 0-based column index this gives T(n,m) = #{words over [m+1] with adjacent sums ≤ m+2}. That is J. T. Rascoe's 2025 conjecture in A050446 after the shift m → m+1; read literally, it fails at m = 0.

**3. Column g.f.s.** Using Σ_N C(N+1, j) c_N x^N = (x^{j−1}/j!) D^j[x·C(x)], we get

Σ_N T(N,k) x^N = Σ_j (−1)^j (x^{j−1}/j!) D^j[x·G_{k+1−j}(x)].

So the column-k g.f. of M has denominator ∏_{m=1}^{k+1} P_m^{k+2−m}, of degree C(k+3, 3) = A000292(k+1). This is A205497 Conjecture 4(i).

The script computes these g.f.s exactly for k = 0..6 and compares them, as exact rational-function identities, with every printed g.f. Results:

- **Exact matches:** A205497 %F 5.1, 5.2, 5.3 (= A205492), 5.5, and A205495 %F.
- **A205497 %F 5.4 (column 3 = A205493):** the last numerator term must be **+x^14**, not −x^14. As printed, the formula gives a(14) = 546629052. A205493's own data has a(14) = 546629054.
- **A205496 %F:** two numerator coefficients have each lost a digit.
  - x^16: −283356562 should be **−2833562562**.
  - x^32: −242841325861 should be **−2427841325861**.
  - As printed, the g.f. departs from the data at a(16): it gives 9195467213453238 instead of 9195464663247238.
  - With both fixes it is exactly Σ_n M_{n,6} x^n. All 19 data terms equal M_{n,6}.
- **Numerator degree.** deg G_n = (n−1)(n+3)(n+4)/6 = A005586(n−1) for n ≤ 6. A205497 Conjecture 4(ii) writes A005586(n); Xin and Zhong note the same shift.

**4. Ratio limits.** Write J_m = U·R, where U is the upper-triangular all-ones matrix and R is the reversal. Then J_m^{−1} = R(I−S), with S the superdiagonal shift, and

(J_m^{−1})² = (I−Sᵀ)(I−S) = tridiag(−1; 1, 2, …, 2; −1).

Take the vector with entries v_i = cos((i−½)θ). The first row of the matrix acts like a mirror boundary condition and the last row like a zero boundary condition. So the eigenvalues are 4 sin²((2j−1)π/(4m+2)), for j = 1..m.

J_m is symmetric and primitive. Its eigenvalues therefore have the distinct moduli 1/(2 sin((2j−1)π/(4m+2))), and its Perron root is

ρ_m = 1/(2 sin(π/(4m+2))) = U_{m−1}(cos(π/(2m+1))).

This increases strictly with m.

In step 1, with N = n+k+2:

- The j = 0 term is 1ᵀJ_{k+1}^{N−1}1. It equals (1·u)² ρ_{k+1}^{N−1}(1+o(1)), where u is the positive unit Perron vector.
- The other terms are O(N^j ρ_{k+1−j}^N), which is o(ρ_{k+1}^N).

Hence M_{n+1,k}/M_{n,k} → ρ_{k+1} = U_k(cos(π/(2k+3))). This is A205497 Conjecture 3 for every k.

For k = 2, 3, 5, 6, put w = 2cos(π/(2k+3)). The Chebyshev expansions give the printed constants:

- U₂ = w² − 1
- U₃ = w³ − 2w
- U₅ = w⁵ − 4w³ + 3w
- U₆ = w⁶ − 5w⁴ + 6w² − 1

The script also checks numerically that a(401)/a(400) agrees with each constant to 12 digits.

**5. Symmetry.** M_{k,n} = T(N, n) = T(N, N−2−k) = T(N, k) = M_{n,k}, by the palindromicity cited above. The script illustrates this for N ≤ 30.

## Checks

- Stanley's formula plus the transfer matrix reproduce brute-force W(Z_N) for N ≤ 8.
- A separate dynamic program over order ideals counts linear extensions by descents directly. It agrees for every N ≤ 22. This covers a(14) of A205493 (T(19,3) = 546629054) and A205496 through a(14).
