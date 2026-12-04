// D(m) = dim_F3 lambda-Selmer of x^3+y^3=m over Q(omega); rank <= D-1.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
#include "tables.h"
typedef int64_t i64;

static i64 pw(i64 b,i64 e,i64 p){i64 r=1;b%=p;if(b<0)b+=p;while(e){if(e&1)r=(__int128)r*b%p;b=(__int128)b*b%p;e>>=1;}return r;}
typedef __int128 i128;
static i128 Nrm(i64 x,i64 y){return (i128)x*x-(i128)x*y+(i128)y*y;}
static void splitp(i64 p,i64*A,i64*B,i64*R){
  i64 g=2; while(pw(g,(p-1)/3,p)==1) g++;
  i64 r=pw(g,(p-1)/3,p);
  i64 ux=p,uy=0,vx=(p-r)%p,vy=1;
  for(;;){
    if(Nrm(ux,uy)<Nrm(vx,vy)){i64 t=ux;ux=vx;vx=t;t=uy;uy=vy;vy=t;}
    __int128 num=(__int128)2*ux*vx-(__int128)ux*vy-(__int128)uy*vx+(__int128)2*uy*vy, den=2*(__int128)Nrm(vx,vy);
    __int128 t=(2*num+den), d2=2*den; __int128 q=t/d2; if(t%d2<0) q--;
    i64 nx=ux-(i64)q*vx, ny=uy-(i64)q*vy;
    if(Nrm(nx,ny)>=Nrm(ux,uy)) break;
    ux=nx;uy=ny;
  }
  i64 a,b; if(Nrm(vx,vy)==p){a=vx;b=vy;} else {a=ux;b=uy;}
  if(Nrm(a,b)!=(i128)p){fprintf(stderr,"split fail %lld\n",(long long)p);exit(1);}
  *A=a;*B=b; i64 bi=pw(((b%p)+p)%p,p-2,p); *R=(i64)((__int128)((-a%p+p)%p)*bi%p);
}
typedef struct {int kind; i64 p; i64 a,b; i64 r; int e;} KP; // kind 0 split,1 inert
static int chi(const KP*P,i64 x,i64 y){
  i64 p=P->p;
  if(P->kind==0){
    i64 v=(i64)(((i128)((x%p+p)%p) + (i128)((y%p+p)%p)*P->r)%p);
    i64 t=pw(v,(p-1)/3,p);
    if(t==1) return 0; if(t==P->r) return 1; return 2;
  } else {
    i64 q=p; i64 rx=1,ry=0,ax=(x%q+q)%q,ay=(y%q+q)%q; unsigned __int128 n=((unsigned __int128)q*q-1)/3;
    while(n){
      if(n&1){i64 tx=(i64)((((i128)rx*ax-(i128)ry*ay)%q+q)%q), ty=(i64)((((i128)rx*ay+(i128)ry*ax-(i128)ry*ay)%q+q)%q); rx=tx;ry=ty;}
      i64 tx=(i64)((((i128)ax*ax-(i128)ay*ay)%q+q)%q), ty=(i64)((((i128)2*ax*ay-(i128)ay*ay)%q+q)%q); ax=tx;ay=ty; n>>=1;
    }
    if(rx==1&&ry==0) return 0; if(rx==0&&ry==1) return 1; return 2;
  }
}
static void lamcls(i64 x,i64 y,int*c){ // unit at lambda
  int xi=((x%9)+9)%9, yi=((y%9)+9)%9; const signed char*d=DLOG[xi*9+yi];
  c[0]=0;c[1]=d[0];c[2]=d[1];c[3]=d[2];
}
static int rank3(int M[][28],int nr,int nc){
  int rk=0;
  for(int c=0;c<nc&&rk<nr;c++){
    int piv=-1; for(int i=rk;i<nr;i++) if(M[i][c]%3){piv=i;break;}
    if(piv<0) continue;
    if(piv!=rk){int t[28];memcpy(t,M[rk],sizeof t);memcpy(M[rk],M[piv],sizeof t);memcpy(M[piv],t,sizeof t);}
    int inv=(M[rk][c]%3==1)?1:2; for(int k=0;k<nc;k++) M[rk][k]=M[rk][k]*inv%3;
    for(int i=0;i<nr;i++) if(i!=rk&&M[i][c]%3){int f=M[i][c]; for(int k=0;k<nc;k++) M[i][k]=((M[i][k]-f*M[rk][k])%3+3)%3;}
    rk++;
  }
  return rk;
}
static int seldim_f(i64 m,const i64*fp,const int*fe,int nf){
  KP P[28]; int n=0; int mc[4]={0,0,0,0};
  for(int t=0;t<nf;t++){
    i64 p=fp[t]; int e=fe[t];
    if(p==3){ for(int k=0;k<4;k++) mc[k]=(mc[k]+e*C3[k])%3; continue;}
    if(p%3==1){
      i64 a,b,r; splitp(p,&a,&b,&r);
      P[n]=(KP){0,p,a,b,r,e}; n++;
      P[n]=(KP){0,p,a-b,-b,(i64)((__int128)r*r%p),e}; n++;
    } else { P[n]=(KP){1,p,p,0,0,e}; n++; }
  }
  int nc=n+2; int M[28][28]; int cl[28][4];
  if(nc>26){fprintf(stderr,"too many primes %lld\n",(long long)m);exit(1);}
  for(int k=0;k<4;k++){cl[0][k]=CW[k];cl[1][k]=CL[k];}
  for(int j=0;j<n;j++){ lamcls(P[j].a,P[j].b,cl[j+2]); for(int k=0;k<4;k++) mc[k]=(mc[k]+P[j].e*cl[j+2][k])%3; }
  for(int i=0;i<n;i++){
    M[i][0]=chi(&P[i],0,1); M[i][1]=chi(&P[i],1,-1);
    for(int j=0;j<n;j++){
      if(j!=i){ M[i][j+2]=chi(&P[i],P[j].a,P[j].b); }
      else {
        int mu=0;
        if(P[i].kind==0){
          i64 pe=P[i].e==1?P[i].p:P[i].p*P[i].p; /* p^2 | m <= 1.7e12 so no overflow */
          int jb=(i>0&&P[i-1].p==P[i].p)?i-1:i+1;
          mu=(chi(&P[i],m/pe,0)+P[i].e*chi(&P[i],P[jb].a,P[jb].b))%3;
        }
        int einv=P[i].e==1?1:2; M[i][j+2]=((-einv*mu)%3+3)%3;
      }
    }
  }
  int idx=((mc[0]*3+mc[1])*3+mc[2])*3+mc[3];
  if(FUN[idx][0][0]==9){fprintf(stderr,"bad class m=%lld\n",(long long)m);exit(1);}
  for(int f=0;f<2;f++) for(int j=0;j<nc;j++){int s=0;for(int k=0;k<4;k++) s+=FUN[idx][f][k]*cl[j][k]; M[n+f][j]=s%3;}
  return nc-rank3(M,n+2,nc);
}
#define SEG 1000000
int main(int argc,char**argv){
  i64 LO=atoll(argv[1]),HI=atoll(argv[2]); int thr=atoi(argv[3]);
  int lim=1; while((i64)lim*lim<=HI) lim++;
  char*comp=calloc(lim+1,1); int*pr=malloc(sizeof(int)*(lim+1)); int np=0;
  for(int i=2;i<=lim;i++){ if(!comp[i]){pr[np++]=i; for(i64 j=(i64)i*i;j<=lim;j+=i) comp[j]=1;} }
  i64 hist[24]={0}; i64 nseg=(HI-LO)/SEG+1;
  #pragma omp parallel
  { i64 h[24]={0}; i64*rem=malloc(sizeof(i64)*SEG); 
    // per-number factor lists: up to 12 prime factors
    i64 (*fp)[12]=malloc(sizeof(i64[12])*SEG); int (*fe)[12]=malloc(sizeof(int[12])*SEG); signed char*nf=malloc(SEG);
    #pragma omp for schedule(dynamic,1)
    for(i64 sgi=0;sgi<nseg;sgi++){
      i64 L=LO+sgi*SEG, H=L+SEG-1; if(H>HI) H=HI; int len=H-L+1;
      for(int i=0;i<len;i++){rem[i]=L+i;nf[i]=0;}
      for(int k=0;k<np;k++){ i64 p=pr[k]; if(p*p>H) break;
        for(i64 j=((L+p-1)/p)*p;j<=H;j+=p){ int i=j-L; if(nf[i]<0) continue; int e=0; while(rem[i]%p==0){rem[i]/=p;e++;}
          if(e>=3){nf[i]=-1;continue;} fp[i][nf[i]]=p; fe[i][nf[i]]=e; nf[i]++; } }
      for(int i=0;i<len;i++){ if(nf[i]<0) continue; if(rem[i]>1){fp[i][nf[i]]=rem[i];fe[i][nf[i]]=1;nf[i]++;}
        // cheap prefilter: D <= (#K-primes+2) - ... need D>=thr; D <= n+2 - rank, rank>=? skip only if n+2<thr
        int n=0; for(int t=0;t<nf[i];t++){ if(fp[i][t]==3) continue; n+=(fp[i][t]%3==1)?2:1; }
        if(n+2<thr){ h[0]++; continue; }
        int d=seldim_f(L+i,fp[i],fe[i],nf[i]); h[d]++;
        if(d>=thr){
          #pragma omp critical
          { printf("%lld %d\n",(long long)(L+i),d); fflush(stdout);} } }
      if(sgi%50==0){
        #pragma omp critical
        { fprintf(stderr,"seg %lld/%lld\n",(long long)sgi,(long long)nseg); } }
    }
    #pragma omp critical
    for(int k=0;k<24;k++) hist[k]+=h[k];
  }
  for(int k=0;k<24;k++) if(hist[k]) fprintf(stderr,"D=%d: %lld\n",k,(long long)hist[k]);
  return 0;
}
