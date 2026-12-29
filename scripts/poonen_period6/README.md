# Poonen's conjecture for period 6: the computation

Code for `paper/poonen_period6.pdf`. The paper shows L'''(J,1) ≠ 0, where J is the Jacobian of Stoll's genus-4 curve X₀^dyn(6). Together with Stoll (2008) and two Lean theorems of December 2026, this shows that no rational number has exact period 6 under x ↦ x² + c (c ∈ Q).

| File | What it does |
|---|---|
| `count_fp.c` | #C(F_p) for every prime 3 ≤ p ≤ M, using Stoll's bidegree-(3,3) model |
| `lvalue.py` | Counts over F_{p^k} (k = 2, 3, 4) in PARI/GP, the Dirichlet coefficients a_n for n ≤ 60000, a rigorous enclosure of Λ'''(1) and Λ'(1), and the functional-equation tests |
| `lvalue_output.txt` | Output of a full run |

Run:

```
gcc -O2 -o count_fp count_fp.c && ./count_fp 60000 > N1_upto_60000.txt   # about 4 minutes
pip install python-flint cypari2
python3 lvalue.py                                                        # about 10 minutes
```

Checks built in:
- The counts over F_p agree with brute force for p ≤ 200, and the C and PARI counts agree for p ≤ 150.
- The L-polynomials at p = 5 and 7 equal Stoll's.
- Every a_p satisfies the Weil bound.
- The residue formula for the kernel agrees with direct rigorous contour integration.

Result (ball arithmetic, 320 bits):
- Λ'''(1) = 3.039902453… ± 9·10⁻¹⁰
- L'''(J,1) = Λ'''(1)/A = 0.836013594… ± 4·10⁻¹⁰ (Stoll: 0.83601)
- |Λ'(1)| ≤ 1.5·10⁻⁸
