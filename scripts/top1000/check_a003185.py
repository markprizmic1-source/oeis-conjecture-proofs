# Checks for the A003185 / A063164 note: dim S_{2m}(Gamma_0(96)) = 32m - 24 (m >= 2), 9 for m = 1.
import cypari2
pari = cypari2.Pari()
dims = [int(pari('mfdim([96, %d], 1)' % (2*m))) for m in range(1, 41)]
print('PARI mfdim S_{2m}(Gamma_0(96)), m=1..40:', dims[:10], '...')
print('= 9, then 32m - 24:', dims[0] == 9 and all(dims[m-1] == 32*m - 24 for m in range(2, 41)))
a003185 = [(4*n+1)*(4*n+5) for n in range(60)]
print('A003185: a(n+1) - a(n) = A063164(n+2) for n < 39:', all(a003185[n+1] - a003185[n] == dims[n+1] for n in range(39)))
data = [9,40,72,104,136,168,200,232,264,296,328,360,392,424,456,488,520,552]
print('A063164 data:', dims[:len(data)] == data)
# the dimension formula ingredients
from math import gcd
from sympy import totient, divisors
N = 96
mu = N; 
for p in (2, 3): mu = mu*(p+1)//p
nu_inf = sum(int(totient(gcd(d, N//d))) for d in divisors(N))
print('mu =', mu, ' nu_inf =', nu_inf, ' (nu_2 = nu_3 = 0)')
