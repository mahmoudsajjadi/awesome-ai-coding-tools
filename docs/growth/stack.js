'use strict';
// Only claims backed by the evidence registry qualify as documented local compatibility.
function findMatches(tools, evidence, prefs) {
  const index = new Map(evidence.map(e => [e.name+'\n'+e.catalog_url, e]));
  const categories = {terminal:'Terminal & CLI Pair Programmers',extension:'1-Click Editor Extensions',ide:'Standalone Agentic IDEs'};
  return tools.flatMap(t => {
    const e = index.get(t.name+'\n'+t.url);
    if (t.maintenance_status === 'inactive') return [];
    if (prefs.interface !== 'any' && (e ? e.interface !== prefs.interface : t.category !== categories[prefs.interface])) return [];
    if (prefs.local === 'required' && e?.local_models === false) return [];
    if (prefs.price === 'free' && t.pricing === 'paid') return [];
    if (prefs.license === 'oss' && t.open_source === false) return [];
    const reasons = [];
    const unknown = [];
    if (e) reasons.push('Documented interface: '+e.interface); else unknown.push('Interface inferred only from catalog category; confirm.');
    if (prefs.local === 'required') {if(e?.local_models === true) reasons.push('Local model provider documented: '+e.provider); else unknown.push('Local model compatibility not established.');}
    if (prefs.price === 'free') {if(t.pricing==='free') reasons.push('Catalog labels client/tool free; inference cost not established.');else unknown.push('Free client not established.');}
    if (prefs.license === 'oss') {if(t.open_source===true) reasons.push('Catalog open-source label; review exact license.');else unknown.push('Open-source status not established.');}
    if(t.maintenance_status==='unknown') unknown.push('Maintenance status unknown.');
    return [{tool:t,evidence:e,reasons,unknown,documented:!!e && (prefs.local!=='required'||e.local_models===true)}];
  }).sort((a,b)=>Number(b.documented)-Number(a.documented)||a.unknown.length-b.unknown.length||a.tool.name.localeCompare(b.tool.name));
}
if(typeof module!=='undefined')module.exports={findMatches};
if(typeof document!=='undefined'){
const $=id=>document.getElementById(id), form=$('stack-form');
const params=new URLSearchParams(location.search);
for(const el of form.elements){if(el.tagName==='SELECT'&&[...el.options].some(o=>o.value===params.get(el.name)))el.value=params.get(el.name);}
const node=(tag,text)=>{const n=document.createElement(tag);if(text!==undefined)n.textContent=text;return n;};
const link=(url,text)=>{const n=node('a',text);try{const u=new URL(url);if(u.protocol==='https:'&&!u.username&&!u.password)n.href=u.href;}catch{}return n;};
let tools=[],evidence=[], ready=false, latest=[];
const prefs=()=>Object.fromEntries(new FormData(form));
function render(){if(!ready)return;const p=prefs();latest=findMatches(tools,evidence,p);const root=$('results');root.replaceChildren();const documented=latest.filter(r=>r.documented), unknown=latest.filter(r=>!r.documented);$('summary').textContent=`${documented.length} documentation-backed candidates · ${unknown.length} catalog leads requiring review. Not a performance ranking.`;
$('hardware').textContent=p.local==='required'?(p.memory==='0'?'No dedicated GPU selected. Investigate CPU or unified memory; performance varies.':'Use the memory calculator with exact model architecture and available '+p.memory+' GiB. No model fit is guaranteed.'):'Cloud inference may not require dedicated GPU memory.';
$('experience-note').textContent=p.experience==='beginner'?'Start with one tool, a disposable project and its official setup guide.':'Review permissions, model-provider configuration and repeatable test tasks.';
for(const [title,items] of [['Documented candidates',documented],['Unverified catalog leads',unknown]]){const section=node('section');section.append(node('h2',title));if(!items.length)section.append(node('p','No matching entries. Try a different preference or contribute documentation.'));for(const r of items.slice(0,20)){const card=node('article');card.className='panel stack-card';const h=node('h3');h.append(link(r.tool.url,r.tool.name));card.append(h,node('p',r.tool.category+' · catalog pricing: '+r.tool.pricing+' · '+r.tool.license));const ul=node('ul');for(const reason of r.reasons)ul.append(node('li',reason));for(const reason of r.unknown)ul.append(node('li',reason));card.append(ul);if(r.evidence){card.append(node('p',r.evidence.note+' Reviewed '+r.evidence.reviewed_on+'.'),link(r.evidence.source,'Read supporting documentation'));}else card.append(link(r.tool.source||r.tool.url,'Catalog source (not independent verification)'));section.append(card);}if(items.length>20)section.append(node('p',`Showing 20 of ${items.length}; narrow your preferences or open the full catalog.`));root.append(section);}}
form.addEventListener('change',render);form.addEventListener('submit',e=>{e.preventDefault();render();});
$('share-stack').addEventListener('click',async()=>{const url=new URL(location.href);for(const [k,v] of Object.entries(prefs()))url.searchParams.set(k,v);try{await navigator.clipboard.writeText(url.href);$('copy-status').textContent='Link copied.';}catch{$('copy-status').textContent=url.href;}});
$('export-stack').addEventListener('click',()=>{const p=prefs();const lines=['# AI coding stack shortlist',...Object.entries(p).map(([k,v])=>`- ${k}: ${v}`),'','## Documentation-backed candidates',...latest.filter(r=>r.documented).map(r=>`- ${r.tool.name}: ${r.reasons.join('; ')}. ${r.unknown.join(' ')} Source: ${r.evidence.source}`),'','## Unverified leads',...latest.filter(r=>!r.documented).map(r=>`- ${r.tool.name}: ${r.unknown.join(' ')}`),'','Not an independent benchmark, privacy guarantee or cost quote.'];const url=URL.createObjectURL(new Blob([lines.join('\n')],{type:'text/markdown'}));const a=node('a');a.href=url;a.download='ai-coding-shortlist.md';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);});
Promise.all(['../tools.json','evidence.json'].map(async p=>{const r=await fetch(p);if(!r.ok)throw Error(p+' HTTP '+r.status);return r.json();})).then(([catalog,registry])=>{if(!Array.isArray(catalog.tools)||!Array.isArray(registry.tools))throw Error('Invalid data');tools=catalog.tools;evidence=registry.tools;ready=true;render();$('export-stack').disabled=false;}).catch(e=>{$('summary').textContent='Unable to load catalog or evidence. Use the full catalog link.';console.error(e);});
}
