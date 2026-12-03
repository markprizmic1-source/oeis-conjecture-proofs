import random, exact2 as X, cypari2
pari=cypari2.Pari(); pari.allocatemem(10**9)
# (1) deeper brute force for cases declared soluble
random.seed(1); un=0; n=0
for _ in range(3000):
    d=random.choice([1,-1])*random.choice([1,2,3,5,6,7,10,11,13,14,15]); b=random.randint(-200,200)
    if b==0: continue
    if not X.q2sol(d,b): continue
    n+=1; found=False
    for M in range(1024):
        for e in (range(1,1024,2) if M%2==0 else range(0,1024)):
            V=d*M**4+b*e**4
            if V==0: found=True; break
            w=X.v2(V)
            if w%2==0 and w<=8 and (V>>w)%8==1: found=True; break
        if found: break
    if not found: un+=1; print("declared soluble, no witness mod 2^10:",d,b)
print("declared soluble:",n,"without a witness:",un)
# (2) exact bound vs PARI on small a
viol=0;c=0;tight=0
for a in list(range(1,1500))+list(range(-1499,0)):
    f=X.factor(abs(a))
    if any(e>=4 for e in f.values()): continue
    B=X.bound(a); r=pari(f"ellrank(ellinit([0,0,0,{a},0]))"); lo,hi=int(r[0]),int(r[1]); c+=1
    if lo>B: viol+=1; print("VIOLATION",a,B,lo,hi)
    if B>hi: pass
    if lo==B: tight+=1
print("exact bound vs PARI: curves",c,"violations",viol,"tight",tight)
