# A211898: G.f. exp(Sum (2^n-(-1)^n)^n x^n/n).  Claim: n! a(n)/3^n = d(n) is an integer with d(n) = 1,1,2 (mod 3) for n = 0,1,2 (mod 3).
from fractions import Fraction as Fr
from math import factorial
N = 120
J = [0] + [(2**k - (-1)**k)//3 for k in range(1, N+1)]
d = [1]
for n in range(1, N):
    s = 0; ff = 1   # ff = (n-1)(n-2)...(n-k+1)
    for k in range(1, n+1):
        if k > 1: ff *= (n - k + 1)
        s += ff * J[k]**k * d[n-k]
    d.append(s)
ok = all(d[n] % 3 == [1, 1, 2][n % 3] for n in range(N))
# a(n) = 3^n d(n)/n!: compare with data, and check v3(a(n)) = n - v3(n!)
data = [1,3,9,261,13419,7867287,10444212819,84955235950827,2235017786095822257,273416315791427558035965]
a = [Fr(3**n * d[n], factorial(n)) for n in range(N)]
ok &= [int(x) for x in a[:len(data)]] == data and all(x.denominator == 1 for x in a[:len(data)])
def v3(x):
    c = 0
    while x % 3 == 0: x //= 3; c += 1
    return c
ok &= all(v3(a[n].numerator) - v3(a[n].denominator) == n - v3(factorial(n)) for n in range(N))
print('A211898 checks:', ok, ' integral for n<120:', all(x.denominator == 1 for x in a))
