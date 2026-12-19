using System.Runtime.Intrinsics;
using System.Runtime.Intrinsics.X86;
using System.Runtime.InteropServices;
using System;
using System.IO;
using System.Diagnostics;
using System.Numerics;
using System.Runtime.CompilerServices;

// Adapted from ../oeis-round2/RulerParts.cs with a joint Fourier and collision test.
// A399997, inspired by J. Dong's 17-mark endpoint method.
// This implementation uses a rational trigonometric majorant, a surcharge
// on unavailable distances, and an additive lower bound on future repeats.
public class RulerTangent {
    struct Mask {
        public ulong x,y,z;
        public Mask(ulong a,ulong b,ulong c){x=a;y=b;z=c;}
        public int Size => BitOperations.PopCount(x)+BitOperations.PopCount(y)+BitOperations.PopCount(z);
        public int Odd => (this & new Mask(0xaaaaaaaaaaaaaaaa,0xaaaaaaaaaaaaaaaa,0xaaaaaaaaaaaaaaaa)).Size;
        public static Mask operator |(Mask a,Mask b)=>new Mask(a.x|b.x,a.y|b.y,a.z|b.z);
        public static Mask operator &(Mask a,Mask b)=>new Mask(a.x&b.x,a.y&b.y,a.z&b.z);
        public static Mask operator ~(Mask a)=>new Mask(~a.x,~a.y,~a.z);
        public bool Has(int k)=>k<64?((x>>k)&1)!=0:k<128?((y>>k)&1)!=0:((z>>k)&1)!=0;
        public void Set(int k){if(k<64)x|=1UL<<k;else if(k<128)y|=1UL<<k;else z|=1UL<<k;}
        [MethodImpl(MethodImplOptions.AggressiveInlining)]
        public Mask Shift(int n){
            if(n==0)return this;
            if(n<64)return new Mask((x>>n)|(y<<(64-n)),(y>>n)|(z<<(64-n)),z>>n);
            if(n==64)return new Mask(y,z,0);
            if(n<128)return new Mask((y>>n)|(z<<(128-n)),z>>n,0);
            return new Mask(z>>n,0,0);
        }
    }
    const int scale=100000;
    int L,K,N,pairs,budget;
    int[] w,chosen,ratio;
    long[] weight,need;
    // The two signed 32-bit residuals must both be nonnegative.
    // A borrow from the low word is detected by its sign bit.
    const long unitPair=(1L<<32)+1;
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    static bool Solvent(long x)=>((ulong)x&0x8000000080000000UL)==0;
    static long Pack(int x,int y)=>x+((long)y<<32);
    long nodes,limit;
    DateTime end;
    bool abort,found;
    string log;
    long Weight(Mask b){
        long s=0;
        for(ulong v=b.x;v!=0;v&=v-1)s+=weight[BitOperations.TrailingZeroCount(v)];
        for(ulong v=b.y;v!=0;v&=v-1)s+=weight[64+BitOperations.TrailingZeroCount(v)];
        for(ulong v=b.z;v!=0;v&=v-1)s+=weight[128+BitOperations.TrailingZeroCount(v)];
        return s;
    }
    int Unit(int d,int mult=2,int freq=231){
        // P20 is above cos(x) for 0<=x<=246/50 by the alternating series test on the tail.
        BigInteger den=1,u=0,pow=1;
        for(int j=1;j<=10;j++){
            BigInteger f=(mult/2)*50*L;BigInteger factor=f*f*(2*j)*(2*j-1);
            den*=factor;pow*=BigInteger.One*freq*freq*d*d;
            u=u*factor+((j&1)!=0?pow:-pow);
        }
        return (int)(scale*u/den);
    }
    int[] cos,minCos,maxCos;
    static Vector256<byte> broadcast=Vector256.Create(0UL,0x0101010101010101UL,0x0202020202020202UL,0x0303030303030303UL).AsByte();
    static Vector256<byte> bits=Vector256.Create(0x8040201008040201UL).AsByte();
    static Vector256<byte> rev=Vector256.Create(0x08090a0b0c0d0e0fUL,0x0001020304050607UL,0x08090a0b0c0d0e0fUL,0x0001020304050607UL).AsByte();
    static Vector256<byte> emp=Vector256<byte>.Zero,ones=Vector256.Create((byte)1);
    Vector256<byte>[] price=new Vector256<byte>[5],cut=new Vector256<byte>[33];
    // Each centered angle has absolute value <= 231/100.
    // Use a degree-19 partial sum for sin and truncate toward zero.
    int Sine(int pos){
        BigInteger a=231*(2*pos-L),b=100*L,den=b,num=a,pow=a;
        for(int j=1;j<=9;j++){
            BigInteger f=b*b*(2*j)*(2*j+1);
            den*=f;pow*=a*a;num=num*f+((j&1)==0?pow:-pow);
        }
        return (int)(num*scale/den);
    }
    int[] sine;
    const int stride=192,amax=10,bmax=3;
    byte[] tangent=new byte[(amax+1)*(2*bmax+1)*stride];
    void InitTangent(){
        sine=new int[L+1];
        for(int j=0;j<=L;j++)sine[j]=Sine(j);
        for(int a=0;a<=amax;a++)for(int b=-bmax;b<=bmax;b++){
            int start=(a*(2*bmax+1)+bmax+b)*stride;
            for(int j=0;j<=L;j++){
                int p=16*(a*(scale+cos[j])+Math.Abs(b)*scale+b*sine[j]);
                if(p<0)throw new Exception("negative tangent");
                tangent[start+j]=(byte)Math.Min(255,p/scale);
            }
        }
    }
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    static Vector256<byte> TangentPrice(Vector256<byte> v,Vector256<byte> r,Vector256<byte> shift){
        // Saturation in v can only lower the result. Invalid lanes are masked again below.
        var twice=Avx2.Add(r,r);
        return Avx2.AddSaturate(Avx2.SubtractSaturate(v,Avx2.Add(twice,twice)),shift);
    }
    bool Tangent(int t,int n,int allowance,int centre,Span<Vector256<byte>> prices,Span<Vector256<byte>> raw,Span<Vector256<byte>> adjusted,out int ceiling){
        ceiling=255;
        int q=N-n,width=L-2*t+1,count=(width+31)>>5;
        int im=0;
        for(int j=2;j<n;j++)im+=sine[chosen[j]]; // endpoints cancel
        int g=centre+minCos[t*20+q];
        int a=Math.Min(amax,Math.Max(0,(2*g+scale/2)/scale)+(q<=5?2:3));
        int b=Math.Abs(im)<scale/2?0:Math.Sign(im)*(Math.Abs(im)*2>=q*scale?2:1);
        int budget32=32*allowance+4*(a*a+b*b)*scale
            -16*(a*centre+b*im-2*N*(a+Math.Abs(b)));
        // C# integer division rounds up on a negative numerator. This is safe.
        int available=budget32/scale+16*q*(a+Math.Abs(b));
        if(available<0)return false;
        int k=Math.Min(255,available/q+2),h=Math.Min(255,k+8);
        var A=Vector256.Create((byte)k);var B=Vector256.Create((byte)h);
        Vector256<ulong> sa=default,sb=default;
        int start=(a*(2*bmax+1)+bmax+b)*stride+t;
        for(int i=0;i<count;i++){
            var v=TangentPrice(prices[i],raw[i],Vector256.LoadUnsafe(ref tangent[start+32*i]));
            if(i==count-1)v=Avx2.Or(v,cut[width-i*32]);
            adjusted[i]=v;
            sa+=Loss(A,v);sb+=Loss(B,v);
        }
        int b1=available+Total(sa)-k*q,b2=available+Total(sb)-h*q;
        ceiling=Math.Min(255,Math.Min(b1+k,b2+h));
        return (b1|b2)>=0;
    }
    void Init(){
        InitTangent();
        byte[] arr=new byte[160];
        for(int i=1;i<=L;i++)arr[i]=(byte)(4+w[i]*32/scale);
        for(int i=0;i<5;i++)price[i]=Vector256.LoadUnsafe(ref arr[32*i]);
        for(int i=0;i<=32;i++){
            for(int j=0;j<32;j++)arr[j]=(byte)(j>=i?255:0);
            cut[i]=Vector256.LoadUnsafe(ref arr[0]);
        }
    }
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    void Fill(ref byte ptr,int i,uint word){
        var v=Avx2.Shuffle(Vector256.Create(word).AsByte(),broadcast);
        var m=Avx2.And(Avx2.CompareEqual(Avx2.And(v,bits),bits),price[i]);
        m.StoreUnsafe(ref ptr,(nuint)(192+i*32));
        Avx2.Shuffle(Avx2.Permute2x128(m,m,1),rev).StoreUnsafe(ref ptr,(nuint)(161-i*32));
    }
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    static Vector256<ulong> Loss(Vector256<byte> c,Vector256<byte> v){
        return Avx2.SumAbsoluteDifferences(Avx2.SubtractSaturate(c,v),emp).AsUInt64();
    }
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    static int Total(Vector256<ulong> c)=> (int)Vector256.Sum(c);
    // Reverse the first bits in order to reuse the same tail-distance indexing on both sides.
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    static ulong ReverseBits(ulong x){
        x=((x&0x5555555555555555UL)<<1)|((x>>1)&0x5555555555555555UL);
        x=((x&0x3333333333333333UL)<<2)|((x>>2)&0x3333333333333333UL);
        x=((x&0x0f0f0f0f0f0f0f0fUL)<<4)|((x>>4)&0x0f0f0f0f0f0f0f0fUL);
        return System.Buffers.Binary.BinaryPrimitives.ReverseEndianness(x);
    }
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    bool Tail(Mask U,int t,int n,int width,int holes,Mask candidates){
        int p=Math.Min(63,Math.Min(width,t));
        if(holes>=p)return true;
        ulong mask=(1UL<<p)-1;
        ulong missing=(~U.Shift(L-t-p+1).x)&mask;
        if(BitOperations.PopCount(missing)<=holes)return true;
        ulong r=candidates.Shift(width-p).x&mask;
        ulong l=ReverseBits(candidates.x)>>(64-p);
        missing&=~(r|l);
        if(BitOperations.PopCount(missing)<=holes)return true;
        for(int i=2;i<n;i++){
            int j=chosen[i];
            if(j<p)missing&=~(r>>j);
            else if(L-j<p)missing&=~(l>>(L-j));
        }
        return BitOperations.PopCount(missing)<=holes;
    }
    bool Filter(Mask U,int t,int n,int slack,int allowance,int centre,int fullAllowance,int holes){
        int q=N-n,width=L-2*t+1,count=(width+31)>>5;
        Span<byte> bank=stackalloc byte[384];
        ref byte ptr=ref MemoryMarshal.GetReference(bank);
        Fill(ref ptr,0,(uint)U.x);Fill(ref ptr,1,(uint)(U.x>>32));Fill(ref ptr,2,(uint)U.y);Fill(ref ptr,3,(uint)(U.y>>32));Fill(ref ptr,4,(uint)U.z);
        int available=allowance*32/scale+4*slack;
        int k=available/q+2,h=slack/q+1;
        var A=Vector256.Create((byte)Math.Min(255,k));
        var B=Vector256.Create((byte)Math.Min(255,k+8));
        var C=Vector256.Create((byte)h);
        var D=Vector256.Create((byte)(h+1));
        Vector256<ulong> sa=default,sb=default,sc=default,sd=default;
        Span<Vector256<byte>> prices=stackalloc Vector256<byte>[5],raw=stackalloc Vector256<byte>[5];
        for(int i=0;i<count;i++){
            int start=192+t+i*32;
            var v=emp;var r=emp;
            for(int a=0;a<n;a++){
                var x=Vector256.LoadUnsafe(ref ptr,(nuint)(start-chosen[a]));
                v=Avx2.AddSaturate(v,x);
                r=Avx2.Add(r,Avx2.Min(ones,x));
            }
            if(i==count-1){
                var mask=cut[width-i*32];
                v=Avx2.Or(v,mask);r=Avx2.Or(r,mask);
            }
            sa+=Loss(A,v);sb+=Loss(B,v);sc+=Loss(C,r);sd+=Loss(D,r);
            prices[i]=v;raw[i]=r;
        }
        int a1=Math.Min(255,k),a2=Math.Min(255,k+8);
        int b1=available+Total(sa)-a1*q,b2=available+Total(sb)-a2*q;
        int b3=slack+Total(sc)-h*q,b4=slack+Total(sd)-(h+1)*q;
        if((b1|b2|b3|b4)<0)return false;
        Span<Vector256<byte>> adjusted=stackalloc Vector256<byte>[5];
        if(!Tangent(t,n,fullAllowance,centre,prices,raw,adjusted,out int ceiling))return false;
        var E=Vector256.Create((byte)ceiling);
        int cap=Math.Min(available,Math.Min(b1+a1,b2+a2)),rmax=Math.Min(slack,Math.Min(b3+h,b4+h+1));
        A=Vector256.Create((byte)Math.Min(255,cap));C=Vector256.Create((byte)rmax);
        int total=0;
        Span<uint> gs=stackalloc uint[6];gs.Clear();
        for(int i=0;i<count;i++){
            var c=Avx2.Or(Avx2.SubtractSaturate(prices[i],A),Avx2.SubtractSaturate(raw[i],C));
            c=Avx2.Or(c,Avx2.SubtractSaturate(adjusted[i],E));
            uint good=(uint)Avx2.MoveMask(Avx2.CompareEqual(c,emp));
            total+=BitOperations.PopCount(good);
            gs[i]=good;
        }
        if(total<q)return false;
        Mask candidates=new Mask(gs[0]|((ulong)gs[1]<<32),gs[2]|((ulong)gs[3]<<32),gs[4]);
        return Tail(U,t,n,width,holes,candidates);
    }
    Mask valid;
    void Log(string s){
        File.AppendAllText(log,DateTime.UtcNow.ToString("O")+" N="+N+" K="+K+" L="+L+" part="+part+" nodes="+nodes+" "+s+Environment.NewLine);
    }
    int part=-1;
    public static string Piece(int p,string deadline,string file){
        if(p<0||p>=16)throw new ArgumentException();
        return new RulerTangent{part=p}.Run(18,134,153,2000000000000,deadline,file);
    }
    void Visit(int t,int n,int h,int oddGone,int ev,int slack,long money,Mask left,Mask right,Mask U,bool sym,int centre){
        if(t==3&&part>=0){
            int p=(left.Has(L-1)?8:0)+(right.Has(L-1)?4:0)+(left.Has(L-2)?2:0)+(right.Has(L-2)?1:0);
            if(p!=part)return;
        }
        ++nodes;
        if((nodes&262143)==0){
            if(DateTime.UtcNow>=end||nodes>=limit||File.Exists("parts.stop")||File.Exists("STOP")){abort=true;return;}
            if((nodes&268435455)==0)Log("progress");
        }
        if(n==N){
            if(U.Size>=K){found=true;Log("WITNESS "+String.Join(",",chosen));}
            return;
        }
        int d=L-t,q=N-n;
        if(d-t+1<q)return;
        long extra=money-need[d*32+h];
        if(!Solvent(extra))return;
        // |sum exp(i theta)| >= |sum cos(theta)| in centered coordinates.
        int gap=Math.Max(0,Math.Max(centre+minCos[t*20+q]-2*N,-centre-maxCos[q]-2*N));
        int leftOver=(int)extra-(int)((long)gap*gap/(2*scale));
        if(leftOver<0)return;
        if((t&3)==0 && n>=7){
            int excess=budget-slack,oddRep=ev*(n-ev)-U.Odd;
            int lo=K-(L/2-(L-K-h-oddGone))+oddRep;
            int hi=(L+1)/2-oddGone+budget-(excess-oddRep);
            bool ok=false;
            for(int e=ev;e<=ev+q;e++)if(e*(N-e)>=lo&&e*(N-e)<=hi){ok=true;break;}
            if(!ok)return;
            if(q>1&&n>=8){
                // Bound the first-angle cost of future repeats using the second budget too.
                leftOver=Math.Min(leftOver,(int)(((extra>>32)*ratio[d])>>8));
                if((slack<=9||leftOver<5*scale)&&!Filter(U,t,n,slack,leftOver,centre,(int)extra,h))return;
            }
        }
        if(q==1){
            for(int p=t;p<=d;p++){
                var X=U|left.Shift(L-p)|right.Shift(p);
                if(X.Size>=K){chosen[n]=p;found=true;Log("WITNESS "+String.Join(",",chosen));return;}
            }
            return;
        }
        int hd=U.Has(d)?0:1;
        long afterSkip=money-hd*(2*scale*unitPair-weight[d]);
        if(h>=hd&&Solvent(afterSkip)){
            Visit(t+1,n,h-hd,oddGone+hd*(d&1),ev,slack,afterSkip,left,right,U,sym,centre);
            if(abort||found)return;
        }
        var a=left.Shift(t);var b=right.Shift(d);
        Mask R=U|a|b;
        int loss=n+U.Size-R.Size;
        if(loss<=slack){
            long cash=money-Weight(a&U)-Weight(b&(U|a));
            if(Solvent(cash)){
                var r=right;r.Set(d);chosen[n]=d;
                Visit(t+1,n+1,h,oddGone,ev+1-(d&1),slack-loss,cash,left,r,R,false,centre+cos[t]);
                if(abort||found)return;
                if(t<d){
                    var f=left.Shift(d);var g=r.Shift(t);
                    var V=R|f|g;int cost=2*n+1+U.Size-V.Size;
                    if(cost<=slack){
                        long rest=cash-Weight(f&R)-Weight(g&(R|f));
                        if(Solvent(rest)){
                            var l=left;l.Set(d);chosen[n+1]=t;
                            Visit(t+1,n+2,h,oddGone,ev+2-(d&1)-(t&1),slack-cost,rest,l,r,V,sym,centre+2*cos[t]);
                            if(abort||found)return;
                        }
                    }
                }
            }
        }
        if(!sym&&t<d){
            a=left.Shift(d);b=right.Shift(t);
            var V=U|a|b;loss=n+U.Size-V.Size;
            if(loss<=slack){
                long cash=money-Weight(a&U)-Weight(b&(U|a));
                if(Solvent(cash)){
                    var l=left;l.Set(d);chosen[n]=t;
                    Visit(t+1,n+1,h,oddGone,ev+1-(t&1),slack-loss,cash,l,right,V,false,centre+cos[t]);
                }
            }
        }
    }
    public static string Search(int marks,int target,int span,long nodeLimit,string deadline,string file){
        var s=new RulerTangent();
        return s.Run(marks,target,span,nodeLimit,deadline,file);
    }
    string Run(int marks,int target,int span,long nodeLimit,string deadline,string file){
        if(!Avx2.IsSupported)throw new NotSupportedException();
        N=marks;L=span;K=target;log=file;pairs=N*(N-1)/2;budget=pairs-K;
        if(L<K||L>153||N>18||N<3||K<1||L-K>=32)throw new ArgumentException();
        end=DateTimeOffset.Parse(deadline).UtcDateTime;limit=nodeLimit;
        chosen=new int[N];chosen[0]=0;chosen[1]=L;
        w=new int[L+1];weight=new long[L+1];ratio=new int[L+1];need=new long[(L+1)*32];
        long money=unitPair*(N*N*scale/2+2*scale*(L-K));
        for(int i=1;i<=L;i++){
            int y=Unit(i,2,246);
            w[i]=Unit(i);weight[i]=Pack(w[i],y);money-=weight[i];valid.Set(i);
            if(w[i]<0||w[i]>2*scale||y<=0||y>2*scale)throw new Exception("weight");
            ratio[i]=Math.Max(ratio[i-1],(256*w[i]+y-1)/y);
            for(int j=1;j<=L-K;j++){
                long skip=j>=i?100000000*unitPair:need[(i-1)*32+j];
                long take=need[(i-1)*32+j-1]+2*scale*unitPair-weight[i];
                need[i*32+j]=j>i?100000000*unitPair:Pack(Math.Min((int)skip,(int)take),Math.Min((int)(skip>>32),(int)(take>>32)));
            }
        }
        cos=new int[L+1];minCos=new int[20*(L+1)];maxCos=new int[20];
        for(int i=0;i<=L;i++)cos[i]=scale-Unit(Math.Abs(L-2*i),4);
        for(int i=1;i<=N;i++)maxCos[i]=maxCos[i-1]+cos[L/2+((i%2==0?1:-1)*(i/2))];
        for(int i=0;i<=L/2;i++)for(int j=1;j<=N&&j<=L-2*i+1;j++)
            minCos[i*20+j]=minCos[i*20+j-1]+cos[i+(j-1)/2];
        Init();var init=new Mask();init.Set(L);
        Log("start");if(Solvent(money))Visit(1,2,L-K,0,2-(L&1),budget,money,init,init,init,true,2*cos[0]);
        string result=found?"FOUND":abort?"INCOMPLETE":"EXCLUDED";
        Log(result);return result;
    }
}
