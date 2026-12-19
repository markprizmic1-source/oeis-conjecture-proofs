// Independent of the search program and all its logs.
'use strict'
const assert=require('node:assert/strict')
const S=[0,2,7,15,16,19,42,66,72,94,104,115]
const A=S.slice(0,6),M=S.concat(A.map(x=>x+133))
const modular=new Set()
for(const x of S)for(const y of S)if(x!==y)modular.add((x-y+133)%133)
assert.equal(modular.size,132)
assert(!modular.has(0))
assert(S.every(x=>S.includes((11*x+72)%133)))
assert.equal(new Set(M).size,18)
assert.equal(Math.min(...M),0)
assert.equal(Math.max(...M),152)
const occurrences=Array(154).fill(0)
for(const x of M)for(const y of M)if(y<x){
  occurrences[x-y]++
  assert(!M.includes(2*x-y))
}
const score=occurrences.filter(Boolean).length
assert.equal(score,133)
const doubled=new Set()
for(const x of A)for(const y of A)if(y<x)doubled.add(x-y)
assert.equal(doubled.size,15)
for(let d=1;d<154;d++){
  if(d===133)assert.equal(occurrences[d],6)
  else if(doubled.has(d))assert.equal(occurrences[d],2)
  else assert(occurrences[d]<=1)
}
console.log('marks',M.join(','))
console.log('span',M.at(-1),'score',score,'nonzero residues of ordered differences',modular.size)
console.log('missing through 153',occurrences.flatMap((count,d)=>d&&!count?[d]:[]).join(','))
console.log('doubled',Array.from(doubled).sort((a,b)=>a-b).join(','),'sixfold 133, no three marks in arithmetic progression')
module.exports=M
