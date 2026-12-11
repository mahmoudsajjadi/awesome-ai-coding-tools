const {test}=require('node:test');
const assert=require('node:assert/strict');
const {estimate,estimateCost}=require('../../docs/growth/app.js');
const base={params:7,bits:4.5,layers:28,heads:4,dim:128,kv:2,context:4096,batch:1,overhead:20};
test('memory estimate matches independently calculated default',()=>{const r=estimate(base);assert.ok(Math.abs(r.total-4.662999165058136)<0.000001);});
test('doubling context doubles KV cache only',()=>{const a=estimate(base),b=estimate({...base,context:8192});assert.equal(b.cache,2*a.cache);assert.equal(b.weights,a.weights);});
test('zero overhead is supported',()=>{const a=estimate({...base,overhead:0});assert.equal(a.extra,0);assert.equal(a.total,a.weights+a.cache);});
test('cost estimate separates electricity and hardware',()=>{const r=estimateCost({subscription:20,inputTokens:10,inputPrice:3,outputTokens:2,outputPrice:15,watts:200,hours:80,electricity:.15,hardware:1000,months:36});assert.equal(r.api,60);assert.equal(r.electricity,2.4);assert.ok(Math.abs(r.local-30.1777777778)<1e-8);});
