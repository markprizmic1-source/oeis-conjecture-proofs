"""A098411 (bonus, rank 1373): Hankel determinants of 1/sqrt(1-16x+48x^2).
det[a(i+j)]_{i,j=0..n} = 2^(n(n+2)) (J-fraction b_k = 8, lambda_1 = 8, lambda_k = 4 for k >= 2).
The OEIS comment writes this as b(n)b(n+1)/2 with b = A139685; that holds only for n <= 8."""
from sympy import Matrix, binomial
def a(n): return sum(3**k*binomial(2*k,k)*binomial(2*(n-k),n-k) for k in range(n+1))
def oeis(A):
    t = open(f'/home/claude/data/oeisdata/seq/{A[:4]}/{A}.seq').read()
    return [int(v) for v in ''.join(l[11:].strip() for l in t.splitlines() if l[:2] in ('%S','%T','%U')).split(',') if v]
data = oeis('A098411'); b = oeis('A139685')
assert [a(n) for n in range(len(data))] == data
H = []
for n in range(0, 16):
    d = Matrix(n+1, n+1, lambda i, j: a(i+j)).det(); H.append(d)
    assert d == 2**(n*(n+2)), n
print('det = 2^(n(n+2)) for n <= 15')
# J-fraction check with integer power series (truncated at N terms)
N = 30
def mul(p, q): return [sum(p[i]*q[k-i] for i in range(k+1)) for k in range(N)]
def inv(p):                      # p[0] = 1
    r = [1] + [0]*(N-1)
    for k in range(1, N): r[k] = -sum(p[i]*r[k-i] for i in range(1, k+1))
    return r
G = [0]*N
for _ in range(N):               # G = 1/(1 - 8x - 4x^2 G)
    d = [1, -8] + [0]*(N-2)
    for k in range(2, N): d[k] -= 4*G[k-2]
    G = inv(d)
d = [1, -8] + [0]*(N-2)
for k in range(2, N): d[k] -= 8*G[k-2]
F = inv(d)                       # F = 1/(1 - 8x - 8x^2 G)
assert F == [a(k) for k in range(N)]
print('J-fraction reproduces a(0..%d)' % (N-1))
print('A139685 terms listed:', len(b), ' b(n) = 2^(n(n+1)/2) exactly for n <=', max(n for n in range(len(b)) if all(b[m] == 2**(m*(m+1)//2) for m in range(n+1))))
ok = [n for n in range(len(b)-1) if H[n] == b[n]*b[n+1]//2 and (b[n]*b[n+1]) % 2 == 0]
print('comment formula b(n)b(n+1)/2 holds exactly for n in', ok)
assert ok == list(range(9))
