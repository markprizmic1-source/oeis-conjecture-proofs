"""A173238 (rank 2811), Adamson's conjectures.  T(k) = lower triangular matrix with entries p(i - k j)
(column j is A000041 shifted down k*j), i.e. the Riordan array (P(x), x^k), P = 1/prod(1-x^m).
(1) row sums: sum_j p(n - k j) = number of parts equal to k in all partitions of n + k  (row n <-> n + k);
(2) lim_{N->oo} T(k)^N first column = prod_{i>=0} P(x^(k^i)) = Euler transform of the k-th ruler function v_k(n)+1."""
from sympy.functions.combinatorial.numbers import partition
p = lambda n: int(partition(n))
L = 60
def T(k):
    return [[p(i - k * j) if i >= k * j else 0 for j in range(L)] for i in range(L)]
def matmul(A, B):
    return [[sum(A[i][t] * B[t][j] for t in range(j, i + 1)) for j in range(L)] for i in range(L)]
data = [1,1,2,1,3,1,5,2,1,7,3,1,11,5,2,1,15,7,3,1,22,11,5,2,1,30,15,7,3,1,42,22,11,5,2,1,56,30,15,7,3,1,77,42,22,11,5,2,1,
        101,56,30,15,7,3,1,135,77,42,22,11,5,2,1,176,101,56,30,15,7,3,1]
M2 = T(2)
rows = [M2[r][j] for r in range(L) for j in range(r // 2 + 1)]
assert rows[:len(data)] == data
def count_parts_equal(k, n):     # number of parts equal to k over all partitions of n, by brute-force generating function
    # coefficient extraction: sum over partitions = sum_{j>=1} #{partitions of n with >= j parts k}
    tot = 0
    from sympy.utilities.iterables import partitions
    for part in partitions(n):
        tot += part.get(k, 0)
    return tot
for k in (2, 3, 4):
    Mk = T(k)
    for n in range(0, 30):
        assert sum(Mk[n]) == count_parts_equal(k, n + k), (k, n)
def euler_transform(b, N):       # prod (1-x^m)^(-b(m))
    a = [1] + [0] * (N - 1)
    for m in range(1, N):
        for _ in range(b(m)):
            for t in range(m, N): a[t] += a[t - m]
    return a
def vk(n, k):
    v = 0
    while n % k == 0: n //= k; v += 1
    return v
for k in (2, 3, 4):
    Mk = T(k); P = Mk
    for _ in range(6): P = matmul(P, Mk)        # T^7: first column stable on 0..L-1 once k^7 > L
    col = [P[i][0] for i in range(L)]
    assert col == euler_transform(lambda m: vk(m, k) + 1, L), k
print("A173238: data; row sums = #parts k in partitions of n+k (k=2,3,4); lim T(k)^N column = Euler transform of ruler function (k=2,3,4)")
