// Independent verification using integer differences, with a computed prefix hash.
const assert=require('node:assert/strict')
const ruler=[0,2,7,15,16,19,42,66,72,94,104,115,133,135,140,148,149,152]
const L=ruler.at(-1),m=new Int32Array(154)
assert.equal(ruler.length,18)
for(let i=0;i<18;i++)for(let j=i+1;j<18;j++){
  const d=ruler[j]-ruler[i];assert(d>0&&d<=153);m[d]++
}
assert.equal(m.filter(x=>x>0).length,133)
function Mix(x){
  x=Math.imul(x^(x>>>16),0x7feb352d)
  x=Math.imul(x^(x>>>15),0x846ca68b)
  return (x^(x>>>16))>>>0
}
let rr=ruler.map(x=>L-x).reverse()
let orient=ruler.findIndex((v,i)=>v!==rr[i])
let loc=ruler[orient]>rr[orient]?ruler:rr
function Prefix(w){
  let p=0
  for(let i=0;i<=w;i++){
    if(loc.includes(i))p|=1<<(w-i)
    if(loc.includes(L-i))p|=1<<(16+w-i)
  }
  return p
}
const part=(Mix(Prefix(8))&15)|(Mix(Prefix(12))&65520)
if(process.argv.includes('--part'))console.log(part)
else {
  console.log('ruler',ruler.join(' '),'score',m.filter(x=>x>0).length)
  console.log('repetitions',Array.from(m,(n,i)=>n>1?i+'x'+n:'').filter(Boolean).join(', '))
  console.log('normalized',loc.join(' '),'partition',part,'of 65536, or',part%128,'of 128')
}
