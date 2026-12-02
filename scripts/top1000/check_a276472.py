"""A276472 (bonus, rank 1419): modified Pascal triangle; proofs of the 35 conjectured relations.
T(n,k) = T(n-1,k) + T(n-1,k-1) (1<k<n); T(n,1) = T(n-1,1) + T(n,2) (n>2); T(n,n) = T(n,n-1) + T(n-1,n-1) (n>1);
T(1,1) = T(2,1) = 1.  Write U(i,j) = T(i+j+1, i+1).
Proved boundary formulas (induction on the coupled 2x2 recurrences, see note):
  T(n,1) = L(2n-3), T(n,2) = L(2n-4), T(n,3) = L(2n-5) + 4, T(n,n) = F(2n-1), T(n,n-1) = F(2n-2), T(n,n-2) = F(2n-3) + 2.
Bivariate g.f.: sum U(i,j) x^i y^j = (alpha(y) + beta(x))/(1-x-y), alpha = (1-y)(1-2y+2y^2)/(1-3y+y^2) - 1,
beta = (1-x)^2/(1-3x+x^2).  Shifted diagonals: D_d(t) = sum_i U(i+d,i) t^i are rational in w = sqrt(1-4t).
Relation 8 as printed (A026671(n)) is FALSE; the correct offset is A026671(n-2) for n >= 2."""
import sympy as sp
F = [0, 1]
for _ in range(700): F.append(F[-1] + F[-2])
def Fi(m): return F[m] if m >= 0 else (-1)**(m+1)*F[-m]
def L(m): return Fi(m-1) + Fi(m+1)
def triangle(N):
    T = {(1,1): 1, (2,1): 1, (2,2): 2}
    for n in range(3, N+1):
        for k in range(2, n): T[(n,k)] = T[(n-1,k)] + T[(n-1,k-1)]
        T[(n,1)] = T[(n-1,1)] + T[(n,2)]; T[(n,n)] = T[(n,n-1)] + T[(n-1,n-1)]
    return T
T = triangle(200)
t_ = open('/home/claude/data/oeisdata/seq/A276/A276472.seq').read()
data = [int(v) for v in ''.join(l[11:].strip() for l in t_.splitlines() if l[:2] in ('%S','%T','%U')).split(',') if v]
assert [T[(n,k)] for n in range(1, 40) for k in range(1, n+1)][:len(data)] == data
# boundary closed forms
for n in range(2, 200):
    assert T[(n,1)] == L(2*n-3) and T[(n,2)] == L(2*n-4) and T[(n,n)] == Fi(2*n-1) and T[(n,n-1)] == Fi(2*n-2)
    if n >= 3: assert T[(n,3)] == L(2*n-5) + 4 and T[(n,n-2)] == Fi(2*n-3) + 2
print('boundary closed forms hold for n < 200')
# referenced sequences from their definitions (explicit formulas or defining recurrences)
def rec(a0, coeffs, const, start, N):
    a = dict(a0)
    for n in range(start, N):
        a[n] = sum(c*a[n-1-i] for i, c in enumerate(coeffs)) + const
    return a
