// Segmented verification of A286885 for N = 6n+1 in [Lo, Hi).
// For each window of N values, build bitmap of m == 1 (mod 6) represented by x^2+3y^2
// on [winlo - 54*ZMAX^2, winhi), then search z.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#define ZMAX 200ULL
static uint64_t isqrt64(uint64_t n){ uint64_t r=(uint64_t)sqrtl((long double)n); while(r*r>n) r--; while((r+1)*(r+1)<=n) r++; return r; }
int main(int argc,char**argv){
  uint64_t Lo=strtoull(argv[1],0,10), Hi=strtoull(argv[2],0,10);
  uint64_t W = 6000000000ULL;                        // N-window width
  uint64_t pad = 54ULL*ZMAX*ZMAX;
  uint64_t fails=0, maxz=0, worst=0, checked=0;
  for(uint64_t a=Lo; a<Hi; a+=W){
    uint64_t b = a+W<Hi? a+W: Hi;
    uint64_t mlo = a>pad? a-pad: 1, mhi=b;          // m in [mlo, mhi)
    uint64_t ilo=(mlo+4)/6, ihi=(mhi+4)/6;           // indices i with m=6i+1 in range
    uint64_t n=ihi-ilo+1, words=(n+63)/64;
    uint64_t *S=calloc(words,8); if(!S){fprintf(stderr,"alloc\n");return 1;}
    for(uint64_t y=0; 3*y*y<mhi; y++){
      uint64_t t=3*y*y;
      uint64_t xlo = mlo>t? isqrt64(mlo-t-1)+1 : 0;  // x^2 >= mlo-t
      if(mlo<=t) xlo=0;
      if(((xlo+y)&1)==0) xlo++;                      // x+y odd
      for(uint64_t x=xlo; t+x*x<mhi; x+=2){
        if(x%3==0) continue;
        uint64_t m=t+x*x; if(m<mlo) continue;
        uint64_t i=(m-1)/6 - ilo;
        S[i>>6]|=1ULL<<(i&63);
      }
    }
    uint64_t N0 = a + ((1 + 6 - a%6)%6);
    for(uint64_t N=N0; N<b; N+=6){
      checked++;
      uint64_t z=0, ok=0;
      for(; z<=ZMAX; z++){
        uint64_t s=54*z*z; if(s>=N) break;
        uint64_t m=N-s; if(m<mlo) break;
        uint64_t i=(m-1)/6-ilo;
        if((S[i>>6]>>(i&63))&1){ok=1;break;}
      }
      if(!ok){fails++; if(fails<20) printf("FAIL-or-needs-larger-z N=%llu\n",(unsigned long long)N);}
      else if(z>maxz){maxz=z;worst=N;}
    }
    free(S);
    fprintf(stderr,"window done up to %llu  maxz=%llu\n",(unsigned long long)b,(unsigned long long)maxz);
  }
  printf("[%llu,%llu) checked=%llu fails=%llu maxz=%llu at N=%llu\n",(unsigned long long)Lo,(unsigned long long)Hi,
    (unsigned long long)checked,(unsigned long long)fails,(unsigned long long)maxz,(unsigned long long)worst);
  return 0;
}
