# Checks for the note on A208730, A208731, A208732 (Bala's S-fractions, (p,2) torus knots).
from fractions import Fraction as Fr
from math import comb
import sys
sys.path.insert(0, '/home/claude/run/scripts')
from sfrac import sfrac, jfrac
K = 24
# unsigned Euler (secant) numbers E_0, E_2, ...
def secant(n):
    E = [Fr(1)]
    for m in range(1, n+1):   # sum_{j} (-1)^j C(2m,2j) E_{2m-2j} = 0
        E.append(-sum((-1)**j*comb(2*m, 2*j)*E[m-j] for j in range(1, m+1)))
    return [abs(e) for e in E]
E = secant(K+2)
def M(theta, k):   # (2k+1)! [z^{2k+1}] sin(theta z)/(theta cos z)
    return sum(comb(2*k+1, 2*j+1)*(-1)**j*theta**(2*j)*E[k-j] for j in range(k+1))
ok = True
# 1) J-fraction of sum M_k y^k: beta_n = 8n^2+8n+3-theta^2, gamma_n = 4n^2(4n^2-theta^2)
for theta in [Fr(2,3), Fr(2,5), Fr(2,7), Fr(2,9), Fr(1,3), Fr(3,7), Fr(5,4), Fr(3)]:
    mom = [M(theta, k) for k in range(K)]
    b, g = jfrac(mom, K//2 - 1)
    want_b = [8*n*n+8*n+3-theta**2 for n in range(len(b))]
    want_g = [4*n*n*(4*n*n-theta**2) for n in range(1, len(g)+1)]
    good = (b == want_b and g == want_g)
    ok &= good
    print('theta', theta, 'J-fraction of M_k as claimed (', len(b), 'levels):', good)
# 2) the sequences: a_p(n) = (2n-1)! [x^{2n-1}] (1/2) sin(2x)/cos(px) = p^{2n-2} M_{n-1}(2/p)
def a_p(p, n): return p**(2*n-2)*M(Fr(2, p), n-1)
data = {3: [1,1,3,19,207,3451,81663,2602699,107477247,5581680571,356046745023],
        5: [1,2,10,104,1870,51632,2027470,107354144,7370645950,636754087472],
        7: [1,3,21,303,7581,291903,16004541,1184112303,113649275901,13729560793503,2038432934681661,364819653173167503,77453921498088781821],  # OEIS lists a(7)=11842303 (typo)
        9: [1,4,36,664,21276,1050664,73939356,7024817944,866058563196]}
kash = {5: [1,71,14641,6242711,4555133281,5076970085351,8024733763147921],
        7: [1,143,58081,48571823,69471000001,151763444497103,470164385248041121],
        9: [1,239,160801,222359759,525750911041,1898604115708079],
        3: [1,23,1681,257543,67637281,27138236663]}
for p in [3, 5, 7, 9]:
    ak = [a_p(p, n) for n in range(1, K+2)]
    print('p =', p, 'Kashaev sequence matches OEIS data:', [int(x) for x in ak[:len(kash[p])]] == kash[p])
    c, d = Fr((p-2)**2, 8*p), Fr(1, 8*p)
    b = [sum(comb(n, k)*c**(n-k)*d**k*ak[k] for k in range(n+1)) for n in range(K)]
    m = len(data[p])
    match = [int(x) for x in b[:m]] == data[p] and all(x.denominator == 1 for x in b)
    alpha = sfrac(b, K-2)
    want = []
    for kk in range(1, len(alpha)+1):
        n = (kk+1)//2
        want.append(Fr(n*(p*n-1), 2) if kk % 2 else Fr(n*(p*n+1), 2))
    good = alpha == want
    ok &= good and match
    print('   b_p(n) integral and = OEIS data (%d terms): %s;  S-fraction alpha_k as conjectured (%d levels): %s' % (m, match, len(alpha), good))
    print('   alpha =', [str(x) for x in alpha[:8]])
# the printed a(7) of A208731 is 11842303; the binomial-sum formula of the entry (and the S-fraction) give 1184112303
p = 7; ak = [a_p(p, n) for n in range(1, 10)]; c, d = Fr((p-2)**2, 8*p), Fr(1, 8*p)
b7 = sum(comb(7, k)*c**(7-k)*d**k*ak[k] for k in range(8))
print('A208731 a(7): formula gives', b7, '; OEIS data shows 11842303')
print('ALL OK' if ok else 'FAILURE')
# 3) numerical sanity check of the weight: moments of y = 4x^2 under w(x) = x sinh(pi x)/(cosh(2 pi x) + cos(pi theta)) on (0, inf)
import mpmath as mp
mp.mp.dps = 30
for theta in [Fr(2, 5), Fr(2, 7)]:
    th = mp.mpf(theta.numerator)/theta.denominator
    w = lambda x: x*mp.sinh(mp.pi*x)/(mp.cosh(2*mp.pi*x) + mp.cos(mp.pi*th))
    m0 = mp.quad(w, [0, mp.inf])
    print('theta', theta, 'int w =', mp.nstr(m0, 15), ' theta/(8 sin(pi theta/2)) =', mp.nstr(th/(8*mp.sin(mp.pi*th/2)), 15))
    for k in range(6):
        mk = mp.quad(lambda x: (4*x*x)**k*w(x), [0, mp.inf])/m0
        assert abs(mk - mp.mpf(M(theta, k).numerator)/M(theta, k).denominator) < mp.mpf(10)**(-18)*max(1, abs(mk))
    print('   moments of 4x^2 under w equal M_0..M_5: True')
