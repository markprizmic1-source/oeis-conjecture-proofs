# Bala's fractional factorial ratios (thirds, quarters, fifths)

**Proved so far** (integral for every n ≥ 0):
- **A276101**: (10n)!(n/3)!/((5n)!(10n/3)!(2n)!), which the entry calls only conjecturally integral.
- **A295477, the n/4 conjecture**: (6n)!(n/4)!/((3n)!(2n)!(5n/4)!).
- **A295437, the n/3 conjecture**, which is the same ratio as A364172: (6n)!(n/3)!/((3n)!(2n)!(4n/3)!).
- **A295445**: (6n)!(2n/3)!/((3n)!(2n)!(5n/3)!).

**Still running:** A276102, A295458 (n/3), A295460 (n/4). (A295456 n/3 is done; see the output below.) Results will be appended below.

## Method
The scripts are `scripts/dec2026/qfrac_factorial_prover.py` and `run_qfrac.py`.

**Setup.** Let Q be the lcm of the denominators and write n = Qk + s. Each term becomes Γ(x+1) with x = ak + b + r/q, where gcd(r, q) = 1. The Γ(r/q + 1) constants cancel because the multisets of fractional parts on the two sides match; the script asserts this. Write m = ak + b. Then

  Γ(x+1)/Γ(r/q+1) = q^{−m}·Π_{j=1}^{m}(qj + r).

**Primes p not dividing q.** Then v_p(Π_{j≤m}(qj + r)) = Σ_i (⌊m/p^i⌋ + [m mod p^i ≥ c_i]), where c_i = (−r/q) mod p^i. Write c_i = p^i when this residue is 0.

The p-adic number −r/q has a purely periodic digit block: the digits of r(p^T − 1)/q, where T = ord_q(p). The terms ⌊m/p^i⌋ are handled by the carry recursion of the half-integer prover. The comparison [m mod p^i ≥ c_i] is tracked from the least significant digit up, as a two-state flag.

All of this is a finite automaton on the base-p digits of k. As before, digit classes make each prime cheap, and the exact minimum valuation over all k comes from min-plus relaxation.

**Primes p dividing some q_t.** Those terms contribute exactly −v_p(q_t)·m_t, which is linear in k. The remaining terms are handled either by the automaton, or by explicit Legendre bounds together with a direct check of all small k.

**All large primes.** Every threshold in the digit classes has the form (αp + β)/a, with α and β depending only on p mod M, where M = lcm(a_t, q_t). So past an explicit P₁ the automaton depends only on p mod M. Every prime p ≤ P₁ is checked, and for p > P₁ one prime is checked in each reduced residue class.

**Validation.**
- On test ratios the automaton's minima agree with brute-force minima over k < 200.
- Non-integral control ratios are rejected (negative cycle).
- All eight target ratios are integers for n < 90 by exact arithmetic.

## Output
```
A276101 PROVED {0: (237600, 30, 8, []), 1: (972000, 30, 8, []), 2: (1188000, 30, 8, [])}
A295477 (n/4) PROVED {0: (124416, 120, 32, []), 1: (663552, 120, 32, []), 2: (368640, 120, 32, []), 3: (884736, 120, 32, [])}
A295437/A364172 (n/3) PROVED {0: (54432, 36, 12, []), 1: (225504, 36, 12, []), 2: (272160, 36, 12, [])}
A295445 (n/3) PROVED {0: (54432, 90, 24, []), 1: (225504, 90, 24, []), 2: (272160, 90, 24, [])}
A295456 (n/3) PROVED {0: (237600, 60, 16, []), 1: (972000, 60, 16, []), 2: (1188000, 60, 16, [])}
```

Note: all of these variants are also covered by the general Theorem A in notes/bala_fractional_factorials.md and by the Lean proofs in open-math-agents. The automaton runs are an independent cross-check.
Each entry is keyed by s = n mod Q and lists (P₁, M, number of residue classes, failures); every failure list is empty.
