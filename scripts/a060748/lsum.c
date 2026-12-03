// Rigorous-style evaluation of  h*R = sum_{n>=1} a_n g(2 pi n/sqrt|d|),  g(x)=exp(-x)/x+E1(x),
// for the pure cubic field L=Q(cbrt(c0)), zeta_L(s)=zeta(s)*sum a_n n^-s.   Truncated at n<=M, tail bound printed.
// usage: lsum c0 three_partial(0/1) absdisc xM  ramprime1 ramprime2 ...
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
typedef uint64_t u64; typedef uint32_t u32;
static double E1(double x){
  if(x<=2.0){ double s=-0.57721566490153286061-log(x), t=1; for(int k=1;k<60;k++){ t*=-x/k; s-=t/k; if(fabs(t)<1e-18*fabs(s)) break;} return s; }
  // continued fraction (modified Lentz)
  double b=x+1,c=1e300,d=1/b,h=d;
  for(int i=1;i<200;i++){ double an=-(double)i*i; b+=2; d=1/(an*d+b); c=b+an/c; double del=c*d; h*=del; if(fabs(del-1)<1e-16) break; }
  return h*exp(-x);
}
static double gdir(double x){ return exp(-x)/x+E1(x); }
static double gprime(double x){ return -exp(-x)*(1/(x*x)+2/x); }
#define TH (1.0/2048)
static double *GT,*GP; static double XLO=0.02;
static inline double geval(double x){
  if(x<XLO) return gdir(x);
  double u=x/TH; long k=(long)u; double t=u-k;
  double y0=GT[k],y1=GT[k+1],m0=GP[k]*TH,m1=GP[k+1]*TH;
  double t2=t*t,t3=t2*t;
  return (2*t3-3*t2+1)*y0+(t3-2*t2+t)*m0+(-2*t3+3*t2)*y1+(t3-t2)*m1;
}
static inline u32 pw(u64 b,u32 e,u32 p){u64 r=1;b%=p;while(e){if(e&1)r=r*b%p;b=b*b%p;e>>=1;}return (u32)r;}
// Montgomery arithmetic for odd q < 2^32:  cubic residue test  c^((q-1)/3) == 1 (mod q)
static inline u32 mred(u64 t,u32 q,u32 qi){ u32 m=(u32)t*qi; u64 mq=(u64)m*q; u32 hi_t=(u32)(t>>32), hi_m=(u32)(mq>>32); return hi_t>=hi_m? hi_t-hi_m : hi_t-hi_m+q; }
static inline int iscube(u64 c0,u32 q){
  u32 qi=q; for(int i=0;i<5;i++) qi*=2-q*qi;          // q*qi == 1 mod 2^32
  u32 r2=(u32)((((u64)1<<32)%q)*(((u64)1<<32)%q)%q);   // R^2 mod q
  u32 one=(u32)(((u64)1<<32)%q);
  u32 b=mred((u64)(u32)(c0%q)*r2,q,qi), r=one; u32 e=(q-1)/3;
  while(e){ if(e&1) r=mred((u64)r*b,q,qi); b=mred((u64)b*b,q,qi); e>>=1; }
  return r==one;
}
#define SEG (1<<20)
int main(int argc,char**argv){
  u64 c0=strtoull(argv[1],0,10); int three_partial=atoi(argv[2]); double D=strtod(argv[3],0); double xM=atof(argv[4]);
  int nram=argc-5; u64 ram[64]; for(int i=0;i<nram;i++) ram[i]=strtoull(argv[5+i],0,10);
  double alpha=2*M_PI/sqrt(D); u64 M=(u64)(xM/alpha)+1;
  if(M>40000000000ULL){fprintf(stderr,"M too large\n");return 1;}
  long nt=(long)((xM+2)/TH)+4; GT=malloc(sizeof(double)*nt); GP=malloc(sizeof(double)*nt);
  for(long k=1;k<nt;k++){ GT[k]=gdir(k*TH); GP[k]=gprime(k*TH);} GT[0]=GP[0]=0;
  u32 lim=(u32)sqrt((double)M)+2; char*comp=calloc(lim+1,1); u32*pr=malloc(4*(lim+1)); signed char*ty=malloc(lim+1); int np=0;
  for(u32 i=2;i<=lim;i++){ if(!comp[i]){ pr[np]=i;
      int t; int isram=0; for(int k=0;k<nram;k++) if(ram[k]==i) isram=1;
      if(i==3) t= three_partial?4:0; else if(isram) t=0; else if(i%3==2) t=1; else t=(pw(c0%i,(i-1)/3,i)==1)?2:3;
      ty[np]=t; np++; for(u64 j=(u64)i*i;j<=lim;j+=i) comp[j]=1; } }
  u64 nseg=M/SEG+1; double total=0; double abssum=0;
  #pragma omp parallel reduction(+:total,abssum)
  { int *a=malloc(sizeof(int)*SEG); u64*rem=malloc(8*SEG);
    #pragma omp for schedule(dynamic,4)
    for(u64 s=0;s<nseg;s++){
      u64 L=s*SEG; u64 H=L+SEG-1; if(H>M) H=M; if(L==0) L=1; if(L>H) continue; u32 len=H-L+1;
      for(u32 i=0;i<len;i++){a[i]=1;rem[i]=(L+i);}
      for(int k=0;k<np;k++){ u32 p=pr[k]; if((u64)p*p>H) break; int t=ty[k];
        for(u64 j=((L+p-1)/p)*p;j<=H;j+=p){ u32 i=j-L; if(!a[i]) continue;
          if(t==0){a[i]=0;continue;}
          u64 r=rem[i]; int e=0; do{ r/=p; e++; }while(r%p==0); rem[i]=r;
          if(t==1){ if(e&1) a[i]=0; }
          else if(t==2) a[i]*=(e+1);
          else if(t==3){ int m3=e%3; if(m3==1) a[i]=-a[i]; else if(m3==2) a[i]=0; }
        } }
      double loc=0,la=0;
      for(u32 i=0;i<len;i++){ if(!a[i]) continue; u64 q=rem[i]; int v=a[i];
        if(q>1){ // q prime > sqrt(H)
          int isram=0; for(int k=0;k<nram;k++) if(ram[k]==q) isram=1;
          if(q==3){ if(!three_partial) continue; }
          else if(isram) continue;
          else if(q%3==2) continue;
          else { int cb; if(q<4294967296ULL) cb=iscube(c0,(u32)q); else { unsigned __int128 rr=1,bb=c0%q; u64 ee=(q-1)/3; while(ee){ if(ee&1) rr=rr*bb%q; bb=bb*bb%q; ee>>=1;} cb=(rr==1);} if(cb) v*=2; else v=-v; } }
        double x=alpha*(double)(L+i); double g=geval(x); loc+=v*g; la+=abs(v)*g; }
      total+=loc; abssum+=la;
    }
  }
  double lm=log((double)M); double x=alpha*M;
  double tail=(2/alpha)*exp(-x)*((lm+1)+(lm+2)/x);
  printf("M %llu S %.10g abs %.6g tail %.6g\n",(unsigned long long)M,total,abssum,tail);
  return 0;
}
