# Exact check: the rational candidates satisfy the defining equations mod 4 / mod 3.
# All candidate denominators have constant term 1, so they are invertible.
from ratfunc_modcheck import *
one=R([1])
A=X/(one-X)+R([0,0,0,2])/R([1,0,0,0,0,0,-1])
g=X*A+X*A**2
print('A372577 mod 4:',eqmod(A**2, A.comp(A.comp(g)), 4))
f=X/(one-X); X2=R([0,0,1]); X3=R([0,0,0,1])
print('A377100 mod 3:',eqmod(f, strip(f.comp(X3)/f.comp(X2))+f**2, 3))
