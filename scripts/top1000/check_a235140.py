# Check script for the A235140 note: a(n) = (2n+7)/3 for n > 1 all of whose prime factors are 1 mod 3.
from sympy import bernoulli, factorint, Rational
def a(n):
    m = 2*n + 1
    q = Rational(m) * bernoulli(2*n) + 1
    return q.p % m          # numerator (sign kept) reduced to the least nonnegative residue
data = [0,0,0,0,7,0,0,7,0,0,12,0,16,11,0,0,16,6,0,15,0,0,22,0,8,5,0,28,24,0]
assert [a(n) for n in range(len(data))] == data
cnt = 0
for n in range(2, 1200):
    if all(p % 3 == 1 for p in factorint(n)):
        assert (2*n + 7) % 3 == 0 and a(n) == (2*n + 7)//3, n
        # only primes p with (p-1) | 2n are 2 and 3
        from sympy import divisors, isprime
        assert sorted(d+1 for d in divisors(2*n) if isprime(d+1)) == [2, 3]
        cnt += 1
print('A235140: DATA ok; formula verified for %d values of n in A004611, 1 < n < 1200' % cnt)
