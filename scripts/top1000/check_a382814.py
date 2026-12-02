# A382814 (Fibonachos): checks for the proof of both conjectures.
# D(n) = 2a(n) - n.  Block k: F(k+2)-1 <= n <= F(k+3)-2, r = n - F(k+2) + 1 in [0, F(k+1)-1];
#   k even: D(n) = -F(k-1) + 1 + D(r);   k odd: D(n) = F(k-1) + 1 - D(r).
F = [0, 1]
while len(F) < 120: F.append(F[-1] + F[-2])

def simulate(n):
    first = 0; turn = 0; rem = n
    while rem > 0:
        i = 1
        while rem >= F[i]:
            if turn % 2 == 0: first += F[i]
            rem -= F[i]; turn += 1; i += 1
    return first

data = [1, 1, 2, 3, 3, 4, 3, 4, 4, 5, 6, 8, 8, 9, 9, 9, 10, 10, 12, 8, 9, 9, 10, 11, 11, 12, 11, 12, 12]
assert [simulate(n) for n in range(1, len(data) + 1)] == data

def block(n):
    k = 0
    while F[k + 3] - 2 < n: k += 1
    return k

N = 200000
D = [2 * simulate(n) - n for n in range(N)]
# 1. the recursion
for n in range(1, N):
    k = block(n); r = n - F[k + 2] + 1
    assert 0 <= r <= F[k + 1] - 1
    exp = (-F[k - 1] + 1 + D[r]) if k % 2 == 0 else (F[k - 1] + 1 - D[r])
    assert D[n] == exp, n
print('recursion for D(n) verified against direct simulation for n <', N)
# 2. base cases of the lemma  M_k <= F(k-2)+1,  m_k >= -F(k-2)   (k = 2..6; F(0)=0)
for k in range(2, 7):
    seg = D[:F[k + 1]]
    assert max(seg) <= F[k - 2] + 1 and min(seg) >= -F[k - 2], k
print('lemma base cases k = 2..6 OK')
# (numerical confirmation of the lemma for larger k)
for k in range(7, 27):
    if F[k + 1] > N: break
    seg = D[:F[k + 1]]
    assert max(seg) <= F[k - 2] + 1 and min(seg) >= -F[k - 2], k
print('lemma also confirmed numerically for k up to', k - 1 if F[k + 1] > N else k)
# 3. small n and both conjectures in range
assert [n for n in range(1, 33) if D[n] == 0] == [2, 8, 10, 32]
assert all((D[n] > 0) == (block(n) % 2 == 1) and D[n] != 0 for n in range(33, N))
print('D(n)=0 exactly for n in {2,8,10,32} (n <', N, '); sign rule holds for 33 <= n <', N)
