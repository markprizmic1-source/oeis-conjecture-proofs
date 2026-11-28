"""A225114: compare Kurkov's continued fraction 1/(2 - S) with the data, and check that
S - 1 equals the Bousquet-Melou--Viennot J-fraction for parallelogram polyominoes (A006958)."""
from fractions import Fraction as F
N = 26
def mul(a, b):
    r = [0] * N
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b[:N - i]): r[i + j] += x * y
    return r
def inv(a):
    r = [0] * N; r[0] = F(1, 1) / a[0]
    for n in range(1, N): r[n] = -sum(a[k] * r[n - k] for k in range(1, n + 1)) / a[0]
    return r
# S-fraction with numerators x, x, x^2, x^2, x^3, x^3, ...
tail = [F(1)] + [F(0)] * (N - 1)
for e in reversed([(k // 2) + 1 for k in range(2 * N)]):
    if e >= N: continue
    xe = [F(0)] * N; xe[e] = F(1)
    tail = [(1 if i == 0 else 0) - c for i, c in enumerate(mul(xe, inv(tail)))]
S = inv(tail)
# J-fraction  x/(1-2x - x^3/(1-2x^2 - x^5/(1-2x^3 - ...)))
t = [F(1)] + [F(0)] * (N - 1)
for k in range(N, -1, -1):
    den = [F(0)] * N; den[0] = F(1)
    if k + 1 < N: den[k + 1] -= 2
    num = [F(0)] * N
    if 2 * k + 3 < N: num[2 * k + 3] = F(1)
    t = [d - c for d, c in zip(den, mul(num, inv(t)))]
J = mul([F(0), F(1)] + [F(0)] * (N - 2), inv(t))
print("S - 1 == J-fraction:", [S[0] - 1] + S[1:] == J)
K = inv([2 - c if i == 0 else -c for i, c in enumerate(S)])
data = [1, 1, 3, 9, 28, 87, 272, 850, 2659, 8318, 26025, 81427, 254777, 797175, 2494307, 7804529]
print("1/(2-S) matches A225114:", [int(c) for c in K[:16]] == data)
