\\ A276469: C_m(k) mod m.  Checks the corrected conj. 2, conj. 3, and the characterization of conj. 4.
bad=0; c2=0; c2orig=0; c3=0; c4=0; allone=0; nonone=0;
for(m=2, 420, P=polcyclo(m); v=vector(m,k, lift(Mod(subst(P,'x,k-1),m)));\
  f=factor(m); if(isprime(m), if(v!=vector(m,k,if(k==2,0,1)), bad++); next);\
  if(#f~==1, p=f[1,1]; e=f[1,2];\
     if(p==2, w=vector(m,k, if((k-1)%2,2,1)); if(v!=w, bad++, c2++); if(v==vector(m,k,if((k-1)%2,1,0)), c2orig++),\
        w=vector(m,k, if((k-1)%p==1, p, 1)); if(v!=w, bad++, c3++)); next);\
  Pm=f[#f~,1]; a=f[#f~,2]; d=m/Pm^a;\
  w=vector(m,k, my(kk=(k-1)%Pm); if(kk!=0 && znorder(Mod(kk,Pm))==d, Pm, 1));\
  if(v!=w, bad++; print("mismatch m=",m), c4++);\
  if(w==vector(m,k,1), allone++, nonone++));
print("bad=",bad," conj2(corrected) ok=",c2," conj2(as stated) holds=",c2orig," conj3 ok=",c3," composite ok=",c4," all-ones=",allone," with P=",nonone);
