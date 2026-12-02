# A027615 (number of 1's in base -2) versus A053737 (base-4 digit sum).
def negabin_ones(n):
    c = 0
    while n:
        r = n % 2
        c += r
        n = (n - r) // (-2)
    return c
def digits4(n):
    d = []
    while n: d.append(n % 4); n //= 4
    return d
def s4(n): return sum(digits4(n))
def carry_threes(n):
    # number of base-4 digits 3 at positions i >= 1 that receive a carry, i.e. the first digit != 1 below i is 2 or 3
    d = digits4(n); c = 0
    for i in range(1, len(d)):
        if d[i] == 3:
            j = i - 1
            while j >= 0 and d[j] == 1: j -= 1
            if j >= 0 and d[j] >= 2: c += 1
    return c
data = [0, 1, 2, 3, 1, 2, 3, 4, 2, 3, 4, 5, 3, 4, 2, 3, 1, 2, 3, 4, 2, 3, 4, 5, 3, 4, 5, 6, 4, 5, 3, 4, 2, 3]
assert [negabin_ones(n) for n in range(len(data))] == data
N = 4 ** 9
for n in range(N):
    assert negabin_ones(n) - s4(n) == -3 * carry_threes(n), n
print('a(n) - A053737(n) = -3 * (number of carried 3s) for n <', N)
def cond(n, e):
    k = 4
    while 2 ** k <= 16 * (n + 1):
        if n % 2 ** k >= (5 * 2 ** (k + e) + 2) / 3: return True
        k += 2
    return False
print('printed conjecture (2^(k+1)) fails first at n =', next(n for n in range(N) if cond(n, 1) != (negabin_ones(n) != s4(n))))
assert all(cond(n, -1) == (negabin_ones(n) != s4(n)) for n in range(N))
print('corrected conjecture (2^(k-1)) holds for n <', N)
for L in (4, 6, 8, 9):
    print('density on [0,4^%d): %.4f' % (L, sum(1 for n in range(4 ** L) if carry_threes(n)) / 4 ** L))
