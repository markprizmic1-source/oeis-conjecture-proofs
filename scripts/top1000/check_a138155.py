"""A138155: Dyck paths with nondecreasing peaks by semilength n and last peak height k; Bala's g.f."""
from ps import mul, inv
from itertools import product
def ok(n, c): print(('PASS ' if c else 'FAIL ') + n)
N = 16
# brute force: generate Dyck paths, keep those with nondecreasing peak heights
def paths(n):
    res = []
    def rec(s, h, ups, downs, path):
        if ups == n and downs == n: res.append(path); return
        if ups < n: rec(s, h+1, ups+1, downs, path + 'U')
        if downs < ups: rec(s, h-1, ups, downs+1, path + 'D')
    rec(0, 0, 0, 0, '')
    return res
def peaks(p):
    h = 0; out = []
    for i, c in enumerate(p):
        h += 1 if c == 'U' else -1
        if c == 'U' and i+1 < len(p) and p[i+1] == 'D': out.append(h)
    return out
T = {}
for n in range(1, 13):
    for p in paths(n):
        pk = peaks(p)
        if all(pk[i] <= pk[i+1] for i in range(len(pk)-1)):
            T[(n, pk[-1])] = T.get((n, pk[-1]), 0) + 1
data = [1,1,1,1,2,1,1,4,3,1,1,7,8,4,1,1,12,19,13,5,1]
ok('brute force = data', [T.get((n, k), 0) for n in range(1, 7) for k in range(1, n+1)] == data)
M = 14
def fh(h):  # (x(1-x))^h / prod_{i=2}^{h+1} (1-2x+x^i)
    num = [1] + [0]*(M-1)
    for _ in range(h): num = mul(num, [0, 1, -1] + [0]*(M-3), M)
    for i in range(2, h+2):
        d = [0]*M; d[0] = 1; d[1] -= 2
        if i < M: d[i] += 1
        num = mul(num, inv(d, M), M)
    return num
ok('Bala g.f. coefficient [t^k x^n] = T(n,k), n <= 12', all(int(fh(k)[n]) == T.get((n, k), 0) for n in range(1, 13) for k in range(1, n+1)))
