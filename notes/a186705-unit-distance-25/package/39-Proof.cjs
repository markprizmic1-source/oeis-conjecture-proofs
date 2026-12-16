'use strict';
// Conditional verification for u(25). All rows are read from graph6 data.
// Routines adapted from 36-Attach.cjs, 36-Coverage.cjs, 36-Linear.cjs and 39-Root.cjs.
// There is no random sampling, floating-point tolerance or modular sieve here.
const fs = require('node:fs'), path = require('node:path'), assert = require('node:assert/strict');
const read = f => fs.readFileSync(path.join(__dirname,f),'utf8');
const bit = i => 1 << i, idx = m => 31 - Math.clz32(m & -m);
function pop(m) {
  m -= (m >>> 1) & 0x55555555;
  m = (m & 0x33333333) + ((m >>> 2) & 0x33333333);
  return (((m + (m >>> 4)) & 0x0f0f0f0f)*0x01010101) >>> 24;
}
function connect(G,u,v) { G[u] |= bit(v); G[v] |= bit(u); }
function decode(s) {
  const n = s.charCodeAt(0) - 63, G = Array(n).fill(0);
  assert(n > 0 && n < 30);
  assert(/^[?-~]+$/.test(s));
  const bits = Array.from(s.slice(1), ch => (ch.charCodeAt(0)-63).toString(2).padStart(6,'0')).join('');
  assert.equal(bits.length,6*Math.ceil(n*(n-1)/12));
  let k = 0;
  for(let j=1;j<n;j++) for(let i=0;i<j;i++) if(bits[k++]==='1') connect(G,i,j);
  return G;
}

function input(f,n) {
  const rows=read(f).trim().split(/\s+/).map(decode);
  assert(rows.every(g=>g.length===n));
  return rows;
}
const G22=input('26-Pool.g6',22).concat(input('39-L22.g6',22));
const G23=input('39-Full23.g6',23), G21=input('39-Core.g6',21);
const {createHash} = require('node:crypto');
const {forbidden,gadgets}=require('./23-Patterns.cjs');
const sha=s=>createHash('sha256').update(s).digest('hex');
assert.equal(sha(JSON.stringify(forbidden).replaceAll(',',', ')),'8e8a81a145f75a6599332f50258f1bd28b5f439d19a3ed53351cbbba1b6adc7c');
assert.equal(sha(JSON.stringify(gadgets,null,1)),'a904487c6c327be215825bb129144445c16511495984cd5a3897012e906de629');
assert.equal(forbidden.length,398);
assert.equal(gadgets.length,6);
// The 24-point report uses root (24,69,5) and two overrides.
const cap=[0,0,1,3,5,7,9,12,14,18,20,23,27,30,33,37,41,43,46,50,54,57,60,64];

