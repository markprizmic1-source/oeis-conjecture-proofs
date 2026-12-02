# Check script for the A295738 note: residues mod 24 and Legendre symbols of consecutive terms.
from sympy import isprime, jacobi_symbol
a = [2, 3]; ks = []
while len(a) < 15:
    p, q = a[-2], a[-1]
    k = 0
    while True:
        r = p * 2**k - q
        if r > q and isprime(r): break
        k += 1
    a.append(r); ks.append(k)
assert a[:11] == [2,3,5,7,13,43,61,283,1669,2316667,3670169811199621]
assert ks[:13] == [2,2,2,3,3,3,5,13,41,73,77,85,785]
# Lemma: for n >= 6 (1-indexed) the exponent k is odd and >= 3
for n in range(6, len(a)+1):
    k = ks[n-3]; assert k % 2 == 1 and k >= 3
for n in range(4, len(a)+1):          # a(n) == 1 mod 3 for n >= 4
    assert a[n-1] % 3 == 1
for n in range(2, (len(a)-1)//2 + 1):  # Conjecture 1
    assert a[2*n-1] % 12 == 7 and a[2*n] % 12 == 1
    if n > 2: assert a[2*n-1] % 24 == 19 and a[2*n-2] % 24 == 13
for n in range(2, (len(a)-2)//2 + 1):  # Conjecture 2 (Legendre symbols)
    assert jacobi_symbol(a[2*n-1], a[2*n]) == -1 and jacobi_symbol(a[2*n], a[2*n+1]) == 1
print('A295738: checks passed for a(1..%d) (a(15) has %d digits)' % (len(a), len(str(a[-1]))))
