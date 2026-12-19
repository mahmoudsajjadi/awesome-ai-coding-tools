const test=require('node:test');const assert=require('node:assert/strict');const {findMatches}=require('../../docs/growth/stack.js');
const t={name:'Example',url:'https://example.org',category:'Terminal & CLI Pair Programmers',pricing:'free',open_source:true,maintenance_status:'active'};
const e={name:t.name,catalog_url:t.url,interface:'terminal',local_models:true,provider:'Test'};const prefs={interface:'terminal',local:'required',price:'free',license:'any'};
test('evidence match',()=>assert.equal(findMatches([t],[e],prefs)[0].documented,true));
test('unknown remains a lead',()=>assert.equal(findMatches([t],[],prefs)[0].documented,false));
test('exact identity required',()=>assert.equal(findMatches([t],[{...e,catalog_url:'https://wrong.org'}],prefs)[0].documented,false));
test('negative local excludes',()=>assert.equal(findMatches([t],[{...e,local_models:false}],prefs).length,0));
test('paid excluded for free client',()=>assert.equal(findMatches([{...t,pricing:'paid'}],[e],prefs).length,0));
test('inactive excluded',()=>assert.equal(findMatches([{...t,maintenance_status:'inactive'}],[e],prefs).length,0));
