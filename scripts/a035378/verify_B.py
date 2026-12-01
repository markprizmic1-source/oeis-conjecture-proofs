# Theorem B check on data: a(5^l m - 4) == 3 a(5^l m - 3) (mod 5^l); also Goswami's a(5^l m - j)==0, j=1,2
import numpy as np
A=np.load('a_2500_15625.npy'); N=len(A)
for l in [1,2,3,4,5]:
    q=5**l; ms=[m for m in range(1,N//q+1) if q*m-1<N]
    print(l,len(ms),all((A[q*m-4]-3*A[q*m-3])%q==0 for m in ms),
          all(A[q*m-1]%q==0 and A[q*m-2]%q==0 for m in ms))
