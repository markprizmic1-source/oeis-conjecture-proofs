// Verify the completeness of one or more fresh-search logs. Run from their directory.
'use strict'
const fs = require('node:fs')
const assert = require('node:assert/strict')
const digests = new Map([
  ['Graph','008CE38210B22BEB0B19FEBBED79904DEE22AAFE2EBE0DEDB66840EE7615593D'],
  ['Shift','5973AD6237E4CB4B434B5745257FB13DE9C9EBB7466E468A436147E00EC2F09F'],
  ['Focus','0F07955586F4B3007E8747189702DC0E655D2C3FF61F7F20C78DCCAC0E0C12D1'],
  ['Focus16','3697ADA96F7CDEF5CEB433520A1F1F90262F1A17555E067BD2FF1AD278D9AE41']
])
const args = process.argv.slice(2)
let first=134,last=153
if (args[0]==='--range') {
  args.shift()
  first=Number(args.shift())
  last=Number(args.shift())
  assert(Number.isInteger(first) && Number.isInteger(last) && first>=134 && first<=last && last<=153)
}
const parts = l => l<149 ? 1 : l===149 ? 32 : 128
const jobs = new Set()
let visits=0
for(const name of args) {
  const lines=fs.readFileSync(name,'utf8').trimEnd().split(/\r?\n/)
  const header=/^engine=(\w+) sha256=([0-9A-F]{64})$/.exec(lines.shift())
  assert(header,name)
  assert.equal(header[2],digests.get(header[1]))
  let active=null, prev=0
  for(const line of lines) {
    const m=/^(\S+Z) N=18 K=134 L=(\d+) part=(\d+)\/(\d+) nodes=(\d+) (start|progress|EXCLUDED)$/.exec(line)
    assert(m,name+' '+line)
    const [,time,L,P,S,N,status]=m, l=+L, p=+P, s=+S, n=+N, id=l+'/'+p
    assert(Number.isFinite(Date.parse(time)) && l>=first && l<=last && s===parts(l) && p>=0 && p<s)
    assert(Number.isSafeInteger(n))
    if(status==='start') {
      assert(!jobs.has(id) && active===null && n===0)
      active=id
      prev=0
    } else {
      assert.equal(active,id)
      if(status==='progress') {
        assert.equal(n,prev+2**28)
        prev=n
      } else {
        assert(n>=prev && n<prev+2**28 && (l<=135 ? n===0 : n>0))
        jobs.add(id)
        visits+=n
        active=null
      }
    }
  }
  assert.equal(active,null)
}
for(let l=first;l<=last;l++) for(let p=0;p<parts(l);p++) assert(jobs.has(l+'/'+p),'Missing exclusion '+l+'/'+p)
assert(Number.isSafeInteger(visits))
console.log('Complete fresh exclusions of 134 distances, spans '+first+' through '+last+', jobs '+jobs.size+', visits '+visits)
