"""A260333 / A260334 (rank 107): k pairwise non-attacking brooks on the n-triboard
(hexagon x+y+z=0, |x|,|y|,|z|<=n; no two brooks share x, y or z).

Proof scheme (see notes/top1000/a260333_triboard_diagonals.md):
 1. k! T(n,k) = sum_S (-1)^|S| #(Z^{2k} cap n(P cap F_S)), P = H^k, over subsets S of attack hyperplanes.
 2. a260333_flats_np.run(k): every P cap F has vertices in (1/2)Z^{2k} (k = 3, 4), so T(n,k) is a
    quasi-polynomial of degree <= 2k and period dividing 2 (Ehrhart).
 3. Exact counts (a260333_t4.c, cross-checked by Python brute force) for n <= 22 fix both
    constituents (2k+1 values each) and match the formulas below; n = 0, 19..22 are extra checks."""
import subprocess, os, sys
from itertools import combinations
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from a260333_flats_np import run

A3 = lambda n: (36*n**6 - 60*n**5 + 30*n**4 + 4*n**3 + 8*n**2 - 4*n + 1 - (-1)**n) // 8
A4 = lambda n: (27*n**8 - 144*n**7 + 322*n**6 - 364*n**5 + 198*n**4 - 60*n**3 + 40*n**2 - 27*n + 7
                - (-1)**n * (3*n**2 - 9*n + 7)) // 8

assert run(3) == 2 and run(4) == 2

exe = os.path.join(here, 'a260333_t4')
subprocess.run(['gcc', '-O3', '-o', exe, os.path.join(here, 'a260333_t4.c')], check=True)
out = subprocess.run([exe, '22'], capture_output=True, text=True, check=True).stdout
rows = [list(map(int, l.split())) for l in out.split('\n') if l.strip()]
T3 = {r[0]: r[2] for r in rows}; T4 = {r[0]: r[3] for r in rows}

def pts(n): return [(x, y) for x in range(-n, n+1) for y in range(-n, n+1) if abs(x+y) <= n]
def ok(p, q): return p[0] != q[0] and p[1] != q[1] and p[0]+p[1] != q[0]+q[1]
for n in range(6):                                   # independent check of the C counter
    P = pts(n)
    for k, T in ((3, T3), (4, T4)):
        assert T[n] == sum(all(ok(P[a], P[b]) for a, b in combinations(S, 2)) for S in combinations(range(len(P)), k))
# entry data (rows n = 1..5 of A260333)
assert [T4[n] for n in range(2, 6)] == [30, 2902, 50465, 413473]
assert all(T3[n] == A3(n) for n in range(23)), "k=3"
assert all(T4[n] == A4(n) for n in range(23)), "k=4"
print("T(n,3) = A260334(n) and T(n,4) = formula for 0 <= n <= 22; with period 2 and degrees 6, 8 this proves both for all n")
