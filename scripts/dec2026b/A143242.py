"""A143242: prod (1-x^{9k})(1-x^{9k-2})(1-x^{9k-7})/((1-x^{9k-1})(1-x^{9k-6})(1-x^{9k-8})).  Claim: a(n) = 0 for n == 2 (mod 3).
Proof: Kronecker/1psi1 with q = x^9, a = x, z = x^6:
   L(x) := sum_{n in Z} x^{6n}/(1 - x^{9n+1}) = (x^9;x^9)^2 (x^2,x^7;x^9)/((x,x^8;x^9)(x^3,x^6;x^9)),
so  G.f. = L(x) * (x^6;x^9)/(x^9;x^9)  and the x^{3k+2}-terms of L cancel in pairs ((n,j) <-> (j,n))."""
N = 1500
def mul(a, b):
    c = [0] * (N + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(N + 1 - i): c[i + j] += x * b[j]
    return c
def prod_factor(res, mod, rr, power):   # multiply by prod_{k>=0} (1 - x^{mod k + rr})^power, rr>0
    for e in range(rr, N + 1, mod):
        for _ in range(abs(power)):
            if power > 0:
                for i in range(N, e - 1, -1): res[i] -= res[i - e]
            else:
                for i in range(e, N + 1): res[i] += res[i - e]
    return res
F = [1] + [0] * N
for rr, pw in [(9, 1), (2, 1), (7, 1), (8, -1), (3, -1), (1, -1)]:
    F = prod_factor(F, 9, rr, pw)
data = [1,1,0,1,1,0,1,0,0,1,0,0,1,1,0,0,1,0,0,0,0,1,0,0,1,1,0,0,0,0,1,0,0,1]
assert F[:len(data)] == data
assert all(F[n] == 0 for n in range(2, N + 1, 3))
# Lambert series L as formal power series
L = [0] * (N + 1)
for n in range(0, N + 1):
    for m in range(0, N + 1):
        e = 6 * n + m * (9 * n + 1)
        if e > N: break
        L[e] += 1
for k in range(1, N + 1):
    for m in range(0, N + 1):
        e = 3 * k - 1 + m * (9 * k - 1)
        if e > N: break
        L[e] -= 1
assert all(L[n] == 0 for n in range(2, N + 1, 3))
# product side of Kronecker's identity
P = [1] + [0] * N
for rr, pw in [(9, 2), (2, 1), (7, 1), (1, -1), (8, -1), (3, -1), (6, -1)]:
    P = prod_factor(P, 9, rr, pw)
assert P == L
# G.f. = L * (x^6;x^9)/(x^9;x^9)
Q = [1] + [0] * N
Q = prod_factor(Q, 9, 6, 1); Q = prod_factor(Q, 9, 9, -1)
assert mul(L, Q) == F
print("A143242: Kronecker identity, factorisation and vanishing of a(3k+2) verified to x^%d" % N)
