# A340883: a(n) = Sum_{k=0..n-1} 2^(k^2) Prod_{j=k+1..n-1} (4^j - 1).
# (a) recurrence a(n+1) = (4^n-1) a(n) + 2^(n^2); (b) odd m: purely periodic, period | ord_m(2);
# (c) counterexample to "pre-period 0 or 1": m = 64 gives 1, 5, 27, 37, 27, 37, ...
from sympy import totient, n_order
def exact(n):
    tot = 0
    for k in range(n):
        p = 1
        for j in range(k+1, n): p *= (4**j - 1)
        tot += 2**(k*k) * p
    return tot
ok = all(exact(n+1) == (4**n - 1)*exact(n) + 2**(n*n) for n in range(1, 25))
def seq_mod(m, N):
    a = [1 % m]
    for n in range(1, N):
        a.append(((pow(4, n, m) - 1)*a[-1] + pow(2, n*n, m)) % m)
    return a
def preper(s):
    for per in range(1, len(s)//3):
        last = max([i for i in range(len(s)-per) if s[i+per] != s[i]], default=-1)
        if last + 1 < len(s) - 3*per: return last + 1, per
for m in range(3, 600, 2):
    s = seq_mod(m, 4*int(totient(m)) + 10)
    pre, per = preper(s)
    ok &= pre == 0 and n_order(2, m) % per == 0
s64 = seq_mod(64, 12)
ok &= s64[:6] == [1, 5, 27, 37, 27, 37] and preper(seq_mod(64, 200)) == (2, 2)
# period | phi(m) for all m < 600, and CRT period rule for coprime pairs
per = {}
for m in range(2, 600):
    pre, p = preper(seq_mod(m, 4*int(totient(m)) + 40)); per[m] = p
    ok &= int(totient(m)) % p == 0
from math import gcd, lcm
ok &= all(per[a*b] == lcm(per[a], per[b]) for a in range(2, 25) for b in range(2, 25) if gcd(a, b) == 1 and a*b < 600)
print('A340883 checks:', ok, ' mod 64:', s64)
