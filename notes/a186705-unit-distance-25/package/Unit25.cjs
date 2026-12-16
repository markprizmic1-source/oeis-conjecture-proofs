'use strict'
// A single entry point for the 25-point calculation. Requires recent Node.js.
// Verifies our finite implications of the three external counts, without
// purporting to repeat the distributed enumerations that furnished them.
const assert=require('node:assert/strict')
const x=[[0,0],[1,0],[2,0],[0,1],[1,1]]
const points=x.flatMap(([a,b])=>x.map(([c,d])=>[a,b,c,d]))
let unit=0
for(let i=1;i<points.length;i++)for(let j=0;j<i;j++){
  const [a,b,c,d]=points[i].map((t,k)=>t-points[j][k])
  // Displacement times 12 is p+q*sqrt(33)+i*(r*sqrt(3)+s*sqrt(11)).
  const p=12*a+6*b+10*c+5*d,q=-d,r=6*b+5*d,s=2*c+d
  const h=p*p+33*q*q+3*r*r+11*s*s
  assert(h>0)
  if(h===144&&p*q+r*s===0)unit++
}
assert.equal(unit,72)
console.log('Explicit construction',points.length,unit)
const {G21,G22,G23,decode,edges,pop,append,options,models,verify,rejectGram}=require('./39-Proof.cjs')
require('./Rim.cjs')
// Alexeev, Mixon and Parshall, arXiv:2412.11914v2, Table 3.
// The typeset left single quote is the ASCII grave accent in graph6.
const T=[
  'Tsc@IGC@GD?R?S?Wd@A_CK@HG@VM??PRKOUZ',
  'TCKx?D?OI?OMCBSA_L?ApA_gEA\\EG?PBSCPV',
  'TCTWACAG@@CDKC?e?QgQA@OMOq]F??OUcCEj',
  'TCS`?H??XIZ?K_Co`CG@JO[?EOSCpGOTSCE\\',
  'T??_`OhSCSYA@I?c?OyWBEa@c?SIU?Aa[?el'
].map(decode);
function test(list,d,n,m){
  const count={eligible:0,local:0,linear:0,gram:0};
  for(let [i,G] of list.entries()){
    assert(G.length===n && edges(G)===m);
    if(Math.min(...G.map(pop))<d-1)continue;
    count.eligible++;
    for(const a of options(G,d)){
      const H=append(G,a);
      if(Math.min(...H.map(pop))<d)continue;
      count.local++;
      let linear=false;
      for(const C of models(H))if(verify(H,C)){
        if(!linear)count.linear++;
        linear=true;
        if(!rejectGram(H,C)){
          count.gram++;
          console.log('Open',n,m,i,a,C.length);
          break;
        }
      }
    }
  }
  console.log(n,m,d,count);
  assert.equal(count.gram,0);
  return count.eligible;
}
assert.equal(T.length,5);assert.equal(G21.length,159);
assert.equal(test(T,4,21,57),5);
test(T,5,21,57);
assert.equal(test(G21,5,21,56),32);
assert.equal(test(G22.filter(G=>edges(G)===60),5,22,60),29);
assert.equal(test(G23,5,23,64),31);
console.log('CPU',process.cpuUsage());
const {gadgets}=require('./23-Patterns.cjs')
function proof({edges:E,pair:[p,q]}) {
  const n=Math.max(...E.flat())+1;
  const adjacent=Array.from({length:n},()=>new Set());
  for(const [i,j] of E){adjacent[i].add(j);adjacent[j].add(i);}
  assert(!adjacent[p].has(q));
  const rows=[];
  function relation(i,j,u,v){
    let R=Array(n).fill(0n);
    R[i]++;R[j]--;R[u]--;R[v]++;
    return R;
  }
  // Integer echelon reduction of f(i)+f(v)-f(j)-f(u) over the rhombus relations.
  function reduce(R){
    for(const [t,B] of rows)if(R[t])R=R.map((x,j)=>B[t]*x-R[t]*B[j]);
    return R;
  }
  for(let i=0;i<n;i++)for(let v=i+1;v<n;v++){
    const L=Array.from(adjacent[i]).filter(j=>adjacent[v].has(j));
    for(let a=0;a<L.length;a++)for(let b=0;b<a;b++){
      const R=reduce(relation(i,L[a],L[b],v));
      let t=R.findIndex(x=>x!==0n);
      if(t>=0)rows.push([t,R]);
    }
  }
  for(const [i,j] of E)for(const [u,v] of [[i,j],[j,i]]){
    if(reduce(relation(p,q,u,v)).every(x=>!x))return [p,q,u,v];
  }
  throw Error('No equality witness found');
}
assert.equal(gadgets.length,6);
for(let i=0;i<gadgets.length;i++)console.log('Gadget',i,proof(gadgets[i]));
console.log('All checks passed, conditional on the stated coverage and count assumptions.')
