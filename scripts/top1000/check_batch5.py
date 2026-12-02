"""Checks for top1000 batch 5: A204217, A054120, A267090."""
def ok(n, c): print(('PASS ' if c else 'FAIL ') + n)
N = 301
g = [0]*N
for k in range(1, 40):
    e = k*(k+1)//2
    for t in range(e, N, k): g[t] += k
def brute(Nn):
    s = 0
    for k in range(1, Nn+1):
        r = Nn - k*(k-1)//2
        if r >= k and r % k == 0: s += k
    return s
ok('A204217 g.f. = total parts, N<=300', all(g[n] == brute(n) for n in range(1, N)))
# A054120 from definition (half-line sums), conj 1 and conj 2
R = 41
T = {}
def val(n, k): return T.get((n, k), 0) if 0 <= k <= n else 0
def L(n, k):
    s = 0
    while n >= 0 and k >= 0:
        s += val(n, k); n -= 2; k -= 1
    return s
for n in range(R):
    for k in range(n+1):
        if k == 0 or k == n: T[(n, k)] = 1
        else: T[(n, k)] = L(n-1, k-1) + L(n-2, k-1) + L(n-1, k)
ok('A054120 data', [T[(n, k)] for n in range(7) for k in range(n+1)][:28] == [1,1,1,1,3,1,1,6,6,1,1,9,18,9,1,1,12,39,39,12,1,1,15,69,114,69,15,1])
ok('A054120 conj 1 (n>=3)', all(T[(n, k)] == val(n-1, k-1) + 2*val(n-2, k-1) + val(n-1, k) for n in range(3, R) for k in range(1, n)))
P = {}
for i in range(R):
    for j in range(R):
        P[(i, j)] = 1 if i == 0 or j == 0 else P[(i, j-1)] + 2*P[(i-1, j-1)] + P[(i-1, j)]
def A081577(n, k): return P[(n-k, k)] if 0 <= k <= n else 0
ok('A054120 conj 2', all(T[(n, k)] == A081577(n, k) - A081577(n-2, k-1) for n in range(R) for k in range(n+1)))
# A267090
def row(n, k):
    bits = ['0' if (c == k or c == n-k) else '1' for c in range(n+1)]
    return int(''.join(bits), 2)
ok('A267090 (i)', all(row(n, 0) == 2**n - 2 for n in range(1, 60)))
ok('A267090 (ii)', all(row(2*m, m) == 2**(2*m+1) - 2**m - 1 for m in range(0, 30)))
ok('A267090 (iii)', all(row(2*m+1, m) == row(2*m+1, m+1) == 2**(2*m+2) - 2**(m+1) - 2**m - 1 for m in range(0, 30)))
