import importlib.util,math,sys
spec=importlib.util.spec_from_file_location("ck","ck_min_m.py");ck=importlib.util.module_from_spec(spec);spec.loader.exec_module(ck)
def HSRc(g,n,n1,N):   # corrected functional equation
    F=ck.rat([1,0,-2*g,0,-(n-1)],ck.pmul([1,0,(n1-1)],[1,-2*g,-(n-1)]),N);R=[1]
    for i in range(1,N):
        p=sum(F[i-2*j]*R[j] for j in range(i//2+1));v=p-sum(R[j]*R[i-j] for j in range(1,i));assert v%2==0;R.append(v//2)
    return R
def series(g,n,n1,d,r,s,rho,N,corr=True):
    loc=ck.rat([1,-g],[1,-2*g,-(n-1)],N);R=HSRc(g,n,n1,N) if corr else ck.HSR(g,n,n1,N)
    q=[]
    for i in range(N): q.append(loc[i]-sum(R[j]*q[i-j] for j in range(1,i+1)))
    q=ck.onefactor(q,1,-r,N);q=ck.onefactor(q,2,rho+d-1-s,N);return loc,q
def least(g,n,n1,d,r,s,rho,corr=True,Nmax=1100):
    N=64
    while N<=Nmax:
        m=ck.least(*series(g,n,n1,d,r,s,rho,N,corr))
        if m is not None: return m
        N*=2
    return None
# Lemma 2.14 nonnegativity with corrected G, numerically
for g in range(0,5):
  for n in range(0,7):
    for n1 in range(n%2,n+1,2):
      if 2*g+n<=2 or (g==0 and n<3): continue
      N=60;lg=None
      F=ck.rat([1,0,-2*g,0,-(n-1)],ck.pmul([1,0,(n1-1)],[1,-2*g,-(n-1)]),N)
      # log G >= 0  <=>  checked via the closed form coefficients
      import fractions
      a=[0]*N
      # c_i = coefficient of t^i in log G
      al=[2*g,(n-1)]
      pw=[2]+[0]*(N)   # alpha^i+beta^i via recurrence
      pw[1]=2*g
      for i in range(2,N): pw[i]=2*g*pw[i-1]+(n-1)*pw[i-2]
      for i in range(1,N):
          v=fractions.Fraction(pw[i],i)
          if i%2==0:
              k=i//2; v+=fractions.Fraction(-pw[k]+(1-n1)**k,k)
          assert v>=0,(g,n,n1,i,v)
print("corrected Lemma 2.14: log G has nonnegative coefficients (t^1..t^59) on the grid")
print("least m with the corrected series, versus BCL's M")
print("g n n1 d r s rho | m_corr  m_printed | M_BCL")
rows=[]
for (g,n,n1,d,rho) in [(0,3,3,3,0),(0,3,1,2,0),(0,4,4,4,0),(1,1,1,1,1),(1,3,3,3,1)]:
    for r in ([0] if g==0 else [0,1,2]):
        for s in range(0,6):
            sb=max(s+1-rho-d,0); M=4**(r+sb+2)
            mc=least(g,n,n1,d,r,s,rho,True); mp=least(g,n,n1,d,r,s,rho,False)
            print(g,n,n1,d,r,s,rho,"|",mc,mp,"|",M,flush=True); rows.append((g,n,n1,d,r,s,rho,mc,mp,M))
for g in (2,3,4):
    for r in range(0,4):
        mc=least(g,0,0,0,r,0,1,True); mp=least(g,0,0,0,r,0,1,False)
        print(g,0,0,0,r,0,1,"|",mc,mp,"|",4**(r+2),flush=True)
