"""Check the explicit root-number criterion for x^3 + y^3 = n (n cube-free, 3 <= n <= N)
against PARI/GP's ellrootno. Requires cypari2 and sympy."""
import sys
import cypari2
from sympy import factorint

pari = cypari2.Pari()
N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000


def cubefree(n):
    return all(e < 3 for e in factorint(n).values())


def crit(n):
    f = factorint(n)
    s = -1
    for p in f:
        if p % 3 == 2:
            s = -s
    k3 = f.get(3, 0)
    if k3 == 0:
        e3 = -1 if n % 9 in (1, 8) else 1
    elif k3 == 1:
        e3 = -1
    else:
        e3 = 1
    return s * e3


count = bad = neg = 0
for n in range(3, N + 1):
    if not cubefree(n):
        continue
    count += 1
    w = int(pari.ellrootno(pari.ellinit([0, 0, 0, 0, -432 * n * n])))
    bad += w != crit(n)
    neg += w == -1
print(f"cube-free n in [3,{N}]: {count}; mismatches: {bad}; root number -1: {neg}")
