using System.Runtime.Intrinsics;
using System.Runtime.Intrinsics.X86;
using System;
using System.IO;
using System.Numerics;
using System.Runtime.CompilerServices;

// Round 5, based on ../oeis-round4/17-Ruler.cs and earlier work.
// A399997, inspired by J. Dong's 17-mark endpoint method.
// This implementation uses a rational trigonometric majorant, a surcharge
// on unavailable distances, and an additive lower bound on future repeats.
public class RulerFocus {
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
    int[] w,chosen;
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
    [MethodImpl(MethodImplOptions.AggressiveOptimization)]
    long Weight(Mask b){
        long s=0;
        for(ulong v=b.x;v!=0;v&=v-1)s+=weight[BitOperations.TrailingZeroCount(v)];
        for(ulong v=b.y;v!=0;v&=v-1)s+=weight[64+BitOperations.TrailingZeroCount(v)];
        for(ulong v=b.z;v!=0;v&=v-1)s+=weight[128+BitOperations.TrailingZeroCount(v)];
        return s;
    }
    int Unit(int d,int mult=2,int freq=0){if(freq==0)freq=firstFreq;
        // P20 is above cos(x) for 0<=x<=freq2/50 by the alternating series test on the tail.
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
    static Vector256<byte> emp=Vector256<byte>.Zero;
    Vector256<byte>[] price=new Vector256<byte>[5],cut=new Vector256<byte>[33];
    // Each centered angle has absolute value <= 252/100.
    // Use a degree-19 partial sum for sin and truncate toward zero.
    int Sine(int pos,int freq=0){if(freq==0)freq=firstFreq;
        BigInteger a=freq*(2*pos-L),b=100*L,den=b,num=a,pow=a;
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
    void Init(){
        InitTangent();
        byte[] arr=new byte[160];
        for(int i=1;i<=L;i++)arr[i]=(byte)(Bonus+w[i]*32/scale);
        for(int i=0;i<5;i++)price[i]=Vector256.LoadUnsafe(ref arr[32*i]);
        for(int i=0;i<=32;i++){
            for(int j=0;j<32;j++)arr[j]=(byte)(j>=i?255:0);
            cut[i]=Vector256.LoadUnsafe(ref arr[0]);
        }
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
    void Log(string s){
        File.AppendAllText(log,DateTime.UtcNow.ToString("O")+" N="+N+" K="+K+" L="+L+" part="+part+"/"+parts+" nodes="+nodes+" "+s+Environment.NewLine);
    }
    struct Pair{
        public ulong x,y;
        public Pair(ulong low,ulong high){x=low;y=high;}
        public static Pair operator |(Pair a,Pair b)=>new Pair(a.x|b.x,a.y|b.y);
        public static Pair operator &(Pair a,Pair b)=>new Pair(a.x&b.x,a.y&b.y);
        public bool Has(int j)=>(((j<64?x:y)>>j)&1)!=0;
        public void Set(int j){if(j<64)x|=1UL<<j;else y|=1UL<<j;}
        public ulong Window(int j)=>j==64?x:j<128?(x>>j)|(y<<(128-j)):y>>j;
    }
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    Pair Single(Pair U,int t,int n,int width,int holes,Pair all,Pair cheap,Pair left,Pair right){
        int p=Math.Min(width,Math.Min(63,t));
        if(holes>=p)return all;
        ulong mask=(1UL<<p)-1;
        ulong r=Extract(cheap,width-p)&mask;
        ulong l=ReverseBits(cheap.x)>>(64-p);
        ulong missing=~(Extract(U,L-t-p+1)|r|l)&mask;
        if(BitOperations.PopCount(missing)<=holes)return all;
        ulong supL=right.Window(L-p+1)&mask;
        ulong supR=left.Window(L-p+1)&mask;
        for(ulong bits=supR&~(1UL<<(p-1));bits!=0;bits&=bits-1)
            missing&=~(r>>(p-1-BitOperations.TrailingZeroCount(bits)));
        for(ulong bits=supL&~(1UL<<(p-1));bits!=0;bits&=bits-1)
            missing&=~(l>>(p-1-BitOperations.TrailingZeroCount(bits)));
        int req=BitOperations.PopCount(missing)-holes;
        if(req<=0)return all;
        if(Count(cheap)<N-n-1)return default;
        if(req>n)return default;
        if(width<=64){
            ulong valid=0;
            ulong y=all.x&~cheap.x&(ulong.MaxValue>>(64-width));
            for(;y!=0;y&=y-1){
                int z=BitOperations.TrailingZeroCount(y);
                ulong hit=(supL>>z)|(supR>>(width-1-z));
                if(BitOperations.PopCount(missing&~hit)<=holes)valid|=1UL<<z;
            }
            return valid==0?default:new Pair(cheap.x|valid,0);
        }
        Pair valid2=default;
        int c=width-64;
        ulong lo=(1UL<<c)-1;
        for(ulong y=all.x&~cheap.x;y!=0;y&=y-1){
            int z=BitOperations.TrailingZeroCount(y);
            ulong hit=(supL>>z)|(z<c?0:supR>>(width-1-z));
            if(BitOperations.PopCount(missing&~hit)<=holes)valid2.x|=1UL<<z;
        }
        for(ulong y=all.y&~cheap.y&lo;y!=0;y&=y-1){
            int z=BitOperations.TrailingZeroCount(y);
            ulong hit=supR>>(c-1-z);
            if(BitOperations.PopCount(missing&~hit)<=holes)valid2.y|=1UL<<z;
        }
        if((valid2.x|valid2.y)==0)return default;
        return cheap|valid2;
    }
    byte[] storage=new byte[384];
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    static ulong Good(Vector256<byte> a,Vector256<byte> b,Vector256<byte> ceil){
        uint l=(uint)Avx2.MoveMask(Avx2.CompareEqual(Avx2.SubtractSaturate(a,ceil),emp));
        uint r=(uint)Avx2.MoveMask(Avx2.CompareEqual(Avx2.SubtractSaturate(b,ceil),emp));
        return l|((ulong)r<<32);
    }
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    static Vector256<byte> Map(Vector256<byte> v,ref byte middle,ref byte tangent,int offset){
        var m=Vector256.LoadUnsafe(ref middle,(nuint)offset);
        return Avx2.AddSaturate(Avx2.Max(v,m),Vector256.LoadUnsafe(ref tangent,(nuint)offset));
    }
    // A maximal disjoint family leaves every other selected column sharing a distance with it.
    // Charge one shared distance per remaining column. See 01-Ruler.md for the weighted packing bound.
    ulong[] mask=new ulong[128];
    int[] labels=new int[24],best=new int[25],benefit=new int[24];
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    static int Conflict(Vector256<ulong> x,ref ulong start,nuint j){
        var m=Vector256.LoadUnsafe(ref start,j);
        return Avx.MoveMask(Avx2.CompareEqual(Avx2.And(m,x),Vector256<ulong>.Zero).AsDouble());
    }
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    // Search cliques in the graph of pairwise disjoint distance sets. Earlier prefix optima bound each tail.
    int PackBest(int allowed,int value,int bestFound){
        int answer=Math.Max(value,bestFound);
        while(allowed!=0){
            int j=BitOperations.Log2((uint)allowed);
            if(value+best[j+1]<=answer)break;
            int add=value+benefit[j];
            int rest=allowed&labels[j];
            int br=32-BitOperations.LeadingZeroCount((uint)rest);
            if(add+best[br]>answer)answer=rest==0?add:PackBest(rest,add,answer);
            allowed^=1<<j;
        }
        return answer;
    }
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    int CanPack(ulong hit,int m){
        var H=Vector256.Create(hit);
        int clash=Conflict(H,ref mask[0],0)|Conflict(H,ref mask[0],4)<<4;
        if(m>8)clash|=Conflict(H,ref mask[0],8)<<8|Conflict(H,ref mask[0],12)<<12;
        if(m>16)clash|=Conflict(H,ref mask[0],16)<<16|Conflict(H,ref mask[0],20)<<20;

        return clash&(int)(uint.MaxValue>>(32-m));
    }
    int packLimit,packBase,packCount;
    ulong packAvailable,packL,packR;
    [MethodImpl(MethodImplOptions.AggressiveOptimization)]
    int Clique(Pair U,int t,int width,int q,int avail,Pair valid,Pair left,Pair right,
        Vector256<byte> v0,Vector256<byte> v1,Vector256<byte> v2,Vector256<byte> v3){
        int k=Math.Min(255,avail/q+12);
        var K=Vector256.Create((byte)(k-1));
        ulong vx=valid.x&Good(v0,v1,K),vy=width<=64?0:valid.y&Good(v2,v3,K);
        int digits=BitOperations.PopCount(vx)+BitOperations.PopCount(vy);
        if(digits>(q==5?22:14)||digits==0)return digits==0&&avail<q*k?-1:255;
        int amount=avail-q*k;
        int d=L-t;
        ulong available=~Extract(U,d-63) & (ulong.MaxValue<<Math.Max(0,63+55-d)),lhs=left.Window(L-63),rhs=right.Window(L-63);
        int cost=pen1[d];
        ref byte row=ref storage[0];
        v0.StoreUnsafe(ref row);v1.StoreUnsafe(ref row,32);v2.StoreUnsafe(ref row,64);v3.StoreUnsafe(ref row,96);
        int m=0,record=0;
        ref ulong baseMask=ref mask[0];
        for(int a=0;a<2;a++){
            for(ulong s=a==0?vx:vy;s!=0;s&=s-1){
                int i=a*64+BitOperations.TrailingZeroCount(s);
                int z=width-1-i;
                ulong hit=available&((i<64?rhs>>i:0)|(z<64?lhs>>z:0));
                int loss=k-storage[i];
                int fee=Math.Min(cost,loss);
                amount+=loss-fee;
                benefit[m]=fee;
                mask[m++]=hit;
            }
        }
        if(amount>=0)return 255;
        for(int j=0;j<m;j++){
            var H=Vector256.Create(mask[j]);
            int clash=Conflict(H,ref baseMask,0)|Conflict(H,ref baseMask,4)<<4;
            if(j>8)clash|=Conflict(H,ref baseMask,8)<<8|Conflict(H,ref baseMask,12)<<12;
            if(j>16)clash|=Conflict(H,ref baseMask,16)<<16|Conflict(H,ref baseMask,20)<<20;

            clash&=(int)((1U<<j)-1);
            labels[j]=clash;
            int fee=benefit[j];
            if(clash!=0)record=PackBest(clash,fee,record);
            else record=Math.Max(fee,record);
            best[j+1]=record;
        }
        amount+=record;
        packLimit=k;
        packBase=amount-record;
        packCount=m;
        packAvailable=available;
        packL=vx;
        packR=width>=64?ReverseBits(Extract(new Pair(vx,vy),width-64)):ReverseBits(vx)>>(64-width);
        return amount<0?-1:Math.Min(255,amount+k);
    }
    int[] pen1=new int[154];
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    bool Required(Pair U,int t,int width,int q,int holes,int floor,int k,int avail,int balance,
        Vector256<byte> v0,Vector256<byte> v1,Vector256<byte> v2,Vector256<byte> v3){
        int m=Math.Min(width/2,Math.Min(63,Math.Min(chosen[2],L-chosen[2])));
        if(m<=holes)return true;
        ulong absent=~ReverseBits(Extract(U,L-t-63))&((1UL<<m)-1);
        int c=BitOperations.PopCount(absent);
        if(c<=holes)return true;
        if(c>q+holes)return false;
        ref byte row=ref storage[0];
        v0.StoreUnsafe(ref row);v1.StoreUnsafe(ref row,32);v2.StoreUnsafe(ref row,64);v3.StoreUnsafe(ref row,96);
        int rem=avail-q*floor,big=0;
        for(ulong s=absent;s!=0;s&=s-1){
            int j=BitOperations.TrailingZeroCount(s);
            int v=Math.Min(storage[j],storage[width-1-j]);
            rem-=v-floor;
            balance-=Math.Max(0,v-k);
            big=Math.Max(big,v);
        }
        return rem+holes*Math.Max(0,big-floor)>=0 && balance+holes*Math.Max(0,big-k)>=0;
    }
    const int firstFreq=234;
    const int freq2=252;
    

    void Init2(){
        for(int j=1;j<=L;j++)mprice[j]=(byte)(32*Math.Min(w[j],(int)(weight[j]>>32))/scale+Bonus);
        for(int d=64;d<=L;d++){
            pen1[d]=255;
            for(int j=Math.Max(55,d-63);j<=d;j++){
                pen1[d]=Math.Min(pen1[d],32*w[j]/scale+Bonus);

            }
        }
    }
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    void Put(ref byte ptr,int i,uint word,Vector256<byte>[] pp){
        var v=Avx2.Shuffle(Vector256.Create(word).AsByte(),broadcast);
        var m=Avx2.And(Avx2.CompareEqual(Avx2.And(v,bits),bits),pp[i]);
        m.StoreUnsafe(ref ptr,(nuint)(192+i*32));
        Avx2.Shuffle(Avx2.Permute2x128(m,m,1),rev).StoreUnsafe(ref ptr,(nuint)(161-i*32));
    }
    const int Thick=26;
    const int Bonus=0;
    byte[] middle=new byte[192*19],mprice=new byte[192];
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    void Extend(int n,int t,Pair opposite,bool lower){
        int c=L/2+1,u=192*n+L-c-31,v=192*n+c;
        ulong pairs=opposite.Window(2*c-t);
        uint word=(uint)Bmi2.X64.ParallelBitExtract(pairs,0x5555555555555555UL);
        var z=Avx2.Shuffle(Vector256.Create(word).AsByte(),broadcast);
        var p=Avx2.And(Avx2.CompareEqual(Avx2.And(z,bits),bits),Vector256.LoadUnsafe(ref mprice[c-t]));
        var l=Vector256.LoadUnsafe(ref middle[u]);var r=Vector256.LoadUnsafe(ref middle[v]);
        if(lower)l=Avx2.AddSaturate(l,Avx2.Shuffle(Avx2.Permute2x128(p,p,1),rev));
        else r=Avx2.AddSaturate(r,p);
        l.StoreUnsafe(ref middle[u+192]);r.StoreUnsafe(ref middle[v+192]);
    }
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    static ulong Extract(Pair a,int pos){
        if(pos==0)return a.x;
        if(pos>=64)return a.y>>(pos-64);
        return (a.x>>pos)|(a.y<<(64-pos));
    }
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    bool CheckLong(Pair U,int t,int n,int width,int holes,Pair candidates){
        int p=Math.Min(width,Math.Min(63,t));
        if(holes>=p)return true;
        ulong mask=(1UL<<p)-1;
        ulong r=Extract(candidates,width-p)&mask;
        ulong l=ReverseBits(candidates.x)>>(64-p);
        ulong missing=~(Extract(U,L-t-p+1)|r|l)&mask;
        if(BitOperations.PopCount(missing)<=holes)return true;
        for(int i=2;i<n;i++){
            int j=chosen[i];
            if(j<p)missing&=~(r>>j);
            else if(L-j<p)missing&=~(l>>(L-j));
        }
        return BitOperations.PopCount(missing)<=holes;
    }
    [MethodImpl(MethodImplOptions.AggressiveOptimization)]
    Pair Project(Pair U,int t,int n,int slack,int full,int centre,int im,int holes,Pair left,Pair right){
        ref byte ptr=ref storage[0];
        var pp=price;
        Put(ref ptr,0,(uint)U.x,pp);Put(ref ptr,1,(uint)(U.x>>32),pp);Put(ref ptr,2,(uint)U.y,pp);Put(ref ptr,3,(uint)(U.y>>32),pp);
        int q=N-n,width=L-2*t+1;
        int a=Math.Min(amax,Math.Max(0,(2*centre+q*(q>5?140000:162000)+scale/2)/scale));
        int b=Math.Abs(im)<q*scale/4?0:Math.Sign(im)*(Math.Abs(im)>q*scale/2?2:1);
        bool mandatory=Math.Min(chosen[2],L-chosen[2])>=6;
        if(mandatory&&full<=scale)a=b=0;
        int budget32=32*full+4*(a*a+b*b)*scale
            -16*(a*centre+b*im-2*N*(a+Math.Abs(b)));
        int available=budget32/scale+16*q*(a+Math.Abs(b))+Bonus*slack;
        if(available<0)return default;
        int k=Math.Min(255,available/q+2),h=Math.Max(0,k-8);
        var A=Vector256.Create((byte)k);var B=Vector256.Create((byte)h);
        Vector256<ulong> sa=default,sb=default;
        int offset=(a*(2*bmax+1)+bmax+b)*stride+t;
        var v0=emp;var v1=emp;var v2=emp;var v3=emp;
        int start=192+t;
        if(width<=64){
            for(int j=0;j<n;j++){
                int u=start-chosen[j];
                v0=Avx2.AddSaturate(v0,Vector256.LoadUnsafe(ref ptr,(nuint)u));
                v1=Avx2.AddSaturate(v1,Vector256.LoadUnsafe(ref ptr,(nuint)(u+32)));
            }
        }else if(width<=96){
            for(int j=0;j<n;j++){
                int u=start-chosen[j];
                v0=Avx2.AddSaturate(v0,Vector256.LoadUnsafe(ref ptr,(nuint)u));
                v1=Avx2.AddSaturate(v1,Vector256.LoadUnsafe(ref ptr,(nuint)(u+32)));
                v2=Avx2.AddSaturate(v2,Vector256.LoadUnsafe(ref ptr,(nuint)(u+64)));
            }
        }else{
            for(int j=0;j<n;j++){
                int u=start-chosen[j];
                v0=Avx2.AddSaturate(v0,Vector256.LoadUnsafe(ref ptr,(nuint)u));
                v1=Avx2.AddSaturate(v1,Vector256.LoadUnsafe(ref ptr,(nuint)(u+32)));
                v2=Avx2.AddSaturate(v2,Vector256.LoadUnsafe(ref ptr,(nuint)(u+64)));
                v3=Avx2.AddSaturate(v3,Vector256.LoadUnsafe(ref ptr,(nuint)(u+96)));
            }
        }
        ref byte mid=ref middle[t+n*192];ref byte costs=ref tangent[offset];
        v0=Map(v0,ref mid,ref costs,0);v1=Map(v1,ref mid,ref costs,32);
        if(width<=64){
            v0=Avx2.Or(v0,cut[Math.Min(32,width)]);
            v1=Avx2.Or(v1,cut[Math.Max(0,width-32)]);
        }else{
            v2=Avx2.Or(Map(v2,ref mid,ref costs,64),cut[Math.Min(32,width-64)]);
            v3=Avx2.Or(Map(v3,ref mid,ref costs,96),cut[Math.Max(0,width-96)]);
            sa=Loss(A,v2)+Loss(A,v3);sb=Loss(B,v2)+Loss(B,v3);
        }
        sa+=Loss(A,v0)+Loss(A,v1);sb+=Loss(B,v0)+Loss(B,v1);
        int b1=available+Total(sa)-k*q,b2=available+Total(sb)-h*q;
        if((b1|b2)<0)return default;
        int ceiling=Math.Min(255,Math.Min(b1+k,b2+h));
        int half=Math.Min(255,Math.Min(b1/2+k,b2/2+h));
        {
            int floor=Math.Min(255,16*(a*(scale+cos[t]))/scale);
            ceiling=Math.Min(ceiling,available-(q-1)*floor);
            if(mandatory&&!Required(U,t,width,q,holes,floor,k,available,b1,v0,v1,v2,v3))return default;
            if(ceiling<floor)return default;half=Math.Min(half,(available-q*floor)/2+floor);
        }
        var E=Vector256.Create((byte)ceiling);
        Pair candidates=new Pair(Good(v0,v1,E),width>64?Good(v2,v3,E):0);
        if(Count(candidates)<q)return default;
        {
            var H=Vector256.Create((byte)half);
            Pair cheap=new Pair(Good(v0,v1,H),width>64?Good(v2,v3,H):0);
            candidates=Single(U,t,n,width,holes,candidates,cheap,left,right);
        }
        if(n>=13&&n<=14&&holes>=1&&L-t>=64&&(candidates.x|candidates.y)!=0){
            packLimit=0;
            int bound=Clique(U,t,width,q,available,candidates,left,right,v0,v1,v2,v3);
            if(bound<0)return default;
            if(bound<ceiling){
                var C=Vector256.Create((byte)bound);
                candidates.x&=Good(v0,v1,C);
                if(width>64)candidates.y&=Good(v2,v3,C);
                if(Count(candidates)<q)return default;
                int lower=(bound+packLimit)/2;
                if(lower<half){
                    var H=Vector256.Create((byte)lower);
                    Pair cheap=new Pair(candidates.x&Good(v0,v1,H),width>64?candidates.y&Good(v2,v3,H):0);
                    candidates=Single(U,t,n,width,holes,candidates,cheap,left,right);
                    if((candidates.x|candidates.y)==0)return default;
                }else if(!CheckLong(U,t,n,width,holes,candidates))return default;
            }
            // Test only those positions sought as a NEXT endpoint. Future marks must be no farther out.
            if(packLimit!=0&&packBase<0){
                int lmt=(width-q)/2+1;
                ulong mm=~ReverseBits(Extract(U,L-t-63));
                if(BitOperations.PopCount(mm)>holes)lmt=Math.Min(lmt,BitOperations.TrailingZeroCount(Bmi2.X64.ParallelBitDeposit(1UL<<holes,mm))+1);
                ulong edge=(1UL<<lmt)-1;
                ulong lhs=left.Window(L-63),rhs=right.Window(L-63);
                for(int side=0;side<2;side++){
                    ulong bits=edge&(side==0?candidates.x:width>=64?ReverseBits(Extract(candidates,width-64)):ReverseBits(candidates.x)>>(64-width));
                    for(;bits!=0;bits&=bits-1){
                        int z=BitOperations.TrailingZeroCount(bits),j=width-1-z;
                        int i=side==0?z:j;
                        int fee=storage[i];
                        int remain=packBase+packLimit-fee;
                        if(remain>=0)continue;
                        ulong hit=packAvailable&((side==0?rhs:lhs)>>z | (j<64?(side==0?lhs:rhs)>>j:0));
                        ulong gone=(1UL<<z)-1;
                        int permitted=CanPack(hit,packCount);
                        permitted&=(-1<<BitOperations.PopCount(packL&gone)) & ((1<<(packCount-BitOperations.PopCount(packR&gone)))-1);
                        if(PackBest(permitted,remain,-1)<0){
                            if(i<64)candidates.x&=~(1UL<<i);
                            else candidates.y&=~(1UL<<i);
                        }
                    }
                }
            }
        }
        return candidates;
    }
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    static Pair At(Pair a,int shift){
        if(shift<64)return new Pair(a.x<<(64-shift),(a.x>>shift)|(a.y<<(64-shift)));
        if(shift==64)return a;
        return new Pair((a.x>>shift)|(a.y<<(128-shift)),a.y>>shift);
    }
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    long Sum(Pair b){
        long s=0;
        for(ulong v=b.x;v!=0;v&=v-1)s+=weight[BitOperations.TrailingZeroCount(v)];
        for(ulong v=b.y;v!=0;v&=v-1)s+=weight[64+BitOperations.TrailingZeroCount(v)];
        return s;
    }
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    static int Count(Pair b)=>BitOperations.PopCount(b.x)+BitOperations.PopCount(b.y);
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    long Cost(Pair a,Pair b,Pair U){
        var both=a&b;
        var twice=both&U;
        long debit=Sum((U&(a|b))|both);
        return (twice.x|twice.y)==0?debit:debit+Sum(twice);
    }
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    static int LossCount(Pair a,Pair b,Pair U,int n){
        return n-BitOperations.PopCount((a.x|b.x)&~U.x)-BitOperations.PopCount((a.y|b.y)&~U.y);
    }
    [MethodImpl(MethodImplOptions.AggressiveOptimization)]
    void Fast(int t,int n,int h,int slack,long money,Pair left,Pair right,Pair U,int centre,int im){
        nodes++;
        if((nodes&262143)==0){
            if(DateTime.UtcNow>=end||nodes>=limit||File.Exists("17-STOP")||File.Exists("parts.stop")||File.Exists("STOP")){abort=true;return;}
            if((nodes&268435455)==0)Log("progress");
        }
        int d=L-t,q=N-n;
        if(q==0){found=true;Log("WITNESS "+String.Join(",",chosen));return;}
        if(d-t+1<q)return;
        long extra=money-need[d*32+h];
        if(!Solvent(extra))return;
        if(q==1){
            for(int p=t;p<=d;p++){
                var a=At(left,L-p);var b=At(right,p);
                if(Count(a&U)+Count(b&(U|a))<=slack){chosen[n]=p;found=true;Log("WITNESS "+String.Join(",",chosen));return;}
            }
            return;
        }
        Pair valid=Project(U,t,n,slack,(int)extra,centre,im,h,left,right);
        if((valid.x|valid.y)==0)return;
        int first=t,width=d-t+1,len=1+(width-q)/2;
        ulong stop=(1UL<<len)-1;
        ulong possibleL=valid.x,possibleR=width>=64?ReverseBits(Extract(valid,width-64)):ReverseBits(valid.x)>>(64-width);
        ulong missing=~ReverseBits(Extract(U,d-63));
        ulong events=stop&(missing|possibleL|possibleR);
        for(;events!=0;events&=events-1){
            int j=BitOperations.TrailingZeroCount(events);
            t=first+j;d=L-t;
            bool canLeft=((possibleL>>j)&1)!=0;
            bool canRight=((possibleR>>j)&1)!=0;
            if(canRight){
                var a=At(left,t);var b=At(right,d);
                int loss=LossCount(a,b,U,n);
                if(loss<=slack){
                    long cash=loss==0?money:money-Cost(a,b,U);
                    if(Solvent(cash-need[(d-1)*32+h])){
                        var R=U|a|b;
                        var r=right;r.Set(d-64);chosen[n]=d;
                        Extend(n,t,left,true);Fast(t+1,n+1,h,slack-loss,cash,left,r,R,centre+cos[t],im+sine[d]);
                        if(abort||found)return;
                        if(canLeft&&loss+2<=slack&&Solvent(cash-weight[t]-weight[d]-need[(d-1)*32+h])){
                            var f=At(left,d);var g=At(r,t);
                            int cost=loss+LossCount(f,g,R,n+1);
                            if(cost<=slack){
                                long rest=cash-Cost(f,g,R);
                                if(Solvent(rest)){
                                    var l=left;l.Set(d-64);chosen[n+1]=t;
                                    Extend(n+1,t,right,false);Fast(t+1,n+2,h,slack-cost,rest,l,r,R|f|g,centre+2*cos[t],im);
                                    if(abort||found)return;
                                }
                            }
                        }
                    }
                }
            }
            if(canLeft){
                var a=At(left,d);var b=At(right,t);
                int loss=LossCount(a,b,U,n);
                if(loss<=slack){
                    long cash=loss==0?money:money-Cost(a,b,U);
                    if(Solvent(cash-need[(d-1)*32+h])){
                        var l=left;l.Set(d-64);chosen[n]=t;
                        Extend(n,t,right,false);Fast(t+1,n+1,h,slack-loss,cash,l,right,U|a|b,centre+cos[t],im+sine[t]);
                        if(abort||found)return;
                    }
                }
            }
            if(((missing>>j)&1)!=0){
                if(h==0)return;
                money-=2*scale*unitPair-weight[d]; h--;
                if(!Solvent(money-need[(d-1)*32+h]))return;
            }
        }
    }
    // The low bits hash the first eight endpoint decisions. Remaining bits hash twelve.
    // A terminal node above a gate uses its current prefix padded with absent marks.
    int part=-1;
    int parts=1;
    static uint Mix(uint x){
        unchecked{
            x^=x>>16;x*=0x7feb352dU;x^=x>>15;x*=0x846ca68bU;return x^(x>>16);
        }
    }
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    uint Prefix(Mask left,Mask right,int width){
        return (uint)(left.Shift(L-width).x | (right.Shift(L-width).x<<16));
    }
    bool Assigned(int t,int n,Mask left,Mask right){
        uint low=(uint)Math.Min(15,parts-1);
        bool last=n+1>=N;
        if((t==9||t<9&&last) && (Mix(Prefix(left,right,8))&low)!=((uint)part&low))return false;
        if((t==13||t<13&&last) && (Mix(Prefix(left,right,12))&((uint)(parts-1)&~low))!=((uint)part&~low))return false;
        return true;
    }
    public static string Segment(int marks,int target,int span,int residue,int partitions,long limit,string deadline,string file){
        if(residue<0||residue>=partitions||partitions>65536||!BitOperations.IsPow2(partitions))throw new ArgumentException();
        return new RulerFocus{part=residue,parts=partitions}.Run(marks,target,span,limit,deadline,file);
    }
    [MethodImpl(MethodImplOptions.AggressiveOptimization)]
    void Visit(int t,int n,int h,int oddGone,int ev,int slack,long money,Mask left,Mask right,Mask U,bool sym,int centre){
        if(parts>1&&t<=13&&!Assigned(t,n,left,right))return;
        if(t>=Thick&&n>=10&&!sym){
            int im=0;
            for(int j=2;j<n;j++)im+=sine[chosen[j]];
            Fast(t,n,h,slack,money,new Pair(left.y,left.z),new Pair(right.y,right.z),new Pair(U.x,U.y),centre,im);
            return;
        }
        ++nodes;
        if((nodes&262143)==0){
            if(DateTime.UtcNow>=end||nodes>=limit||File.Exists("17-STOP")||File.Exists("parts.stop")||File.Exists("STOP")){abort=true;return;}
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
                Extend(n,t,new Pair(left.y,left.z),true); Visit(t+1,n+1,h,oddGone,ev+1-(d&1),slack-loss,cash,left,r,R,false,centre+cos[t]);
                if(abort||found)return;
                if(t<d){
                    var f=left.Shift(d);var g=r.Shift(t);
                    var V=R|f|g;int cost=2*n+1+U.Size-V.Size;
                    if(cost<=slack){
                        long rest=cash-Weight(f&R)-Weight(g&(R|f));
                        if(Solvent(rest)){
                            var l=left;l.Set(d);chosen[n+1]=t;
                            Extend(n+1,t,new Pair(right.y,right.z),false); Visit(t+1,n+2,h,oddGone,ev+2-(d&1)-(t&1),slack-cost,rest,l,r,V,sym,centre+2*cos[t]);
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
                    Extend(n,t,new Pair(right.y,right.z),false); Visit(t+1,n+1,h,oddGone,ev+1-(t&1),slack-loss,cash,l,right,V,false,centre+cos[t]);
                }
            }
        }
    }
    public static string Search(int marks,int target,int span,long nodeLimit,string deadline,string file){
        var s=new RulerFocus();
        return s.Run(marks,target,span,nodeLimit,deadline,file);
    }
    string Run(int marks,int target,int span,long nodeLimit,string deadline,string file){
        if(!Avx2.IsSupported||!Bmi2.X64.IsSupported)throw new NotSupportedException();
        N=marks;L=span;K=target;log=file;pairs=N*(N-1)/2;budget=pairs-K;
        if(L<K||L<130||L>153||N>18||N<3||K<1||L-K>=32)throw new ArgumentException();
        end=DateTimeOffset.Parse(deadline).UtcDateTime;limit=nodeLimit;
        chosen=new int[N];chosen[0]=0;chosen[1]=L;
        w=new int[L+1];weight=new long[L+1];need=new long[(L+1)*32];
        long money=unitPair*(N*N*scale/2+2*scale*(L-K));
        for(int i=1;i<=L;i++){
            int y=Unit(i,2,freq2);
            w[i]=Unit(i);weight[i]=Pack(w[i],y);money-=weight[i];
            if(w[i]<0||w[i]>2*scale||y<=0||y>2*scale)throw new Exception("weight");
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
        Init();Init2();var init=new Mask();init.Set(L);
        Log("start");if(Solvent(money))Visit(1,2,L-K,0,2-(L&1),budget,money,init,init,init,true,2*cos[0]);
        string result=found?"FOUND":abort?"INCOMPLETE":"EXCLUDED";
        Log(result);return result;
    }
}
