"""A237757: sum_{m>=1} q^(2m^2)/(q;q)_{2m-1} vs brute force (2*least part = number of parts)."""
N = 30
def brute(n):
    c = 0
    def rec(rem, maxp, parts):
        nonlocal c
        if rem == 0:
            if parts and 2 * min(parts) == len(parts): c += 1
            return
        for p in range(min(rem, maxp), 0, -1): rec(rem - p, p, parts + [p])
    rec(n, n, []); return c
def mul(a, b):
    r = [0] * N
    for i, u in enumerate(a):
        for j, v in enumerate(b[:N - i]): r[i + j] += u * v
    return r
def inv(a):
    r = [0] * N; r[0] = 1
    for n in range(1, N): r[n] = -sum(a[k] * r[n - k] for k in range(1, n + 1))
    return r
G = [0] * N
for m in range(1, 5):
    t = [0] * N
    if 2 * m * m < N: t[2 * m * m] = 1
    for k in range(1, 2 * m):
        c = [0] * N; c[0] = 1; c[k] = -1; t = mul(t, inv(c))
    G = [a + b for a, b in zip(G, t)]
print("g.f. matches brute force (n<26):", G[1:26] == [brute(n) for n in range(1, 26)])
