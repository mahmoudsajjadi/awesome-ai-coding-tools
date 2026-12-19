'use strict';
// Same dense-model estimate as the existing V2 calculator. Scenarios are not actual model architectures.
const contexts=[2048,4096,8192,16384,32768,65536,131072];
function estimateMemory(x,context){const g=2**30;return (x.params*1e9*x.bits/8/g+2*x.layers*x.heads*x.dim*x.kv*context*x.batch/g)*(1+x.overhead/100);}
function makeRows(x){return contexts.map(context=>({context,gib:estimateMemory(x,context),fit:estimateMemory(x,context)<=x.memory}));}
function queryFor(x,context){return new URLSearchParams({...x,context}).toString();}
if(typeof module!=='undefined')module.exports={estimateMemory,makeRows,queryFor,contexts};
if(typeof document!=='undefined'){
const form=document.getElementById('matrix-form'), tbody=document.getElementById('matrix-rows'),status=document.getElementById('matrix-status'), share=document.getElementById('matrix-share'), csv=document.getElementById('matrix-csv');
const keys=['memory','params','bits','layers','heads','dim','kv','batch','overhead'];
const params=new URLSearchParams(location.search);for(const key of keys){if(params.has(key)){const el=form.elements[key],old=el.value;el.value=params.get(key);if(!el.value||!el.checkValidity())el.value=old;}}
function read(){return Object.fromEntries(keys.map(k=>[k,Number(form.elements[k].value)]));}
function valid(){return form.checkValidity()&&keys.every(k=>form.elements[k].value!==''&&Number.isFinite(Number(form.elements[k].value)));}
function render(){if(!valid()){status.textContent='Enter valid parameters; estimates are hidden.';tbody.replaceChildren();share.disabled=csv.disabled=true;return;}const x=read(),rows=makeRows(x);tbody.replaceChildren();for(const r of rows){const tr=document.createElement('tr');const values=[`${r.context.toLocaleString()} tokens`,`${r.gib.toFixed(2)} GiB`,`${(x.memory-r.gib).toFixed(2)} GiB`,r.fit?'Fits on paper':'Over budget'];values.forEach((v,i)=>{const cell=document.createElement(i===0?'th':'td');if(i===0)cell.scope='row';if(i===3)cell.className=r.fit?'v4-fit':'v4-over';cell.textContent=v;tr.append(cell);});const td=document.createElement('td'),a=document.createElement('a');a.href='../../?'+queryFor(x,r.context)+'#calculator';a.textContent='Open estimate';td.append(a);tr.append(td);tbody.append(tr);}status.textContent=`${rows.filter(r=>r.fit).length} of ${rows.length} context scenarios fit on paper. Not a runtime guarantee.`;share.disabled=csv.disabled=false;}
form.addEventListener('input',render);form.addEventListener('submit',e=>e.preventDefault());share.addEventListener('click',async()=>{if(!valid())return;const u=new URL(location.href);for(const [k,v] of Object.entries(read()))u.searchParams.set(k,v);u.hash='matrix';try{await navigator.clipboard.writeText(u.href);status.textContent='Scenario link copied.';}catch{status.textContent=u.href;}});
csv.addEventListener('click',()=>{if(!valid())return;const x=read();const rows=makeRows(x);const text=['context_tokens,estimated_gib,available_gib,remaining_gib,fits_on_paper,'+keys.join(','),...rows.map(r=>[r.context,r.gib.toFixed(4),x.memory,(x.memory-r.gib).toFixed(4),r.fit,...keys.map(k=>x[k])].join(','))].join('\n');const u=URL.createObjectURL(new Blob([text],{type:'text/csv'}));const a=document.createElement('a');a.href=u;a.download='memory-scenarios.csv';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000);});render();
}
