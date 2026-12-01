from hank import A,B,bareiss
import math
for name,seq,lim in [('B',B,125/16),('A',A,((1+2**.5)**4/4)**2)]:
    D=[1]+[bareiss([[seq(i+j) for j in range(n+1)] for i in range(n+1)]) for n in range(36)]
    al=[D[k+1]*D[k-1]/D[k]**2 for k in range(1,36)]
    print(name,'limit',lim,'alpha_k k=25..35:',[round(a,5) for a in al[24:]])
    print('   log D_n/n^2 at n=35:',math.log(D[36])/35**2,' log cap=',math.log(lim**.5))
