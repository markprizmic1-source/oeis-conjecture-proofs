from math import comb
# A272934: d with d(d+1)/2 | 2^d - 1; claim d == 2 (mod 4) for d > 1.
D=[d for d in range(1,20001) if (pow(2,d,d*(d+1)//2)-1)%(d*(d+1)//2)==0]
assert D[:8]==[1,2,6,18,42,126,162,378], D[:8]
assert all(d%4==2 for d in D[1:])
print("A272934: %d terms <= 20000, all == 2 mod 4 after the first"%len(D))
# A212329: a(n)=7a(n-1)-7a(n-2)+a(n-3), a = 0,5,36; claim: p == +-1 mod 8 => p | a(p-1); p == +-3 mod 8 => p | a(p+1)
a=[0,5,36]
for n in range(3,6000): a.append(7*a[-1]-7*a[-2]+a[-3])
P=[p for p in range(3,5000) if all(p%q for q in range(2,int(p**.5)+1))]
for p in P:
    if p%8 in (1,7): assert a[p-1]%p==0
    else: assert a[p+1]%p==0
print("A212329: prime claim verified for 3 <= p < 5000")
# A367872: a(n) = C(5n+2,n)(n+3)/(4n+3); claim (n+1) | a(n); a(n)/(n+1) = 3R(5,3;n) + R(5,-2;n+1)
def R(k,r,m): return comb(k*m+r,m)-k*comb(k*m+r-1,m-1) if m>0 else 1
for n in range(0,400):
    num=comb(5*n+2,n)*(n+3); assert num%(4*n+3)==0
    a_=num//(4*n+3); assert a_%(n+1)==0
    assert a_//(n+1)==3*R(5,3,n)+R(5,-2,n+1)
print("A367872: identity a(n)/(n+1) = 3R(5,3;n)+R(5,-2;n+1) verified n<400")
