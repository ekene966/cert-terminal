'use strict';
/* CERT//TERMINAL — backup, sync and offline helpers. Classic script: shares one global scope with the other js/*.js files (load order in index.html). */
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
  navigator.serviceWorker.register('sw.js').catch(()=>{});
  navigator.serviceWorker.addEventListener('controllerchange',()=>{if(a.pwa.had)toast('App updated. Reload to use the new version.','c');a.pwa.had=true;a.renderOffline()});
  window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();a.pwa.prompt=e;a.renderOffline()});
  window.addEventListener('appinstalled',()=>{a.pwa.prompt=null;toast('Installed.','g');a.renderOffline()});
  window.addEventListener('offline',()=>toast('You are offline. Built-in questions, packs and Python still work; AI features need a connection.','amber'));
  window.addEventListener('online',()=>toast('Back online.','g'));
}

DRILL_MODES.push('pbq');
