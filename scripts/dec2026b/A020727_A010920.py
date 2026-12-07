#!/usr/bin/env python3
"""A020727 (P(2,7) = T(2,7)) and A010920 (T(3,13)): the conjectured second-order recurrences hold for all n.
Proof in notes/dec2026b/A020727_A010920.md."""
A020727 = [2, 7, 24, 82, 280, 956, 3264, 11144, 38048, 129904, 443520, 1514272, 5170048, 17651648, 60266496,
           205762688, 702517760, 2398545664, 8189147136, 27959497216, 95459694592, 325919783936,
           1112759746560, 3799199418368, 12971278180352, 44286713884672]
A010920 = [3, 13, 56, 241, 1037, 4462, 19199, 82609, 355448, 1529413, 6580721, 28315366]
N = 3000


def pisot(a0, a1, rule):
    a = [a0, a1]
    for n in range(1, N):
        num, den = a[n] * a[n], a[n - 1]
        if rule == 'floor':
            a.append(num // den)
        else:                                   # nearest integer, ties rounded down (as in the entry)
            q, r = divmod(num, den)
            a.append(q + 1 if 2 * r > den else q)
    return a


def rec(a0, a1, p, q):
    u = [a0, a1]
    for n in range(2, N + 1):
        u.append(p * u[-1] - q * u[-2])
    return u


for name, data, a0, a1, p, q, rules in (("A020727", A020727, 2, 7, 4, 2, ('nearest', 'floor')),
                                        ("A010920", A010920, 3, 13, 5, 3, ('floor',))):
    u = rec(a0, a1, p, q)
    for rule in rules:
        assert pisot(a0, a1, rule) == u, (name, rule)
    assert u[:len(data)] == data
    for n in range(1, N):
        E = u[n] * u[n] - u[n - 1] * u[n + 1]
        assert E == q**(n - 1)
        if name == "A020727" and n >= 2:
            assert 0 < 2 * E < u[n - 1]
        if name == "A010920":
            assert 0 < E < u[n - 1]
    print("%s: Pisot rule(s) %s reproduce the recurrence to n = %d, E(n) = %d^(n-1), bounds: OK" % (name, rules, N, q))
print("OK")
