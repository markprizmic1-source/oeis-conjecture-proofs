// Upper bound for rank of E_a: y^2 = x^3 + a x  (a != 0, 4th-power-free) from the two 2-isogeny Selmer groups,
// using the conditions at the real place and at odd primes dividing a (conditions at 2 are dropped, so this is an upper bound).
//   S(a)  = { d | a squarefree, signed : N^2 = d M^4 + (a/d) e^4 soluble in R and Q_p, p odd, p | a }
//   rank <= log2|S(a)| + log2|S(-4a)| - 2
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
typedef int64_t i64; typedef __int128 i128;
static i64 pw(i64 b,i64 e,i64 p){ i64 r=1; b%=p; if(b<0) b+=p; while(e){ if(e&1) r=(i128)r*b%p; b=(i128)b*b%p; e>>=1;} return r; }
static int issq(i64 x,i64 p){ return pw(x,(p-1)/2,p)==1; }
static int is4th(i64 x,i64 p){ return (p%4==1)? pw(x,(p-1)/4,p)==1 : pw(x,(p-1)/2,p)==1; }
static i64 ipow(i64 p,int e){ i64 r=1; while(e--) r*=p; return r; }
// number of d in the Selmer set, A = a or -4a ; odd primes pr[0..n) with exponents ex in A; two = 1 if 2 | A
static int selcount(i64 A,const i64*pr,const int*ex,int n,int two){
  int gens=n+(two?1:0); int cnt=0;
  for(int mask=0; mask<(1<<gens); mask++) for(int sg=0; sg<2; sg++){
    i64 d=sg?-1:1; for(int i=0;i<n;i++) if(mask>>i&1) d*=pr[i]; if(two && (mask>>n&1)) d*=2;
    i64 b=A/d;                      // exact: d | A since d squarefree divisor
    if(d<0 && b<0) continue;        // not soluble over R
    int ok=1;
    for(int i=0;i<n&&ok;i++){ i64 p=pr[i]; int v=ex[i];
      if(!(mask>>i&1)){             // p does not divide d, v_p(b)=v>=1
        if(issq(d,p)) continue;
        if(v==2){ if(!issq(b/(p*p),p)) ok=0; } else ok=0;
      } else {                      // p || d , v_p(b)=v-1
        i64 d1=d/p;
        if(v==1){ if(!issq(b,p)) ok=0; }
        else if(v==2){ i64 b1=b/p; i64 q=(i64)((i128)((-b1%p+p)%p)*pw(d1,p-2,p)%p); if(!is4th(q,p)) ok=0; }
        else { if(!issq(b/(p*p),p)) ok=0; }
      }
    }
    cnt+=ok;
  }
  return cnt;
}
static int ilog2(int c){ int l=0; while((1<<l)<c) l++; if((1<<l)!=c){ fprintf(stderr,"not a group size %d\n",c); exit(1);} return l; }
int main(int argc,char**argv){
  i64 LO=atoll(argv[1]),HI=atoll(argv[2]); int sign=atoi(argv[3]); int thr=atoi(argv[4]);   // a = sign*k, k in [LO,HI]
  int lim=1; while((i64)lim*lim<=HI) lim++;
  char*comp=calloc(lim+1,1); int*P=malloc(sizeof(int)*(lim+1)); int np=0;
  for(int i=2;i<=lim;i++) if(!comp[i]){ P[np++]=i; for(i64 j=(i64)i*i;j<=lim;j+=i) comp[j]=1; }
  i64 hist[32]={0};
  #define SEG 1000000
  i64 nseg=(HI-LO)/SEG+1;
  #pragma omp parallel
  { i64 h[32]={0}; i64*rem=malloc(8*SEG); i64 (*fp)[12]=malloc(sizeof(i64[12])*SEG); int (*fe)[12]=malloc(sizeof(int[12])*SEG); signed char*nf=malloc(SEG);
    #pragma omp for schedule(dynamic,1)
    for(i64 sg=0;sg<nseg;sg++){
      i64 L=LO+sg*SEG,H=L+SEG-1; if(H>HI) H=HI; int len=H-L+1;
      for(int i=0;i<len;i++){rem[i]=L+i;nf[i]=0;}
      for(int j=0;j<np;j++){ i64 p=P[j]; if(p*p>H) break;
        for(i64 m=((L+p-1)/p)*p;m<=H;m+=p){ int i=m-L; if(nf[i]<0) continue; int e=0; while(rem[i]%p==0){rem[i]/=p;e++;}
          if(e>=4){nf[i]=-1;continue;} fp[i][nf[i]]=p; fe[i][nf[i]]=e; nf[i]++; } }
      for(int i=0;i<len;i++){ if(nf[i]<0) continue; i64 k=L+i; if(rem[i]>1){fp[i][nf[i]]=rem[i];fe[i][nf[i]]=1;nf[i]++;}
        i64 pr[16]; int ex[16]; int n=0,e2=0;
        for(int t=0;t<nf[i];t++){ if(fp[i][t]==2) e2=fe[i][t]; else {pr[n]=fp[i][t];ex[n]=fe[i][t];n++;} }
        int ub=(n+(e2?1:0)+1)+(n+2)-2-1; if(ub<thr){ h[0]++; continue; }
        i64 a=sign*k;
        int s1=ilog2(selcount(a,pr,ex,n,e2>0));
        int s2=ilog2(selcount(-4*a,pr,ex,n,1));
        int B=s1+s2-2; if(B<0){fprintf(stderr,"negative bound %lld\n",(long long)a); exit(1);} h[B]++;
        if(B>=thr){
          #pragma omp critical
          printf("%lld %d\n",(long long)a,B); }
      }
    }
    #pragma omp critical
    for(int i=0;i<32;i++) hist[i]+=h[i];
  }
  for(int i=0;i<32;i++) if(hist[i]) fprintf(stderr,"B=%d: %lld\n",i,(long long)hist[i]);
  return 0;
}
