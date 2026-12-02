"""A187968: positions of 1 in A187967 (= [(n+2)r]-[nr]-[2r], r = sqrt(2)) are the complement of A098021
(positions of 0 in the same sequence, by A098021's current definition)."""
from math import isqrt
fl = lambda n: isqrt(2 * n * n)           # floor(n*sqrt(2))
a = lambda n: fl(n + 2) - fl(n) - fl(2)
assert all(a(n) in (0, 1) for n in range(1, 10**4))
A187968 = [1,2,3,4,6,7,8,9,11,12,13,14,15,16,18,19,20,21,23,24,25,26,27,28,30]
A098021 = [5,10,17,22,29,34,39,46,51,58,63,68,75,80,87,92,99,104,109,116,121]
assert [n for n in range(1, 400) if a(n) == 1][:25] == A187968
assert [n for n in range(1, 400) if a(n) == 0][:21] == A098021 == [3*n + 2*fl(n) for n in range(1, 22)]
print("A187968 / A098021 complementary (both are level sets of A187967)")
