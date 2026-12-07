#!/usr/bin/env python3
"""A250742 (and columns A250737-A250741): T(n,k) = 2^(n+1) + 2^(k+1) - 2.  Proof in notes/dec2026b/A250742.md."""
import itertools

DATA = {
    'A250742': [6, 10, 10, 18, 14, 18, 34, 22, 22, 34, 66, 38, 30, 38, 66, 130, 70, 46, 46, 70, 130],
    'A250737': [18, 22, 30, 46, 78, 142, 270, 526, 1038, 2062, 4110, 8206],
    'A250738': [34, 38, 46, 62, 94, 158, 286, 542, 1054, 2078, 4126, 8222],
    'A250739': [66, 70, 78, 94, 126, 190, 318, 574, 1086, 2110, 4158, 8254],
    'A250740': [130, 134, 142, 158, 190, 254, 382, 638, 1150, 2174, 4222, 8318],
    'A250741': [258, 262, 270, 286, 318, 382, 510, 766, 1278, 2302, 4350, 8446],
}


def T(n, k):
    return 2**(n + 1) + 2**(k + 1) - 2


def ok(r, s):
    C = len(r)
    if any(r[j] - r[j - 1] > s[j] - s[j - 1] for j in range(1, C)):          # (A)
        return False
    e = [s[j] - r[j] for j in range(C)]
    return all(e[j] >= e[j + 1] for j in range(C - 1))                        # (B)


def brute(n, k):
    words = list(itertools.product((0, 1), repeat=k + 1))
    return sum(1 for arr in itertools.product(words, repeat=n + 1)
               if all(ok(arr[i - 1], arr[i]) for i in range(1, n + 1)))


for n in range(0, 10):
    for k in range(0, 10):
        if (n + 1) * (k + 1) <= 20:
            assert brute(n, k) == T(n, k), (n, k)
print("brute force (<= 20 cells): OK")
for k in range(0, 10):
    words = list(itertools.product((0, 1), repeat=k + 1))
    succ = [[j for j, s in enumerate(words) if ok(r, s)] for r in words]
    v = [1] * len(words)
    for n in range(1, 31):
        v = [sum(v[j] for j in succ[i]) for i in range(len(words))]
        assert sum(v) == T(n, k), (n, k)
print("transfer-matrix counts k <= 9, n <= 30: OK")
anti = [T(i, d - i) for d in range(2, 8) for i in range(1, d)]
assert DATA['A250742'] == anti[:len(DATA['A250742'])]
for k, a in ((3, 'A250737'), (4, 'A250738'), (5, 'A250739'), (6, 'A250740'), (7, 'A250741')):
    assert DATA[a] == [T(n, k) for n in range(1, len(DATA[a]) + 1)]
    assert all(T(n, k) == 3 * T(n - 1, k) - 2 * T(n - 2, k) for n in range(3, 50))
    assert all(T(n, k) == 2**(n + 1) + (2**(k + 1) - 2) for n in range(1, 50))
print("A250742 terms; columns 3..7 (A250737-A250741) closed forms and recurrence: OK")
print("OK")
