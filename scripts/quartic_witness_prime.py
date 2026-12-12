"""Heilbronn-type witness sieve: real cyclic quartic fields of prime conductor p = 1 mod 8.
A witness n (quartic residue mod p, with neither n nor p-n an integral-ideal norm) proves the
quartic subfield of Q(zeta_p) is not norm-Euclidean. Run: python quartic_witness_prime.py [N]
Result for N = 10^7: survivors [17, 41, 73, 89, 113], largest witness 1343.
"""
import sys
import numpy as np

N = int(float(sys.argv[1])) if len(sys.argv) > 1 else 10**7
spf = np.zeros(N + 1, dtype=np.int32)
for i in range(2, int(N**0.5) + 1):
    if spf[i] == 0:
        blk = spf[i * i::i]
        blk[blk == 0] = i
spf_l = spf.tolist()


def factor(n):
    out = {}
    while n > 1:
        q = spf_l[n] or n
        e = 0
        while n % q == 0:
            n //= q
            e += 1
        out[q] = e
    return out


def witness(p):
    e4 = (p - 1) // 4
    cache = {}

    def typ(q):  # 0 split completely, 1 two degree-2 primes, 2 inert
        if q not in cache:
            t = pow(q, e4, p)
            cache[q] = 0 if t == 1 else (1 if t == p - 1 else 2)
        return cache[q]

    def isnorm(n):
        for q, e in factor(n).items():
            t = typ(q)
            if (t == 1 and e % 2) or (t == 2 and e % 4):
                return False
        return True

    for n in range(2, p // 2 + 1):
        if pow(n, e4, p) != 1 or isnorm(n):
            continue
        if not isnorm(p - n):
            return n
    return None


surv, mx = [], 0
for p in range(17, N + 1, 8):
    if spf_l[p] != 0:
        continue
    w = witness(p)
    if w is None:
        surv.append(p)
    else:
        mx = max(mx, w)
print("survivors:", surv, "largest witness:", mx)
