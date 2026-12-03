# crude 3-isogeny bound for y^2 = x^3 - k^2 :  rank <= s1 + s2 + 1,
#   s1 = #{p | k : p = 1 mod 4},  s2 = #{p | k : p = +-1 mod 12}   (to be validated against PARI)
import cypari2, sys, time
pari=cypari2.Pari(); pari.allocatemem(2*10**9)
def fac(n):
    f={};p=2
    while p*p<=n:
        while n%p==0: f[p]=f.get(p,0)+1; n//=p
        p+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def crude(k):
    f=fac(k)
    return sum(1 for p in f if p%4==1)+sum(1 for p in f if p%12 in (1,11))+1
if __name__=="__main__":
    viol=0;n=0;t=time.time();first={}
    for k in range(1,2501):
        f=fac(k)
        if any(e>=3 for e in f.values()): continue
        r=pari(f"ellrank(ellinit([0,0,0,0,-{k}^2]))"); lo,hi=int(r[0]),int(r[1]); n+=1
        B=crude(k)
        if lo>B: viol+=1; print("VIOLATION",k,fac(k),"crude",B,"rank",lo,hi)
        if lo==hi and lo not in first: first[lo]=k
    print("curves",n,"violations",viol,"first k by rank",sorted(first.items()),"ms/curve %.1f"%((time.time()-t)/n*1000))
