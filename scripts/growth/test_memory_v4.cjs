const test=require('node:test');const assert=require('node:assert/strict');const {estimateMemory,makeRows,queryFor}=require('../../docs/growth/v4/memory.js');const {estimate}=require('../../docs/growth/app.js');const x={memory:16,params:7,bits:4.5,layers:28,heads:4,dim:128,kv:2,batch:1,overhead:20};
test('matches V2 estimates at every context',()=>{for(const row of makeRows(x))assert.ok(Math.abs(row.gib-estimate({...x,context:row.context}).total)<1e-10);});
test('seven increasing context lengths',()=>{const a=makeRows(x);assert.equal(a.length,7);for(let i=1;i<a.length;i++)assert.ok(a[i].gib>a[i-1].gib);});
test('over budget correctly shown',()=>assert.ok(makeRows({...x,memory:1}).every(r=>!r.fit)));
test('share restores all parameters',()=>{const q=new URLSearchParams(queryFor(x,8192));assert.equal(q.get('context'),'8192');for(const [k,v] of Object.entries(x))assert.equal(q.get(k),String(v));});
