'use strict';
/* ============ QUESTION PACKS ============ */
function parseCSV(t){
  const rows=[];let row=[],f='',q=false;t=String(t).replace(/^﻿/,'');
  for(let i=0;i<t.length;i++){
    const c=t[i];
    if(q){if(c==='"'){if(t[i+1]==='"'){f+='"';i++}else q=false}else f+=c}
    else if(c==='"')q=true;
    else if(c===','){row.push(f);f=''}
    else if(c==='\n'||c==='\r'){if(c==='\r'&&t[i+1]==='\n')i++;row.push(f);f='';if(row.some(x=>x.trim()))rows.push(row);row=[]}
    else f+=c;
  }
  row.push(f);if(row.some(x=>x.trim()))rows.push(row);
  return rows;
}
function resolveDomain(dom,track){
  const k=String(dom||'').trim().toLowerCase();if(!k)return null;
  const hits=DOMAINS.filter(d=>(!track||d.cert===track)&&(d.short.toLowerCase()===k||d.id.toLowerCase()===k||d.title.toLowerCase()===k));
  return hits.length===1?hits[0]:null;
}
function packMcq(r,track0,seen){
  const track=String(r.track||track0||'').trim();
  if(track&&!TRACK_META[track])throw new Error('unknown track "'+track+'"');
  const d=resolveDomain(r.domain,track);
  if(!d)throw new Error('unknown domain "'+(r.domain||'')+'" (valid: '+DOMAINS.filter(x=>!track||x.cert===track).map(x=>x.short).join(', ')+')');
  const q=String(r.question||'').trim();if(q.length<10||q.length>900)throw new Error('question must be 10-900 characters');
  const o=(Array.isArray(r.options)?r.options:[]).map(x=>String(x??'').trim());
  const mx=Array.isArray(r.correctIndexes)?[...new Set(r.correctIndexes)].sort((x,y)=>x-y):null;
  if(mx){if(o.length<5||o.length>6||o.some(x=>!x||x.length>300)||mx.length<2||mx.length>3||mx.some(i=>!Number.isInteger(i)||i<0||i>=o.length))throw new Error('multi-select needs 5-6 non-empty options and 2-3 correct answers')}
  else if(o.length!==4||o.some(x=>!x||x.length>300))throw new Error('needs exactly 4 non-empty options (max 300 characters each)');
  if(new Set(o.map(x=>x.toLowerCase())).size!==o.length)throw new Error('the options must be different');
  let a=mx?mx[0]:r.correctIndex;
  if(a===undefined&&r.correct!==undefined){const c=String(r.correct).trim().toUpperCase();a='ABCD'.includes(c)&&c.length===1?'ABCD'.indexOf(c):(/^[1-4]$/.test(c)?+c-1:-1)}
  if(!mx&&(!Number.isInteger(a)||a<0||a>3))throw new Error('correct answer must be A, B, C or D');
  const why=String(r.explanation||'').trim();if(!why)throw new Error('explanation is required');if(why.length>800)throw new Error('explanation is over 800 characters');
  const id=bankId(q)+'|'+bankId(o.join('\u0001'));if(seen.has(id))throw new Error('duplicate of an existing question');seen.add(id);
  const wr=Array.isArray(r.wrong)?r.wrong:[];
  const ob=/^\d{1,2}\.\d{1,2}$/.test(String(r.objective||'').trim())?String(r.objective).trim():'',rf=/^https:\/\/[^\s"'<>]{4,200}$/.test(String(r.ref||'').trim())?String(r.ref).trim():'';
  const out={d:d.short,q,o,a,why,w:o.map((_,i)=>(mx?mx.includes(i):i===a)?'':String(wr[i]||'').slice(0,400))};
  if(mx)out.ax=mx;
  if(ob)out.ob=ob;if(rf)out.rf=rf;
  return out;
}
// text -> {name, reviewed, mcq:[], pbq:[], errors:[{row,msg}]}
function packParse(text,fname,existingQ,maxQ){
  const out={name:String(fname||'Pack').replace(/\.[a-z0-9]+$/i,'').slice(0,60),reviewed:false,mcq:[],pbq:[],errors:[]};
  const seen=new Set([...MCQ_BANK.map(m=>bankId(m.q)+'|'+bankId((m.o||[]).join('\u0001'))),...(existingQ||[])]);
  const seenP=new Set(PBQ_BANK.map(p=>p.title));
  const t=String(text||'').trim();
  if(!t)throw new Error('the file is empty');
  let items=[],track0='';
  if(t[0]==='{'||t[0]==='['){
    let j;try{j=JSON.parse(t)}catch(e){throw new Error('invalid JSON ('+e.message+')')}
    const list=Array.isArray(j)?j:j.questions;
    if(!Array.isArray(list))throw new Error('expected a "questions" array');
    if(!Array.isArray(j)){if(j.name)out.name=String(j.name).slice(0,60);out.reviewed=j.reviewed===true;track0=j.track||''}
    items=list;
  }else{
    const rows=parseCSV(t);if(rows.length<2)throw new Error('CSV needs a header row and at least one question');
    const norm=h=>String(h).toLowerCase().replace(/[^a-z0-9]/g,''),H=rows[0].map(norm);
    const col=(...names)=>H.findIndex(h=>names.includes(h));
    const ix={track:col('track','cert'),domain:col('domain'),question:col('question','q'),a:col('a','optiona','option1'),b:col('b','optionb','option2'),c:col('c','optionc','option3'),d:col('d','optiond','option4'),correct:col('correct','answer','correctanswer'),expl:col('explanation','why','rationale')};
    const miss=['domain','question','a','b','c','d','correct','expl'].filter(k=>ix[k]<0);
    if(miss.length)throw new Error('CSV is missing column(s): '+miss.join(', ')+'. Expected: track,domain,question,a,b,c,d,correct,explanation');
    items=rows.slice(1).map(r=>({type:'mcq',track:ix.track>=0?r[ix.track]:'',domain:r[ix.domain],question:r[ix.question],options:[r[ix.a],r[ix.b],r[ix.c],r[ix.d]],correct:r[ix.correct],explanation:r[ix.expl]}));
  }
  const LIM=maxQ||2000;if(items.length>LIM)throw new Error('too many questions in one pack (max '+LIM+')');
  items.forEach((it,n)=>{
    const row=n+1;
    try{
      if(!it||typeof it!=='object')throw new Error('not an object');
      const type=String(it.type||'mcq').toLowerCase();
      if(type==='mcq')out.mcq.push(packMcq(it,track0,seen));
      else{
        const track=String(it.track||track0||'').trim(),d=resolveDomain(it.domain,track);
        if(!d)throw new Error('unknown domain "'+(it.domain||'')+'"');
        const p=validatePbq({...it,kind:type==='pbq'?it.kind:type,domain:d.short});
        if(seenP.has(p.title))throw new Error('duplicate title "'+p.title+'"');seenP.add(p.title);
        out.pbq.push(p);
      }
    }catch(e){out.errors.push({row,msg:e.message})}
  });
  return out;
}
function packExample(){
  return{format:'cert-terminal-pack',version:1,name:'Example pack',reviewed:false,track:'Security+',questions:[
    {type:'mcq',domain:'Threats',question:'A user receives an email that appears to come from the CEO asking for an urgent gift-card purchase. Which attack is this?',options:['Business email compromise','Watering hole','Rootkit','Credential stuffing'],correctIndex:0,explanation:'Impersonating an executive by email to trick staff into paying money is business email compromise, a form of phishing.',wrong:['','The attacker compromises a site the victim visits, not an email.','A rootkit hides malware on a host.','Credential stuffing replays leaked passwords against logins.']},
    {type:'match',domain:'Concepts',title:'CIA triad',scenario:'Match each property to the control that protects it.',items:['Confidentiality','Integrity','Availability'],choices:['Encryption','Hashing','Redundant power and failover'],answer:[0,1,2],why:'Encryption hides data, hashes detect change, redundancy keeps services up.'},
    {type:'order',domain:'Operations',title:'Patch rollout',scenario:'Order a safe patch rollout.',items:['Test the patch in a lab','Back up affected systems','Deploy to a pilot group','Deploy to everyone'],why:'Test first, keep a way back, pilot, then roll out widely.'},
  ]};
}

/* ============ EXAM VERSIONS & CONTENT FILES ============ */
const SEC_VERS={V8:{code:'SY0-801',w:[16,24,19,27,14],t2:'Threats, Vulnerabilities & Attacks'},V7:{code:'SY0-701',w:[12,22,18,28,20],t2:'Threats, Vulnerabilities & Mitigations'}};
function secCode(){return(SEC_VERS[(typeof app!=='undefined'&&app.state&&app.state.secVer)||'V8']||SEC_VERS.V8).code}
function applySecVer(v){
  const sv=SEC_VERS[v]||SEC_VERS.V8;
  ['S1','S2','S3','S4','S5'].forEach((id,i)=>{const d=DOMAINS.find(x=>x.id===id);if(d){d.w=sv.w[i];if(id==='S2')d.title=sv.t2}});
  const t='CompTIA Security+ '+sv.code;TRACK_META['Security+'].full=t;TRACK_META['Security+'].yt=t;CERT_FULL['Security+']=t;
}

/* ============ BACKUP, SYNC & OFFLINE (helpers) ============ */
const PY_CACHE='pyodide-cdn-v1';
const b64=u8=>{let s='';for(let i=0;i<u8.length;i+=0x8000)s+=String.fromCharCode.apply(null,u8.subarray(i,i+0x8000));return btoa(s)};
const unb64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
const canon=v=>Array.isArray(v)?'['+v.map(canon).join(',')+']':(v&&typeof v==='object')?'{'+Object.keys(v).sort().map(k=>JSON.stringify(k)+':'+canon(v[k])).join(',')+'}':(JSON.stringify(v)??'null');
async function streamBytes(bytes,Ctor,fmt){
  const s=new Blob([bytes]).stream().pipeThrough(new Ctor(fmt));
  return new Uint8Array(await new Response(s).arrayBuffer());
}
async function encryptJSON(obj,pass){
  if(!(typeof crypto!=='undefined'&&crypto.subtle))throw new Error('Encryption needs a secure page (https:// or localhost).');
  const enc=new TextEncoder(),salt=crypto.getRandomValues(new Uint8Array(16)),iv=crypto.getRandomValues(new Uint8Array(12));
  let raw=enc.encode(JSON.stringify(obj)),gz=false;
  if(typeof CompressionStream!=='undefined'){try{raw=await streamBytes(raw,CompressionStream,'gzip');gz=true}catch(e){}}
  const km=await crypto.subtle.importKey('raw',enc.encode(pass),'PBKDF2',false,['deriveKey']);
  const key=await crypto.subtle.deriveKey({name:'PBKDF2',salt,iterations:250000,hash:'SHA-256'},km,{name:'AES-GCM',length:256},false,['encrypt']);
  const ct=new Uint8Array(await crypto.subtle.encrypt({name:'AES-GCM',iv},key,raw));
  return{format:'cert-terminal-backup',v:1,enc:'aes-gcm-pbkdf2',iter:250000,gz,salt:b64(salt),iv:b64(iv),ct:b64(ct),at:new Date().toISOString()};
}
async function decryptEnvelope(env,pass){
  if(!env||env.format!=='cert-terminal-backup')throw new Error('This is not a CERT//TERMINAL backup.');
  if(env.enc==='none'){if(!env.data)throw new Error('The backup is empty.');return env.data}
  if(env.enc!=='aes-gcm-pbkdf2')throw new Error('Unknown backup encryption.');
  if(!pass)throw new Error('This backup is encrypted. Enter its passphrase.');
  if(!(typeof crypto!=='undefined'&&crypto.subtle))throw new Error('Decryption needs a secure page (https:// or localhost).');
  let raw;
  try{
    const km=await crypto.subtle.importKey('raw',new TextEncoder().encode(pass),'PBKDF2',false,['deriveKey']);
    const key=await crypto.subtle.deriveKey({name:'PBKDF2',salt:unb64(env.salt),iterations:Math.min(2000000,+env.iter||250000),hash:'SHA-256'},km,{name:'AES-GCM',length:256},false,['decrypt']);
    raw=new Uint8Array(await crypto.subtle.decrypt({name:'AES-GCM',iv:unb64(env.iv)},key,unb64(env.ct)));
  }catch(e){throw new Error('Wrong passphrase, or the data is damaged.')}
  if(env.gz){if(typeof DecompressionStream==='undefined')throw new Error('This browser cannot unpack the backup (needs a newer browser).');raw=await streamBytes(raw,DecompressionStream,'gzip')}
  try{return JSON.parse(new TextDecoder().decode(raw))}catch(e){throw new Error('The backup decrypted but is not valid data.')}
}
// accepts new backups and the older plain "Export JSON" files
async function openBackupText(text,pass){
  let j;try{j=JSON.parse(text)}catch(e){throw new Error('The file is not valid JSON.')}
  const p=j&&j.format==='cert-terminal-backup'?await decryptEnvelope(j,pass):j;
  if(!p||typeof p.v!=='number'||typeof p.xp!=='number'||p.v<3)throw new Error('This file is not a CERT//TERMINAL save.');
  return p;
}
function syncHttpErr(r){
  const m=r.json&&r.json.error&&r.json.error.message;
  if(r.status===401||r.status===403)return 'The server rejected your access code or origin.';
  if(r.status===501)return 'The server has no sync storage yet (add a KV namespace named SYNC, see proxy/README.md).';
  if(r.status===413)return 'Your data is too large to sync (limit about 5 MB). Remove question packs or export your AI cache and clear it.';
  if(r.status===429)return 'Too many requests. Wait a minute.';
  return 'Server error ('+r.status+')'+(m?': '+m:'');
}
const idb=(mode,fn)=>new Promise((res,rej)=>{
  const r=indexedDB.open('certTerminal',1);
  r.onupgradeneeded=()=>r.result.createObjectStore('kv');
  r.onsuccess=()=>{const db=r.result,tx=db.transaction('kv',mode),q=fn(tx.objectStore('kv'));tx.oncomplete=()=>{res(q&&q.result);db.close()};tx.onerror=()=>{rej(tx.error);db.close()}};
  r.onerror=()=>rej(r.error);
});
const idbGet=k=>idb('readonly',s=>s.get(k)),idbSet=(k,v)=>idb('readwrite',s=>s.put(v,k)),idbDel=k=>idb('readwrite',s=>s.delete(k));

async function pyCacheInfo(){
  try{
    if(typeof caches==='undefined')return{ok:false};
    const c=await caches.open(PY_CACHE),keys=await c.keys(),need=['pyodide.js','pyodide.asm.js','pyodide.asm.wasm','python_stdlib.zip'];
    if(!need.every(n=>keys.some(k=>k.url===PY_URL+n)))return{ok:false};
    let bytes=0;
    for(const k of keys){const r=await c.match(k),len=+(r.headers.get('content-length')||0);bytes+=len||(await r.clone().blob()).size}
    return{ok:true,mb:Math.max(1,Math.round(bytes/1048576))};
  }catch(e){return{ok:false}}
}
function pwaInit(a){
  a.pwa={prompt:null,had:false};
  if(!('serviceWorker' in navigator)||!/^https?:$/.test(location.protocol))return;
  a.pwa.had=!!navigator.serviceWorker.controller;
  const l=document.createElement('link');l.rel='manifest';l.href='manifest.webmanifest';document.head.appendChild(l);
  navigator.serviceWorker.register('sw.js').then(r=>{if(r.waiting)r.waiting.postMessage('skip');r.addEventListener('updatefound',()=>{const w=r.installing;if(w)w.addEventListener('statechange',()=>{if(w.state==='installed'&&navigator.serviceWorker.controller)toast('Update downloaded. It applies the next time you open the app.','c')})})}).catch(()=>{});
  navigator.serviceWorker.addEventListener('controllerchange',()=>{if(a.pwa.had)toast('App updated. Reload to use the new version.','c');a.pwa.had=true;a.renderOffline()});
  window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();a.pwa.prompt=e;a.renderOffline()});
  window.addEventListener('appinstalled',()=>{a.pwa.prompt=null;toast('Installed.','g');a.renderOffline()});
  window.addEventListener('offline',()=>toast('You are offline. Built-in questions, packs and Python still work; AI features need a connection.','amber'));
  window.addEventListener('online',()=>toast('Back online.','g'));
}

DRILL_MODES.push('pbq');
