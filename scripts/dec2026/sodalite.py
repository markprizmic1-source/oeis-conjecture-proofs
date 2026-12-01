# Sodalite (SOD) net vertices: truncated-octahedron cages centred at bcc points 4Z^3 u 4Z^3+(2,2,2);
# cage vertices = all permutations of (0,+-1,+-2). Theta series about a cage centre.
import itertools
L=40
V=set()
base=set()
for p in itertools.permutations((0,1,2)):
    for s1 in (1,-1):
        for s2 in (1,-1):
            v=list(p); 
            v=[v[0]*(s1 if v[0] else 1), v[1], v[2]]
            base.add(tuple(c*(s1 if c==1 else (s2 if c==2 else 1)) for c in p))
base={tuple(sgn) for sgn in base}
cnt={}
R=int((8*L+5)**0.5)+4
for cx in range(-R,R+1):
  for cy in range(-R,R+1):
    for cz in range(-R,R+1):
      if not ((cx%4==0 and cy%4==0 and cz%4==0) or (cx%4==2 and cy%4==2 and cz%4==2)): continue
      for b in base:
        V.add((cx+b[0],cy+b[1],cz+b[2]))
for v in V:
    n=sum(c*c for c in v)
    if n<=8*L+5: cnt[n]=cnt.get(n,0)+1
a=[1,1,2,3,1,3,3,3,4,4,2,2,7,3,5,6,2,4,7,3,4,7,5,8,5,4,4,8,5,6,7,2,9,11,3,8,9,4,6,5,7]
print(len(base),'vertices per cage')
ok=all(cnt.get(8*n+5,0)==24*a[n] for n in range(0,40)) and all(k%8==5 for k in cnt)
print('theta = 24*sum a(n) q^(8n+5):',ok, [cnt.get(8*n+5,0) for n in range(6)])
