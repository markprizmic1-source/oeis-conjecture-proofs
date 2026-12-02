# A232820: Im Σ (a+bi)^{4n} = 0

**Bonus item.** Rank 1223 in the December 2026 ranking, so outside the top 1000.

**Sequence.** a(n) = Im S(n), where S(n) = Σ_{1≤a,b≤n} (a + b·i)^n. The real parts are A232819. The square {1..n}² is confirmed by the data: the script reproduces every listed term of both sequences with this square.

**Conjecture (in the entry, M. Marcus).** a(4n) = 0.

**Status.** Proved below, together with three companion identities.

## Proof

The map z = a + bi ↦ b + ai = i·z̄ is a bijection of the square {a + bi : 1 ≤ a, b ≤ n} onto itself. Hence

  S(n) = Σ (i·z̄)^n = i^n · conj(S(n)).

Write S(n) = u + iv and read off the four residues of n mod 4:
- **n ≡ 0:** S = S̄, so v = 0. This is the conjecture, a(4n) = 0.
- **n ≡ 2:** S = −S̄, so u = 0. This is the existing formula A232819(4n+2) = 0.
- **n ≡ 1:** S = i·S̄ gives u = v, so a(4n+1) = A232819(4n+1).
- **n ≡ 3:** S = −i·S̄ gives u = −v, so a(4n+3) = −A232819(4n+3). ∎

## Check

`scripts/top1000/check_a232820.py` computes S(n) exactly for n ≤ 60. It reproduces the data of A232819 and A232820 and confirms all four relations.

## Suggested OEIS edit

Replace "Conjecture: a(4n) = 0" by: "a(4n) = 0, a(4n+1) = A232819(4n+1), a(4n+3) = −A232819(4n+3), because the square is invariant under z → i·conj(z), so S(n) = i^n·conj(S(n))."