function table(n,m,k) {
  const reach=[];reach[n]={[m]:k};
  for(;n>10;n--){
    let parent=reach[n-1]={};
    for(const [size,min] of Object.entries(reach[n]))for(let d=min;n*d<=2*size;d++){
      const e=size-d;
      if(e<=cap[n-1])parent[e]=Math.min(parent[e]??n,Math.max(0,d-1));
    }
  }
  return reach;
}
const r24=table(24,69,5),r23=table(23,65,5);
assert.deepEqual(r24[23],{64:4});assert.deepEqual(r24[22],{59:4,60:3});
assert.deepEqual(r23[22],{60:4});assert.deepEqual(r23[21],{55:4,56:3});
function checkReach(G,reach){
  const done=new Set();
  function visit(mask) {
    if(done.has(mask))return;
    done.add(mask);
    let n=pop(mask),edges2=0,d=30,R=0;
    for(let m=mask;m;m&=m-1){
      const h=pop(G[idx(m)]&mask);
      edges2+=h;
      if(h<d){d=h;R=0;}
      if(h===d)R|=m&-m;
    }
    assert(d>=reach[n][edges2/2]);
    if(n>10)for(let r=R;r;r&=r-1)visit(mask^(r&-r));
  }
  visit(bit(G.length)-1);
  return done.size;
}
// Merge matching initial lists of required adjacencies. A path order is
// chosen solely for efficiency. No unspecified edge or nonedge is tested.
const root={next:[]};
function compile(E,N) {
  const n=Math.max(...E.flat())+1,A=Array(n).fill(0);
  for(const [i,j] of E){A[i]|=bit(j);A[j]|=bit(i);}
  const order=[];
  let parent=root,rest=bit(n)-1,checked=0,missing=0;
  while(rest){
    let best=-1,v=-1;
    for(let m=rest;m;m&=m-1){
      const i=idx(m),score=100*pop(A[i]&~rest)+pop(A[i]);
      if(score>best){best=score;v=i;}
    }
    let must=0,avoid=-1;
    for(let j=0;j<order.length;j++){
      if(A[v]&bit(order[j]))must|=bit(j);
      if(N&&N.includes(v)&&N.includes(order[j]))avoid=j;
    }
    checked+=pop(must);
    if(avoid>=0)missing++;
    let child=parent.next.find(c=>c.must===must&&c.avoid===avoid);
    if(!child){
      child={must,avoid,next:[],end:false};
      parent.next.push(child);
    }
    parent=child;
    order.push(v);rest^=bit(v);
  }
  assert.equal(checked,E.length);assert.equal(missing,N?1:0);
  parent.end=true;
  return A;
}
const controls=forbidden.map(E=>compile(E)).concat(gadgets.map(x=>compile(x.edges,x.pair)));
function hit(G){
  const mapped=Array(G.length).fill(0);
  function visit(parent,k,unused){
    for(const c of parent.next){
      let m=unused;
      for(let h=c.must;m&&h;h&=h-1)m&=mapped[idx(h)];
      if(c.avoid>=0)m&=~mapped[c.avoid];
      if(c.end&&m)return true;
      for(let t=m;t;t&=t-1){
        mapped[k]=G[idx(t)];
        if(visit(c,k+1,unused^(t&-t)))return true;
      }
    }
    return false;
  }
  return visit(root,0,bit(G.length)-1);
}
for(const control of controls) assert(hit(control));

function rootedKeys(all){
 const n=all[0].length;
 assert(all.every(G=>G.length===n));
 const tables=Array.from({length:4},()=>new Map());
 return all.map(G=>{
   let keys=[];
   for(let t=0;t<n;t++){
     let c=G.map((z,i)=>pop(z)+(i===t?100:0));
     for(const table of tables) c=G.map((m,i)=>{
       let a=[];
       for(;m;m&=m-1)a.push(c[idx(m)]);
       const key=c[i]+'|'+a.sort((x,y)=>x-y).join();
       if(!table.has(key))table.set(key,table.size);
       return table.get(key);
     });
     keys.push(c.sort((x,y)=>x-y).join());
   }
   return keys.sort().join(';');
 });
}
function distinguish39(all){assert.equal(new Set(rootedKeys(all)).size,all.length);}

