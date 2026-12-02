# Checks for the A104977 note (Somos's continued fraction with coefficients (-1)^A090678(n+1)).
from fractions import Fraction as Fr
N = 300
# F = 1/(1 + sum_{k>=1} x^(2^k - 1))
den = [0]*N; den[0] = 1
k = 1
while 2**k - 1 < N: den[2**k - 1] += 1; k += 1
F = [Fr(0)]*N; F[0] = Fr(1)
for n in range(1, N): F[n] = -sum(den[i]*F[n-i] for i in range(1, n+1))
data = [1,-1,1,-2,3,-4,6,-10,15,-22,34,-52,78,-118,180,-274,415,-630,958]
print('g.f. matches A104977 data:', [int(v) for v in F[:len(data)]] == data)
# C-fraction coefficients: F = 1 + b1 x/(1 + b2 x/(1 + ...))
G = F[:]; b = []
while len(G) > 1 and len(b) < N - 5:
    h = G[1:]
    if h[0] == 0: break
    beta = h[0]; b.append(beta)
    inv = [Fr(0)]*len(h); inv[0] = 1/h[0]
    for n in range(1, len(h)): inv[n] = -sum(h[i]*inv[n-i] for i in range(1, n+1))/h[0]
    G = [beta*v for v in inv]
print('number of C-fraction coefficients computed:', len(b), '; all +-1:', all(abs(v) == 1 for v in b))
# recursion: b1 = -1, b_{2j} = P_{j-1}, b_{2j+1} = -P_j, P_j = b_1...b_j
r = [None, -1]
P = [1, -1]
for n in range(2, len(b)+1):
    j = n//2
    r.append(P[j-1] if n % 2 == 0 else -P[j])
    P.append(P[-1]*r[n])
print('C-fraction coefficients obey the recursion:', [int(v) for v in b] == r[1:])
# A088567 via Sloane-Sellers recurrences; A090678 = A088567 mod 2
a = [1, 1]
for n in range(2, len(b)+3):
    a.append(a[n-1] + a[n//2] - 1 if n % 2 == 0 else a[n-1] + 1)
s088567 = [1,1,1,2,2,3,4,5,6,7,9,10,13,14,18,19,24,25,31,32,40,41,50,51,63,64]
print('A088567 recurrences reproduce data:', a[:len(s088567)] == s088567)
print('b(n) = (-1)^A090678(n+1) for n <=', len(b), ':', all(int(b[n-1]) == (-1)**(a[n+1] % 2) for n in range(1, len(b)+1)))