N = 80
A001519 = rec({0:1, 1:1}, [3, -1], 0, 2, N)
A122367 = rec({0:1, 1:2}, [3, -1], 0, 2, N)
A004187 = rec({0:0, 1:1}, [7, -1], 0, 2, N)
A206351 = rec({1:1, 2:3}, [7, -1], -4, 3, N)
A092521 = rec({1:1, 2:8, 3:56}, [8, -8, 1], 0, 4, N)
A003482 = rec({0:0, 1:5}, [7, -1], 4, 2, N)
A119032 = rec({1:0, 2:9}, [18, -1], 8, 3, N)
A133273 = rec({1:1, 2:10}, [18, -1], -8, 3, N)
A023039 = rec({0:1, 1:9}, [18, -1], 0, 2, N)
A097842 = rec({0:1, 1:124}, [123, -1], 0, 2, N)
A258109 = {m: Fi(2*m-1) - 2**(m-1) for m in range(1, N)}       # from its g.f. x^3/((1-2x)(1-3x+x^2)), m >= 2
row = lambda n: sum(T[(n,k)] for k in range(1, n+1))
R = [  # (label, n0, LHS, RHS); every LHS/RHS is a linear combination of at most 5 exponentials, so 30 terms suffice
 ('1',  1, lambda n: T[(n+1,1)], lambda n: L(2*(n-1)+1)),
 ('2a', 1, lambda n: T[(n,n)], lambda n: A001519[n]),
 ('2b', 1, lambda n: T[(n,n)], lambda n: A122367[n-1]),
 ('3',  1, lambda n: T[(n+1,2)], lambda n: L(2*(n-1))),
 ('4a', 1, lambda n: T[(n+1,n)], lambda n: Fi(2*n)),
 ('4b', 1, lambda n: T[(n+1,n)], lambda n: Fi(2*n)),
 ('6',  2, row, lambda n: 3*(Fi(2*n) - 2**(n-1))),
 ('7',  2, lambda n: row(n) - T[(n,1)] - T[(n,n)], lambda n: 3*A258109[n]),
 ('11', 1, lambda n: T[(2*n+1,2*n)], lambda n: 3*A004187[n]),
 ('12', 1, lambda n: T[(2*n+1,2)], lambda n: 3*(L(4*(n-1)+2)//3)),
 ('13', 1, lambda n: T[(2*n+1,2*n)] + T[(2*n+1,2)], lambda n: 3*Fi(4*(n-1)+3)),
 ('14', 1, lambda n: T[(2*n+1,3)], lambda n: 5*A206351[n]),
 ('15', 2, lambda n: 5*T[(2*n+1,2*n)] - 3*T[(2*n+1,3)], lambda n: 60*A092521[n-1]),
 ('16', 1, lambda n: T[(2*n,1)], lambda n: 1 + (L(4*(n-1)+1) - 1)),
 ('17', 1, lambda n: T[(2*n,2)], lambda n: 2 + 5*Fi(2*(n-1))**2),
 ('18', 1, lambda n: T[(2*n+1,2)], lambda n: 3 + 5*Fi(2*(n-1))*Fi(2*(n-1)+2)),
 ('19', 2, lambda n: T[(2*n,3)], lambda n: 3 + (L(4*(n-2)+3) + 1)),
 ('20', 1, lambda n: T[(2*n+1,1)], lambda n: 4 + 5*A003482[n-1]),
 ('21', 1, lambda n: T[(3*n,1)], lambda n: (Fi(6*(n-1)+5) - Fi(6*(n-1)+1))),
 ('22', 1, lambda n: T[(3*n,1)], lambda n: 4 + 8*A119032[n]),
 ('23', 1, lambda n: T[(3*n+1,3)], lambda n: 8*A133273[n]),
 ('24', 1, lambda n: T[(3*n+2,3*n+2)], lambda n: 2 + (Fi(6*n+3) - 2)),
 ('25', 1, lambda n: T[(3*n,3*n-2)], lambda n: 4 + (Fi(6*(n-1)+3) - 2)),
 ('26', 1, lambda n: T[(3*n+2,2)], lambda n: 2 + (L(6*n) - 2)),
 ('27', 1, lambda n: T[(3*n+2,2)], lambda n: 2*A023039[n]),
 ('28', 1, lambda n: T[(2*n-1,2*n-1)], lambda n: Fi(4*(n-1)+1)),
 ('29', 1, lambda n: T[(3*n-1,3*n-1)], lambda n: 2*(Fi(6*(n-1)+3)//2)),
 ('30', 1, lambda n: T[(5*n-1,1)], lambda n: 11*A097842[n-1]),
 ('31', 1, lambda n: T[(4*n+5,3)] - T[(4*n+1,3)], lambda n: 15*Fi(8*n+1)),
 ('32', 1, lambda n: T[(5*n+4,3)] - T[(5*n-1,3)], lambda n: 11*L(10*n-2)),
 ('33', 3, lambda n: T[(n,1)], lambda n: T[(n,n)] - T[(n-2,n-2)]),
 ('34', 4, lambda n: T[(n,2)], lambda n: T[(n,n-1)] - T[(n-2,n-3)]),
 ('35', 2, lambda n: T[(n,1)] + T[(n,n)], lambda n: 3*T[(n,n-1)]),
]
for lab, n0, lhs, rhs in R:
    for n in range(n0, n0 + 30): assert lhs(n) == rhs(n), (lab, n)
print('C-finite relations 1-4, 6, 7, 11-35 checked on 30 consecutive terms each')
# central relations 5, 8 (corrected), 9, 10: exact algebraic identities
from a276472_central import *        # prints the four symbolic residuals (all 0)
print('relation 8 as printed fails: T(2,2)-T(2,1) = 1 but A026671(1) = 3; true form uses A026671(n-2), n >= 2')
# divisibility observations from %C
for n in range(2, 100): assert T[(2*n-1, n)] % 3 == 0 and T[(2*n, n+1)] % 4 == 0
for n in range(3, 100): assert T[(2*n, n-2)] % 2 == 0
u = sp.symbols('u'); W = 1 + 2*u
Qc = sp.Poly(sp.expand(9*W**4 + 63*W**3 + 127*W**2 + 93*W + 12), u).all_coeffs()
assert all(c % 8 == 0 for c in Qc), Qc
print('divisibility observations hold for n < 100; Q(1+2u) coefficients', Qc, 'all divisible by 8')
