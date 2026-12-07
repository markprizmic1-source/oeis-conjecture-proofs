from math import isqrt
# minimal number of vertices (lattice corners) of an n-omino: claimed n + floor(sqrt(4n-3)) + 2
def ceil2sqrt(n):  # ceil(2 sqrt n) = smallest m with m^2 >= 4n
    m=isqrt(4*n)
    return m if m*m>=4*n else m+1
for n in range(1,200000):
    assert ceil2sqrt(n)==isqrt(4*n-3)+1
# brute force over fixed polyominoes up to n=9
def polys(N):
    cur={frozenset([(0,0)])}; out={1:cur}
    for n in range(2,N+1):
        nxt=set()
        for P in cur:
            for (x,y) in P:
                for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                    c=(x+dx,y+dy)
                    if c in P: continue
                    Q=P|{c}; mx=min(a for a,b in Q); my=min(b for a,b in Q)
                    nxt.add(frozenset((a-mx,b-my) for a,b in Q))
        cur=nxt; out[n]=cur
    return out
D=polys(9)
data=[4,6,8,9,11,12,14,15,16]
for n in range(1,10):
    mv=min(len({(x+i,y+j) for (x,y) in P for i in (0,1) for j in (0,1)}) for P in D[n])
    assert mv==n+isqrt(4*n-3)+2==n+ceil2sqrt(n)+1, (n,mv)
print("A121150: identity ceil(2 sqrt n) = floor(sqrt(4n-3))+1 (n<2e5) and brute-force minima (n<=9) verified")
