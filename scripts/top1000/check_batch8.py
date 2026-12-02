"""A010913 Janjic determinant check (the Pisot proofs are in pisot_prove.py)."""
import sympy as sp
def fib(n):
    a, b = 0, 1
    for _ in range(n): a, b = b, a+b
    return a
a = [3, 17]
for n in range(2, 14): a.append(6*a[-1] - 2*a[-2])
ok = all(sp.Matrix(n, n, lambda i, j: fib(2*(j-i+1)+2) if i <= j else (-1 if i == j+1 else 0)).det() == a[n-1] for n in range(1, 12))
print(('PASS ' if ok else 'FAIL ') + 'A010913 Janjic: det H_n = a(n-1), n <= 11')
