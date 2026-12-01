\\ check: every prime p = 7 mod 8 below 10^5 represents +2 by x^2-p*y^2 (via qfbsolve)
bad=0; forprime(p=7,10^5, if(p%8==7, if(qfbsolve(Qfb(1,0,-p),2)==0, bad++; print(p)))); print("bad=",bad);
\q
