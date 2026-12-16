'use strict'
// Only order, size, degrees and a few paths are required here.
// All labels and row numbers in this script start at 0.
const assert = require('node:assert/strict')
const fs = require('node:fs')
function decode(g){
  const n = g.charCodeAt(0)-63
  assert.equal(n,21)
  assert.equal(g.length,36)
  const N=Array.from({length:n},()=>new Set())
  let b=0
  for(let i=1;i<n;i++)for(let j=0;j<i;j++,b++){
    if(((g.charCodeAt(1+Math.floor(b/6))-63)>>(5-b%6))&1){
      N[i].add(j)
      N[j].add(i)
    }
  }
  assert.equal(N.reduce((s,r)=>s+r.size,0),112)
  return N
}
const all=fs.readFileSync(__dirname+'/39-Core.g6','utf8').trim().split(/\s+/).map(decode)
assert.equal(all.length,159)
let eligible=0,paths=0,many=0,neighbor=0,pair=0,remaining=[]
for(let [row,N] of all.entries()){
  if(N.some(S=>S.size<4))continue
  eligible++
  const four=N.flatMap((S,v)=>S.size===4?[v]:[])
  assert(four.length>0)
  for(let j of four)for(let i of four)for(let k of four){
    if(i>=k||!N[j].has(i)||!N[j].has(k)||N[i].has(k))continue
    paths++
    const outside=four.filter(v=>v!==i&&v!==j&&v!==k)
    if(outside.length>3){many++;continue}
    if(outside.some(v=>[i,j,k].some(w=>N[w].has(v)))){neighbor++;continue}
    if([...N[i]].some(v=>v!==j&&N[k].has(v))){pair++;continue}
    remaining.push([row,i,j,k])
  }
}
assert.deepEqual([eligible,paths,many,neighbor,pair],[32,15,5,7,2])
assert.deepEqual(remaining,[[9,10,12,16]])
// Row 9. Rhombi 10,12,16,center and 10,12,2,1 force
// center - 1 = 16 - 2, hence an unwanted center neighbor.
const N=all[9]
for(let [u,v] of [[10,12],[12,16],[12,2],[2,1],[1,10],[16,2]])assert(N[u].has(v))
console.log({eligible,paths,many,neighbor,pair,remaining})
console.log('The final path forces an extra center neighbor. No wheel possible.')