// Each column contains the complex positions of all vertices for one basis solution.
// Coefficients a+b*w, w^2=w-1, are stored as neighboring entries.
function gcd(a,b){while(b){let r=a%b;a=b;b=r;}return a;}
function impose(C,u,v,x,y,sign) {
  // f(u)-f(v)=w^sign (f(x)-f(y)).
  let A=[],B=[],p=-1,best=Infinity;
  for(let j=0;j<C.length;j++){
    const c=C[j],r=c[2*x]-c[2*y],s=c[2*x+1]-c[2*y+1];
    const a=A[j]=c[2*u]-c[2*v]-(sign===1?-s:sign===-1?r+s:r);
    const b=B[j]=c[2*u+1]-c[2*v+1]-(sign===1?r+s:sign===-1?-r:s);
    const d=Math.max(Math.abs(a),Math.abs(b));
    if(d>0&&d<best){p=j;best=d;}
  }
  if(p<0)return C;
  const R=[],P=C[p];
  for(let j=0;j<C.length;j++){
    if(j===p)continue;
    if(!A[j]&&!B[j]){R.push(C[j]);continue;}
    let t=[],g=0,h=0;
    // Entry absolute values <= 1e6, differences after rotation <= 6e6.
    // Before reduction even six products have absolute sum <= 3.6e13.
    for(let i=0;i<P.length;i+=2){
      const a=C[j][i],b=C[j][i+1],x=P[i],y=P[i+1];
      const l=a*A[p]-b*B[p]-x*A[j]+y*B[j];
      const m=a*B[p]+b*A[p]+b*B[p]-x*B[j]-y*A[j]-y*B[j];
      t.push(l,m);
      g=gcd(g,gcd(Math.abs(l),Math.abs(m)));
      h=Math.max(h,Math.abs(l),Math.abs(m));
    }
    assert(g>0 && h<=1e6*g);
    if(g!==1)for(let i=0;i<t.length;i++)t[i]/=g;
    R.push(t);
  }
  return R;
}
function injective(C,n) {
  for(let i=0;i<n;i++)for(let j=0;j<i;j++){
    let k=0;
    while(k<C.length&&C[k][2*i]===C[k][2*j]&&C[k][2*i+1]===C[k][2*j+1])k++;
    if(k===C.length)return false;
  }
  return true;
}
function* models(G) {
  const n=G.length,T=[];
  let C=Array.from({length:n-1},(_,i)=>Array.from({length:2*n},(_,j)=>Number(2*i===j)));
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
    let p=-1;
    for(let k=0;k<n;k++)if((G[i]&G[j])>>k&1){
      if((G[i]>>j&1)&&k>j)T.push([i,j,k]);
      if(p>=0)C=impose(C,i,p,k,j,0);
      p=k;
    }
  }
  function* step(C,t) {
    if(!injective(C,n))return;
    if(t===T.length){yield C;return;}
    const [i,j,k]=T[t];
    for(let sign of [-1,1])yield* step(impose(C,i,j,k,j,sign),t+1);
  }
  yield* step(C,0);
}
// Substitute actual Eisenstein integers for the basis parameters and independently
// check the resulting coordinates. The radix makes all prescribed tests lossless.
function verify(G,C) {
  const X=[],Y=[],D=new Set(),N=[];
  for(let i=0;i<G.length;i++){
    let a=0n,b=0n;
    for(const c of C){
      a=100000000n*a+BigInt(c[2*i]);
      b=100000000n*b+BigInt(c[2*i+1]);
    }
    X.push(a);Y.push(b);
    for(let j=0;j<i;j++){
      let r=a-X[j],s=b-Y[j];
      assert(r||s);
      if(G[i]>>j&1){
        for(let k=0;k<6;k++){D.add([r,s].join());[r,s]=[-s,r+s];}
      }else N.push([r,s].join());
    }
  }
  for(let i=0;i<G.length;i++)for(let j=0;j<i;j++){
    let p=-1;
    for(let k=0;k<G.length;k++)if((G[i]&G[j])>>k&1){
      if(p>=0){
        assert(X[i]+X[j]===X[k]+X[p]);
        assert(Y[i]+Y[j]===Y[k]+Y[p]);
      }
      p=k;
      if(G[i]>>j&1){
        const a=X[i]-X[k],b=Y[i]-Y[k],c=X[j]-X[k],d=Y[j]-Y[k];
        assert((a===-d&&b===c+d)||(a===c+d&&b===-c));
      }
    }
  }
  return N.every(s=>!D.has(s));
}

function check(all,reach) {
  distinguish39(all);
  let masks=0,bins={};
  for(const G of all){
    const k=G.length+'-'+edges(G)+'-'+Math.min(...G.map(pop));
    bins[k]=(bins[k]||0)+1;
    masks+=checkReach(G,reach);
    assert(!hit(G));
    let good=false;
    for(const C of models(G))if(verify(G,C)){good=true;break;}
    assert(good);
  }
  console.log({total:all.length,masks,bins});
  return bins;
}

