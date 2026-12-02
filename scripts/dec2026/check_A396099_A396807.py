from ratfunc_modcheck import *
one=R([1])
# A396099 candidate mod 4
A=X+R([0,0,1])+R([0,0,0,1,3,3,1])/R([1,0,0,0,-1])
A2=A.comp(A); A3=A.comp(A2)
print('A396099 eq mod4:',eqmod(A, X+A2*A3, 4))
# conj 3: A(A(x)) == x + c x^2 mod 4 ? find low coeffs
def ser(r,N):
    n=r.n+[0]*(N+1); d=r.d+[0]*(N+1); q=[0]*(N+1)
    for k in range(N+1): q[k]=n[k]-sum(q[i]*d[k-i] for i in range(k))
    return q
s=ser(A2,12); print('A(A) mod4',[c%4 for c in s])
print('A2 == x+2x^2 mod 4:',eqmod(A2, X+R([0,0,2]),4))
B=A-X*A3; sb=ser(B,12); print('A-xA3 mod4',[c%4 for c in sb])
print('A-xA3 == x+0x^2 + 2x^3/(1-x):',eqmod(B, X+R([0,0,sb[2]])+R([0,0,0,2])/R([1,-1]),4))
# A396807: x + A5*A6 with A = x/(1-x) mod 10
f=X/(one-X); F=[X]
for k in range(6): F.append(f.comp(F[-1]))
print('A396807 mod10:',eqmod(f, X+F[5]*F[6], 10))
