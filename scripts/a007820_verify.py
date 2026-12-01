# Verifies: for odd m, h_k(1..m) == (m*(m+k)//2)*h_{k-1}(R) mod m^2 for odd k, R={-(m-1)/2..(m-1)/2};
# hence m^2 | S(2m,m)=h_m(1..m); and m^2 | S(m+k,m) for odd k with m|k.
def hs(vals,K):
    a=[1]+[0]*K
    for x in vals:
        for i in range(1,K+1): a[i]+=x*a[i-1]
    return a
bad=0; checked=0
for m in range(1,152,2):
    K=4*m+3
    A=hs(range(1,m+1),K); R=list(range(-(m-1)//2,(m-1)//2+1)); B=hs(R,K)
    assert all(B[k]==0 for k in range(1,K+1,2))
    for k in range(1,K+1,2):
        lhs=A[k]%(m*m); rhs=(m*(m+k)//2*B[k-1])%(m*m); checked+=1
        if lhs!=rhs: bad+=1
    assert A[m]%(m*m)==0
    for k in range(m,K+1,2*m): assert A[k]%(m*m)==0   # odd multiples of m
print('checked',checked,'bad',bad)
