"""A062870 (rank 922): the total displacement D(p) = sum |p(i) - i| of a permutation of [n]
takes exactly the values 0, 2, ..., 2*floor(n^2/4).  So the number of values is
A033638(n) = floor(n^2/4) + 1 and max D / 2 = A002620(n) = floor(n^2/4).
Brute force for n <= 9, plus a check of the explicit permutations used in the proof for n <= 200."""
from itertools import permutations

def D(p):  # p is a tuple of images of 1..n
    return sum(abs(v - i) for i, v in enumerate(p, 1))

for n in range(1, 10):
    vals = {D(p) for p in permutations(range(1, n + 1))}
    assert vals == set(range(0, 2 * (n * n // 4) + 1, 2)), n
print("brute force n <= 9: values are exactly 0, 2, ..., 2*floor(n^2/4)")

# the inductive construction: reversal rho of [n-1], then swap n into position j
for n in range(2, 201):
    rho = tuple(n - i for i in range(1, n))
    assert D(rho) == 2 * ((n - 1) ** 2 // 4)
    got = set()
    for j in range(1, n):
        s = list(rho) + [rho[j - 1]]
        s[j - 1] = n
        assert sorted(s) == list(range(1, n + 1))
        got.add(D(tuple(s)))
    assert got == {2 * ((n - 1) ** 2 // 4) + 2 * t for t in range(1, n // 2 + 1)}, n
    assert (n - 1) ** 2 // 4 + n // 2 == n * n // 4
print("construction checked for 2 <= n <= 200")
