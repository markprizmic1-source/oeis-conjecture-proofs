from legk import A, A5258, V
from math import comb
for p,k in [(5,2),(7,2),(5,3)]:
    n=p**k-p**(k-1); M=p**(k+4)
    r116=A(n,n,1,M); r301=A(n,-n,-1,M)
    print(p,k,'A364116 a(n)-1 mod p^(k+2):',(r116-1)%p**(k+2),' A364301:',(r301-1)%p**(k+2),' A5258(n)-1 v:',[e for e in range(8) if (A5258(n)-1)%p**e==0][-1])
    m=p**k; M=p**(k+4)
    r116=A(m,m,1,M); r301=A(m,-m,-1,M)
    print('   a(p^k): A364116-(2p^k+1) mod p^(k+3):',(r116-2*m-1)%p**(k+3),' A364301-(2p^k-1):',(r301-2*m+1)%p**(k+3))
