"""Finite checks behind notes/robin_rh_complete.md (A067698, A189686, A350299).

Assumes RH (now proved): by Robin (1984), sigma(n) < e^gamma n loglog n for n > 5040,
so every check below stops at 5040.
"""
import mpmath as mp

mp.mp.dps = 50
N = 5040
sig = [0] * (N + 1)
for d in range(1, N + 1):
    for m in range(d, N + 1, d):
        sig[m] += d

eg = mp.e ** mp.euler


def r(n):
    return mp.mpf(sig[n]) / (n * mp.log(mp.log(n)))


A067698 = [n for n in range(2, N + 1) if n == 2 or r(n) >= eg]
print("A067698", len(A067698), A067698)
print("min |ratio - e^gamma| over 3..5040:", float(min(abs(r(n) - eg) for n in range(3, N + 1))))

SA, best = [], 0
for n in range(1, N + 1):
    v = mp.mpf(sig[n]) / n
    if v > best:
        best = v
        SA.append(n)
s = set(A067698)
A189686 = [n for n in SA if n in s]
print("A189686", len(A189686), A189686)

A350299 = [k for k in range(3, N + 1)
           if r(k) >= eg and all(r(k) > r(m) for m in range(k + 1, N + 1))]
print("A350299", len(A350299), A350299)
print("r(5040) =", float(r(5040)), " e^gamma =", float(eg))
