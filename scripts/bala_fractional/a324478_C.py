"""A324478 (Bala 2023): C(r)*(4n)!/(n!(n+r)!^3) is an integer for all n>=0 with C(r)=(4r)!/(8 r!), r>=1.
v_p of the product = sum_e phi(x_e,y_e), x_e={n/p^e}, y_e={r/p^e}, phi(x,y)=[4x]+[4y]-3[x+y] >= 0 (proof.md).
For p=2 we need sum_e phi >= 3: shortest path in a finite carry automaton (exact)."""
import heapq
# state: (n_{e-2}, r_{e-2}, carry_in to position e-1, seen_r_one)
# reading bits (a,b)=(n_{e-1},r_{e-1}) produces phi_e = 2a+n_{e-2} + 2b+r_{e-2} - 3*carry_out
start=(0,0,0,False)
dist={start:0}; pq=[(0,start)]; best=None
while pq:
    d,s=heapq.heappop(pq)
    if d>dist.get(s,1e9): continue
    n2,r2,c,seen=s
    if seen and n2==0 and r2==0 and c==0:   # all further bits zero => all further phi_e = 0
        best=d if best is None else min(best,d)
    for a in (0,1):
        for b in (0,1):
            co=(a+b+c)>=2
            phi=2*a+n2+2*b+r2-3*co
            assert phi>=0
            t=(a,b,int(co),seen or b==1)
            nd=d+phi
            if nd<dist.get(t,1e9): dist[t]=nd; heapq.heappush(pq,(nd,t))
print('min over n>=0, r>=1 of v_2((4r)!/r! * (4n)!/(n!(n+r)!^3)) =',best)
assert best>=3
