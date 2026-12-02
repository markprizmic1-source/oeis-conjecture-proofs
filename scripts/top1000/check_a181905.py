"""A181905: (b(q^3)^3 - b(q)^3)/9 with b(q) = eta(q)^3/eta(q^3); Howroyd's multiplicative formula."""
from ps import mul, inv
def ok(n, c): print(('PASS ' if c else 'FAIL ') + n)
N = 400
def eta_part(k):   # prod_{n>=1} (1 - q^{k n}) truncated
    r = [1] + [0]*(N-1)
    for n in range(1, N//k + 1):
        if k*n < N:
            for i in range(N-1, k*n-1, -1): r[i] -= r[i-k*n]
    return r
E1, E3, E9 = eta_part(1), eta_part(3), eta_part(9)
def pw(a, e):
    r = [1] + [0]*(N-1)
    for _ in range(e): r = mul(r, a, N)
    return r
b = mul(pw(E1, 3), inv(E3, N), N)               # b(q)
bq3 = mul(pw(E3, 3), inv(E9, N), N)             # b(q^3)
b3 = pw(b, 3); bq33 = pw(bq3, 3)
A = [int((bq33[i] - b3[i])/9) for i in range(N)]
data = [1,-3,0,13,-24,0,50,-51,0,72,-120,0,170,-150,0,205,-288,0,362,-312,0]
ok('A181905 data', A[1:22] == data)
def chi(d): return 0 if d % 3 == 0 else (1 if d % 3 == 1 else -1)
sig = [0] + [sum(chi(d)*d*d for d in range(1, n+1) if n % d == 0) for n in range(1, N)]
ok('b(q)^3 = 1 - 9 sum_n (sum_{d|n} chi(d) d^2) q^n  (to q^399)', [int(v) for v in b3] == [1] + [-9*sig[n] for n in range(1, N)])
def howroyd(n):
    from sympy import factorint
    r = 1
    for p, e in factorint(n).items():
        if p == 3: return 0
        r *= sum((p*p if p % 3 == 1 else -p*p)**i for i in range(e+1))
    return r
ok("Howroyd's multiplicative formula, n < 400", all(A[n] == howroyd(n) for n in range(1, N)))
