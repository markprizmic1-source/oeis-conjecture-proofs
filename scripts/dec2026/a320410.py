# A320410: verify the matrix lemma N_m = (1/4) D M_{m+1} D and CF(4t) = 6 CF(t) numerically.
from fractions import Fraction as F
from mpmath import mp, mpf, floor
def A(x): return [[x,1],[1,0]]
def mul(X,Y): return [[sum(X[i][k]*Y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
c=lambda m:5*24**(m-2)
M=[mul(mul(A(1),A(1)),A(1))]; N=[mul(mul(A(6),A(6)),A(6))]
for m in range(2,9):
    M.append(mul(mul(M[-1],A(c(m))),M[-1])); N.append(mul(mul(N[-1],A(6*c(m))),N[-1]))
for i in range(len(N)-1):
    Mn=M[i+1]; Nm=N[i]
    assert [[4*Mn[0][0],Mn[0][1]],[Mn[1][0],F(Mn[1][1],4)]]==[[Nm[0][0],Nm[0][1]],[Nm[1][0],Nm[1][1]]]
print("lemma N_m = D M_{m+1} D / 4 holds for m=2..9")
def a(n):
    v=((n+1)&-(n+1)).bit_length()-1
    return 5*24**(v-2) if v>=2 else 1
mp.dps=3000
t=mpf(0)
for n in reversed(range(1,600)): t=1/(a(n)+t)
t=a(0)+t
print(mp.nstr(t,30))
x=4*t; cf=[]
for i in range(120):
    d=int(floor(x)); cf.append(d); x=1/(x-d)
assert cf==[6*a(n) for n in range(120)]
print("CF(4t) = 6*CF(t) for first 120 digits")
