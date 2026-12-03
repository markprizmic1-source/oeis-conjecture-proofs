import cypari2, time
pari=cypari2.Pari(); pari.allocatemem(5*10**9)
S=[3741870,5290230,6064410,6670290,6838590,7483740,7612770,7646430,8622570,9024510,9161130,9598710]
for m in S:
    t=time.time()
    pari(f"E=ellinit([0,0,0,0,-432*{m}^2]); R=ellrankinit(E); B=R[3][1];")
    pol=pari("B.pol"); cyc=pari("B.cyc"); disc=pari("B.disc")
    cert=pari("bnfcertify(B)")
    r=pari("ellrank(R)")
    print(m,"pol",pol,"disc",disc,"cyc",cyc,"bnfcertify",cert,"rank bounds",r[0],r[1],"%.1fs"%(time.time()-t),flush=True)
# rank-6 curve itself
pari("E=ellinit([0,0,0,0,-432*9902523^2]); R=ellrankinit(E); B=R[3][1];")
print("9902523 certify",pari("bnfcertify(B)"),"ellrank",pari("z=ellrank(R); [z[1],z[2],z[3]]"))
print("points",pari("z[4]"))
print("regulator",pari("matdet(ellheightmatrix(E,z[4]))"))