const edges = G => G.reduce((t,m) => t+pop(m),0)/2;
function append(G,m) {
  const n=G.length,H=G.slice();
  H.push(m);
  for(let t=m;t;t&=t-1) H[idx(t)] |= bit(n);
  return H;
}
// No three common neighbors, and no K4. Quantify over all translations
// implied by a square with first directed edge (i,j).
function valid(H) {
  for(let i=0;i<H.length;i++) for(let j=0;j<i;j++){
    const h = H[i]&H[j];
    if(pop(h)>2 || ((H[i]&bit(j)) && h && (H[idx(h)]&h))) return false;
  }
  const X=[],Y=[];
  for(let i=1;i<H.length;i++) for(let t=H[i]&(bit(i)-1);t;t&=t-1) {
    const j=idx(t);
    let n=0;
    for(let u=H[i]&~bit(j);u;u&=u-1) {
      const x=idx(u), yset=H[j]&H[x]&~bit(i);
      if(!yset) continue;
      const y=idx(yset);
      for(let h=0;h<n;h++) if(((H[x]>>X[h])&1)!==((H[y]>>Y[h])&1))return false;
      X[n]=x;Y[n]=y;n++;
    }
  }
  return true;
}
// Neighborhoods for a vertex having d old neighbors. Every old pair with
// two common neighbors is forbidden within the new neighborhood.
function options(G,d) {
  const n=G.length,R=[],ban=G.map(()=>0);
  for(let i=1;i<n;i++)for(let j=0;j<i;j++)if(pop(G[i]&G[j])>=2)connect(ban,i,j);
  function visit(m,left,r,once,twice) {
    if(!r){if(valid(append(G,m)))R.push(m);return;}
    for(let l=left;pop(l)>=r;l&=l-1){
      const i=idx(l);
      if(G[i]&twice)continue;
      visit(m|bit(i),(l&(l-1))&~ban[i],r-1,once|G[i],twice|(G[i]&once));
    }
  }
  visit(0,bit(n)-1,d,0,0);
  return R;
}
function bigGcd(a,b){while(b){const t=a%b;a=b;b=t;}return a<0n?-a:a;}
function rejectGram(H,C) {
  const r=C.length,L=[];
  for(let i=0;i<H.length;i++)for(let j=0;j<i;j++)if((H[i]>>j)&1) {
    const b=C.map(c=>BigInt(c[2*i+1]-c[2*j+1]));
    const a=C.map((c,k)=>2n*BigInt(c[2*i]-c[2*j])+b[k]);
    const row=a.map((x,k)=>x*x+3n*b[k]*b[k]);
    for(let u=0;u<r;u++)for(let v=u+1;v<r;v++){
      row.push(a[u]*a[v]+3n*b[u]*b[v], a[u]*b[v]-a[v]*b[u]);
    }
    row.push(4n);
    L.push(row);
  }
  const m=r*r,piv=Array(m).fill(-1);
  let pos=0;
  for(let k=0;k<m;k++){
    let h=pos;
    while(h<L.length && !L[h][k])h++;
    if(h===L.length)continue;
    [L[pos],L[h]]=[L[h],L[pos]];
    const A=L[pos];
    for(let i=0;i<L.length;i++)if(i!==pos&&L[i][k]){
      const B=L[i],d=B[k];
      let g=0n;
      for(let t=0;t<=m;t++){B[t]=A[k]*B[t]-d*A[t];g=bigGcd(g,B[t]);}
      if(g>1n)for(let t=0;t<=m;t++)B[t]/=g;
    }
    piv[k]=pos++;
  }
  for(let i=pos;i<L.length;i++)if(L[i][m])return true;
  const K=piv.map((p,i)=>p<0||L[p].some((x,j)=>j<m&&j!==i&&x)?null:L[p]);
  for(let i=0;i<r;i++)if(K[i]&&K[i][m]*K[i][i]<0n)return true;
  let k=r;
  for(let i=0;i<r;i++)for(let j=i+1;j<r;j++,k+=2){
    if(![i,j,k,k+1].every(t=>K[t]))continue;
    const d=[i,j,k,k+1].reduce((s,t)=>s*K[t][t],1n);
    const [a,b,u,v]=[i,j,k,k+1].map(t=>K[t][m]*(d/K[t][t]));
    if(3n*u*u+v*v!==12n*a*b)return true;
  }
  return false;
}
function viable(H,data) {
  if(!valid(H))return false;
  data.local++;
  let linear=false;
  for(const C of models(H)) if(verify(H,C)) {
    if(!linear)data.linear++;
    linear=true;
    if(!rejectGram(H,C))return true;
  }
  return false;
}
function test23() {
  const data={graphs:0, singles:0, pairs:0, local:0,linear:0,survivors:0};
  for(const G of G23){
    data.graphs++;
    assert.equal(G.length,23); assert.equal(edges(G),64);
    const d4=G.reduce((t,m,i)=>pop(m)===4?t|bit(i):t,0),R=options(G,4);
    data.singles+=R.length;
    for(const a of R) {
      const Y=append(G,a);
      for(const b of R) {
        if(b<=a || (d4&~(a|b)))continue;
        data.pairs++;
        const H=append(Y,b|bit(23));
        if(!viable(H,data))continue;
        data.survivors++;
        console.log('23 survivor',data.graphs,a,b);
      }
    }
  }
  assert.equal(data.graphs,31);
  assert.equal(data.survivors,0);
  console.log('23',data);
}
function test22() {
  const data={graphs:0, singles:0, pairs:0, pairsValid:0, triples:0, local:0,linear:0,survivors:0};
  for(const G of G22){
    if(edges(G)!==59)continue;
    data.graphs++;
    const d4=G.reduce((t,m,i)=>pop(m)===4?t|bit(i):t,0),R=options(G,4);
    if(!R.length)continue;
    let S;
    data.singles+=R.length;
    for(const a of R){
      const Y=append(G,a);
      for(const b of R){
        if(d4&~(a|b))continue;
        if(pop(a&b)>2)continue;
        data.pairs++;
        const Z=append(Y,b|bit(22));
        if(!valid(Z))continue;
        data.pairsValid++;
        const current=Z.reduce((t,m,i)=>pop(m)===5?t|bit(i):t,0);
        for(const tri of [false,true]){
          if(tri && (a>=b || pop(a&b)>1))continue;
          if(!tri && pop(d4&~a)>1)continue;
          if(tri&&!S)S=options(G,3);
          for(const c of tri?S:R){
            if(!tri&&b>=c)continue;
            if(pop(b&c)>1 || pop(a&c)>(tri?1:2))continue;
            const x = c|bit(22)|(tri?bit(23):0), low=current&~x;
            let ok=true;
            for(let j=low;j;j&=j-1) if(Z[idx(j)]&low){ok=false;break;}
            if(!ok)continue;
            data.triples++;
            const H=append(Z,x);
            if(!viable(H,data))continue;
            data.survivors++;
            console.log('22 survivor',data.graphs,tri,a,b,c);
          }
        }
      }
    }
  }
  assert.equal(data.graphs,779);
  assert.equal(data.survivors,0);
  console.log('22',data);
}


assert.deepEqual(check(G23,r24),{'23-64-4':31});
assert.deepEqual(check(G22,r24),{'22-59-4':778,'22-59-5':1,'22-60-3':84,'22-60-4':28,'22-60-5':1});
assert.deepEqual(check(G21,r23),{'21-56-3':127,'21-56-4':32});
test23();
test22();
console.log('All three class and extension checks passed.');
console.log('CPU',process.cpuUsage());
module.exports={G21,G22,G23,decode,edges,pop,append,options,models,verify,rejectGram};

