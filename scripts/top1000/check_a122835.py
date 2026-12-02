# A122835: topologies on [n] in which any two open sets are comparable or disjoint ("laminar").
# (i) brute force for n<=5, (ii) recurrence a(n)=2^(n-1)-1+sum_{k>=1} C(n,k)a(n-k),
# (iii) Somos's closed form and Reshetnikov's LerchPhi form.
import mpmath as mp
from math import comb
def laminar_topologies(n):
    X = (1 << n) - 1
    subs = [s for s in range(1, X)]  # nonempty proper subsets
    cnt = 0
    def ok(a, b): return (a & b) == 0 or (a & b) == a or (a & b) == b
    def closed(F):
        S = set(F) | {0, X}
        return all((a | b) in S and (a & b) in S for a in S for b in S)
    def rec(i, F):
        nonlocal cnt
        if i == len(subs):
            cnt += closed(F); return
        rec(i + 1, F)
        s = subs[i]
        if all(ok(s, f) for f in F):
            rec(i + 1, F + [s])
    rec(0, [])
    return cnt if n > 0 else 1
data = [1,1,4,19,112,811,7024,70939,818752,10630891,153371344,2433948859]
a = [1]
for n in range(1, 12):
    a.append(2**(n-1) - 1 + sum(comb(n, k)*a[n-k] for k in range(1, n+1)))
ok = a == data
ok &= all(laminar_topologies(n) == data[n] for n in range(0, 6))
mp.mp.dps = 40
for n in range(1, 12):
    li = mp.polylog(-n, mp.mpf(1)/2)
    ok &= abs(mp.mpf(3)/4*li - mp.mpf(1)/2 - data[n]) < 1e-20
    resh = 3*mp.mpf(2)**(n-3)*(mp.lerchphi(mp.mpf(1)/4, -n, mp.mpf(1)/2) + 2*mp.polylog(-n, mp.mpf(1)/4)) - mp.mpf(1)/2
    ok &= abs(resh - data[n]) < 1e-20
print('A122835 checks:', ok)
