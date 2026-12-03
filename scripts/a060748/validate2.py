import cypari2, sel3, sys
pari=cypari2.Pari(); pari.allocatemem(2*10**9)
bad=0; cnt=0; par=0; tight=0
for m in range(1500,30000):
    f=sel3.factor(m)
    if any(e>=3 for e in f.values()): continue
    d=sel3.selmer(m)
    r=pari(f"ellrank(ellinit([0,0,0,0,-432*{m}^2]))"); lo,hi=int(r[0]),int(r[1]); cnt+=1
    if lo>d-1: bad+=1; print("VIOLATION",m,d,lo,hi,flush=True)
    if lo==hi and (d-1-lo)%2: par+=1; print("parity",m,d,lo,flush=True)
    if lo==d-1: tight+=1
print("checked",cnt,"violations",bad,"parity fails",par,"bound tight",tight)
