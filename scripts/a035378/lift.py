from math import comb, gcd
def v5(z):
    if z==0: return 99
    v=0
    while z%5==0: z//=5; v+=1
    return v
for lam in [1,2,3]:
    q=5**lam; bad=0; worst=99
    for m in range(1,6):
        K=q*m
        for n in range(1,3000):
            if gcd(n,6)!=1: continue
            y=(n*n-1)//24
            for (val,name) in [(n*comb(y,K-4)*(3*y+9-2*K),'rel'),(n*comb(y,K-1),'K-1'),(n*comb(y,K-2),'K-2')]:
                if val%q: bad+=1; worst=min(worst,v5(val)); ex=(name,m,n)
    print(lam,'bad',bad,'worst v5',worst, ex if bad else '')
