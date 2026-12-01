from math import comb
def D(n): return sum(comb(n,k)**2*comb(2*k,k)*comb(2*n-2*k,n-k) for k in range(n+1))
cands={'franel':lambda k:sum(comb(k,j)**3 for j in range(k+1)),
       'ap2':lambda k:sum(comb(k,j)**2*comb(k+j,j) for j in range(k+1)),
       'c2kk_sq':lambda k:comb(2*k,k)**2,
       'zag_c': lambda k:sum(comb(k,j)**2*comb(2*j,j) for j in range(k+1)),
       'sq_binom3': lambda k:sum(comb(k,j)**2*comb(2*j,j)*(-3)**(k-j) for j in range(k+1)),
       'yang': lambda k:sum(comb(k,j)*comb(2*j,j)*comb(2*k-2*j,k-j) for j in range(k+1))}
for name,g in cands.items():
    for c in range(-20,21):
        if all(sum(comb(n,k)*c**(n-k)*g(k) for k in range(n+1))==D(n) for n in range(8)):
            print('D = binomial transform of',name,'with c=',c)
    # also D_n = sum C(n,k) c^{n-k} g(k) with weights maybe 4^? try D_n = sum C(n,k)(-1)^? ...
