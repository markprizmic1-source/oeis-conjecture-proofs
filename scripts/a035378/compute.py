# a(n) = [x^n] sum_k prod_{j<=k} (1-(x-1)^j)   (A035378), computed mod M
import numpy as np, sys
N=int(sys.argv[1]); M=eval(sys.argv[2])
from math import comb
# (x-1)^j truncated, mod M, built incrementally
pw=np.zeros(N,dtype=object); pw[0]=1
P=np.zeros(N,dtype=object); P[0]=1
A=P.copy()
for j in range(1,2*N+2):
    # pw = pw*(x-1)
    new=np.zeros(N,dtype=object); new[1:]=pw[:-1]; new-=pw; pw=new% M
    fac=(-pw)%M; fac[0]=(fac[0]+1)%M
    P=np.convolve(P,fac)[:N]%M
    A=(A+P)%M
print(' '.join(str(int(v)) for v in A))
