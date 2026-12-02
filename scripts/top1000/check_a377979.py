"""A377979: (1-q) sum_n q^{2n(n+1)} prod_{k>=2n+1}(1-q^k) = even part (in p=q^{1/2}) of (1+p)(p;p)_inf."""
from ps import mul, inv
N = 600
def ok(n, c): print(('PASS ' if c else 'FAIL ') + n)
def poch(k):
    r = [1] + [0]*(N-1)
    for j in range(1, k+1):
        for i in range(N-1, j-1, -1): r[i] -= r[i-j]
    return r
Pinf = poch(N-1)
S = [0]*N
for n in range(0, 20):
    e = 2*n*(n+1)
    if e >= N: break
    t = inv(poch(2*n), N)
    for i in range(N-e): S[i+e] += t[i]
G = mul([1, -1] + [0]*(N-2), mul(Pinf, S, N), N)
G = [int(v) for v in G]
# formula: sum over generalized pentagonal g = n(3n-1)/2 of (-1)^n q^{ceil(g/2)}
F = [0]*N
for n in range(-60, 61):
    g = n*(3*n-1)//2; e = (g + 1)//2
    if e < N: F[e] += (-1)**n
ok('closed form: G = sum_n (-1)^n q^{ceil(n(3n-1)/4)}  (to q^599)', G == F)
nz = [i for i in range(N) if G[i] != 0]
ok('coefficients in {-1,0,1} except q^1 (= -2)', all(abs(G[i]) == 1 for i in nz if i != 1) and G[1] == -2)
signs = [G[i] for i in nz if i >= 3]
ok('signs from q^3: + + - - + + - - ...', all(signs[j] == (1 if (j//2) % 2 == 0 else -1) for j in range(len(signs))))
data = [0,1,3,4,6,8,11,13,18,20,26,29,35,39,46,50,59,63,73,78,88,94,105,111,124,130,144,151,165,173]
ok('exponents = A377979 data', nz[:len(data)] == data)
