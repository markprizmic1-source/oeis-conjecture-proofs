import numpy as np, sys
N=int(sys.argv[1]); M=int(sys.argv[2])
pw=np.zeros(N,dtype=np.int64); pw[0]=1
P=pw.copy(); A=P.copy()
for j in range(1,2*N+2):
    new=np.zeros(N,dtype=np.int64); new[1:]=pw[:-1]; pw=(new-pw)%M
    fac=(-pw)%M; fac[0]=(fac[0]+1)%M
    v=j//2  # P_j has x-valuation >= floor(j/2)
    if v>=N: break
    P=np.convolve(P,fac)[:N]%M
    A=(A+P)%M
np.save(f'a_{N}_{M}.npy',A)
