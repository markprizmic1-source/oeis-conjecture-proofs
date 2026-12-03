import cypari2, sel3
pari=cypari2.Pari(); pari.allocatemem(2*10**9)
bad=0; diff=0; cnt=0; par=0
for m in range(3,1500):
    f=sel3.factor(m)
    if any(e>=3 for e in f.values()): continue
    d=sel3.selmer(m); dr=sel3.selmer(m,True)
    r=pari(f"ellrank(ellinit([0,0,0,0,-432*{m}^2]))")
    lo,hi=int(r[0]),int(r[1])
    cnt+=1
    if dr!=d: diff+=1
    if hi>d-1 and lo>d-1: bad+=1; print("VIOLATION",m,d,lo,hi)
    if lo==hi and (d-1-lo)%2: par+=1; print("parity",m,d,lo)
    if dr<d: print("relaxed smaller?!",m)
print("checked",cnt,"violations",bad,"relaxed!=true",diff,"parity fails",par)
