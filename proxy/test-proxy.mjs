import worker, { SyncSlot } from './proxy-worker.js';
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
const env={UPSTREAM_KEY:'REAL',ACCESS_CODES:'abc,def',ALLOWED_ORIGINS:'https://me.github.io',ALLOWED_MODELS:'gpt-4o-mini',MAX_TOKENS:'1000',RATE_PER_MIN:'8'};
let seen;globalThis.fetch=async(u,o)=>{seen={u,o};return new Response('{"choices":[{"message":{"content":"hi"}}]}',{status:200})};
const call=(o={})=>worker.fetch(new Request('https://p.dev/v1/chat/completions',{method:o.method||'POST',headers:{Origin:o.origin??'https://me.github.io','Content-Type':'application/json',...(o.auth===null?{}:{Authorization:'Bearer '+(o.auth||'abc')})},body:o.method==='OPTIONS'?undefined:(o.body??JSON.stringify({model:'gpt-4o-mini',messages:[]}))}),env);
let r=await call();ok(r.status===200&&seen.o.headers.Authorization==='Bearer REAL'&&seen.u==='https://api.openai.com/v1/chat/completions','valid code forwards with real key');
ok(JSON.parse(seen.o.body).max_tokens===1000,'max_tokens injected/capped');
ok(r.headers.get('access-control-allow-origin')==='https://me.github.io','CORS echoes allowed origin');
r=await call({auth:'nope'});ok(r.status===401,'bad code 401');
r=await call({auth:null});ok(r.status===401,'missing code 401');
r=await call({origin:'https://evil.com'});ok(r.status===403,'foreign origin 403');
r=await call({method:'OPTIONS'});ok(r.status===204,'preflight ok');
r=await call({method:'OPTIONS',origin:'https://evil.com'});ok(r.status===403,'preflight foreign origin refused');
r=await call({body:JSON.stringify({model:'gpt-5-pro',messages:[]})});ok(r.status===400,'model not on whitelist refused');
r=await call({body:'x'.repeat(70000)});ok(r.status===413,'oversized body refused');
r=await call({body:'{bad'});ok(r.status===400,'bad json refused');
r=await call({body:JSON.stringify({model:'gpt-4o-mini',max_tokens:99999,stream:true})});ok(JSON.parse(seen.o.body).max_tokens===1000&&!('stream' in JSON.parse(seen.o.body)),'token cap enforced, stream removed');
for(let i=0;i<9;i++)r=await call({auth:'def'});ok(r.status===429,'rate limit per code');
r=await worker.fetch(new Request('https://p.dev/other',{method:'POST',headers:{Origin:'https://me.github.io'}}),env);ok(r.status===404,'other paths 404');
console.log(fails?'PROXY FAILS '+fails:'PROXY OK');

// ---- sync routes
{
  let f2=0;const ok2=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)f2++};
  const kv=new Map(),SYNC={get:async(k,t)=>kv.has(k)?JSON.parse(kv.get(k)):null,put:async(k,v)=>{kv.set(k,v)}};
  const e2={ACCESS_CODES:'abc,def',ALLOWED_ORIGINS:'https://me.github.io',SYNC,RATE_PER_MIN:'100'};  // note: no UPSTREAM_KEY needed for sync
  const blob={format:'cert-terminal-backup',enc:'aes-gcm-pbkdf2',ct:'xx'};
  const S=(m,o={})=>worker.fetch(new Request('https://p.dev/v1/sync',{method:m,headers:{Origin:'https://me.github.io','Content-Type':'application/json',Authorization:'Bearer '+(o.auth||'abc')},body:m==='GET'?undefined:(o.body??JSON.stringify({expectRev:0,blob}))}),o.env||e2);
  let r=await S('GET');ok2(r.status===404,'sync: empty slot 404');
  r=await S('PUT');let j=await r.json();ok2(r.status===200&&j.rev===1,'sync: first upload rev 1');
  r=await S('GET');j=await r.json();ok2(r.status===200&&j.rev===1&&j.blob.ct==='xx','sync: download returns stored blob');
  r=await S('PUT');ok2(r.status===409,'sync: stale expectRev rejected (409)');
  r=await S('PUT',{body:JSON.stringify({expectRev:1,blob})});j=await r.json();ok2(r.status===200&&j.rev===2,'sync: update with correct rev -> rev 2');
  r=await S('GET',{auth:'def'});ok2(r.status===404,'sync: each access code has its own slot');
  r=await S('PUT',{auth:'def',body:JSON.stringify({expectRev:0,blob:{format:'cert-terminal-backup',enc:'none',data:{xp:1}}})});ok2(r.status===400,'sync: plaintext backups refused');
  r=await S('PUT',{body:'{bad'});ok2(r.status===400,'sync: bad json refused');
  r=await S('PUT',{auth:'def',env:{...e2,SYNC_MAX_BYTES:'50'},body:JSON.stringify({expectRev:0,blob})});ok2(r.status===413,'sync: size cap');
  r=await S('GET',{auth:'nope'});ok2(r.status===401,'sync: bad access code 401');
  r=await S('GET',{env:{...e2,SYNC:undefined}});ok2(r.status===501,'sync: no KV bound -> 501 with clear message');
  r=await worker.fetch(new Request('https://p.dev/v1/sync',{method:'GET',headers:{Origin:'https://evil.com',Authorization:'Bearer abc'}}),e2);ok2(r.status===403,'sync: foreign origin refused');
  console.log(f2?'SYNC PROXY FAILS '+f2:'SYNC PROXY OK');
}

// ---- sync routes on the Durable Object path (in-memory stand-in with artificial latency so interleaving would show up)
{
  let f3=0;const ok3=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)f3++};
  const lag=()=>new Promise(r=>setTimeout(r,Math.random()*5));
  const mkStorage=()=>{const m=new Map();return{
    async get(k){await lag();return m.has(k)?structuredClone(m.get(k)):undefined},
    async put(o){await lag();for(const [k,v] of Object.entries(o))m.set(k,structuredClone(v))},
    async delete(ks){await lag();for(const k of ks)m.delete(k)},
    async list({prefix}){await lag();return new Map([...m].filter(([k])=>k.startsWith(prefix)).sort(([a],[b])=>a<b?-1:1).map(([k,v])=>[k,structuredClone(v)]))},_m:m}};
  const slots=new Map();
  const SYNC_DO={idFromName:n=>n,get:id=>{if(!slots.has(id))slots.set(id,new SyncSlot({storage:mkStorage()}));const sl=slots.get(id);return{fetch:(u,o)=>sl.fetch(new Request(u,o))}}};
  const kv=new Map(),SYNC={get:async(k)=>kv.has(k)?JSON.parse(kv.get(k)):null,put:async(k,v)=>{kv.set(k,v)}};
  const e={ACCESS_CODES:'abc,def',ALLOWED_ORIGINS:'https://me.github.io',SYNC_DO,SYNC,RATE_PER_MIN:'1000',SYNC_KEEP:'3'};
  const B=ct=>({format:'cert-terminal-backup',enc:'aes-gcm-pbkdf2',ct});
  const S=(m,o={})=>worker.fetch(new Request('https://p.dev/v1/sync'+(o.q||''),{method:m,headers:{Origin:'https://me.github.io','Content-Type':'application/json',Authorization:'Bearer '+(o.auth||'abc')},body:m==='GET'?undefined:JSON.stringify({expectRev:o.rev??0,blob:o.blob||B('x')})}),o.env||e);
  let r=await S('GET');ok3(r.status===404,'DO: empty slot 404');
  // two devices race with the same expectRev: exactly one wins
  const rs=await Promise.all([S('PUT',{blob:B('A')}),S('PUT',{blob:B('B')}),S('PUT',{blob:B('C')})]);
  const st=rs.map(x=>x.status).sort();ok3(st.join()==='200,409,409','DO: 3 concurrent writes with the same expectRev -> 1 success, 2 conflicts ('+st+')');
  r=await S('GET');let j=await r.json();ok3(j.rev===1&&['A','B','C'].includes(j.blob.ct),'DO: the winner is what is stored');
  const win=j.blob.ct;
  r=await S('PUT',{rev:0,blob:B('STALE')});ok3(r.status===409,'DO: a stale client cannot overwrite a newer revision');
  r=await S('GET');j=await r.json();ok3(j.blob.ct===win,'DO: stale write left the stored copy intact');
  // chained writers: each retries after a 409 using the revision returned; no write is lost
  const writer=async n=>{for(let i=0;i<4;i++){for(;;){const g=await(await S('GET')).json();const p=await S('PUT',{rev:g.rev,blob:B(n+i)});if(p.status===200)break}}};
  await Promise.all([writer('x'),writer('y'),writer('z')]);
  r=await S('GET');j=await r.json();ok3(j.rev===13,'DO: 12 contended writes + 1 initial = rev 13, none lost (rev '+j.rev+')');
  // retention
  r=await S('GET',{q:'?versions=1'});j=await r.json();ok3(j.versions.length===3&&j.versions.map(v=>v.rev).join()==='11,12,13'&&j.current===13,'DO: only the newest 3 versions are kept');
  r=await S('GET',{q:'?rev=12'});j=await r.json();ok3(r.status===200&&j.rev===12&&j.blob.enc==='aes-gcm-pbkdf2','DO: an older version can be fetched (ciphertext only)');
  r=await S('GET',{q:'?rev=2'});ok3(r.status===404,'DO: pruned version is gone');
  ok3(!JSON.stringify(j).includes('"data"'),'DO: version payload carries only the encrypted envelope');
  // isolation, validation, auth
  r=await S('GET',{auth:'def'});ok3(r.status===404,'DO: each access code has its own object');
  r=await S('PUT',{auth:'def',blob:{format:'cert-terminal-backup',enc:'none',data:{xp:1}}});ok3(r.status===400,'DO: plaintext refused');
  r=await S('GET',{auth:'nope'});ok3(r.status===401,'DO: bad code 401');
  // big blob stored in pieces and read back whole
  const big=B('q'.repeat(2500000));r=await S('PUT',{auth:'def',blob:big});j=await r.json();ok3(r.status===200,'DO: 2.5 MB blob accepted');
  r=await S('GET',{auth:'def'});j=await r.json();ok3(j.blob.ct.length===2500000,'DO: multi-piece blob reads back intact');
  // migration from the KV slot: the first request adopts it, KV is left untouched for rollback
  const key='u:'+[...new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode('abc')))].map(b=>b.toString(16).padStart(2,'0')).join('');
  const e3={...e,SYNC_DO:{idFromName:n=>n,get:()=>{const sl=new SyncSlot({storage:mkStorage()});return{fetch:(u,o)=>sl.fetch(new Request(u,o))}}}};
  // new object per call would lose state; keep one instead
  const one=new SyncSlot({storage:mkStorage()});e3.SYNC_DO={idFromName:n=>n,get:()=>({fetch:(u,o)=>one.fetch(new Request(u,o))})};
  kv.set(key,JSON.stringify({rev:7,updatedAt:'2026-01-01T00:00:00Z',blob:B('LEGACY')}));
  r=await S('GET',{env:e3});j=await r.json();ok3(r.status===200&&j.rev===7&&j.blob.ct==='LEGACY','migration: existing KV backup is served through the DO');
  r=await S('PUT',{env:e3,rev:7,blob:B('NEW')});j=await r.json();ok3(r.status===200&&j.rev===8,'migration: next write continues from the legacy revision');
  r=await S('GET',{env:e3,q:'?rev=7'});j=await r.json();ok3(j.blob.ct==='LEGACY','migration: the legacy copy stays recoverable as a version');
  ok3(JSON.parse(kv.get(key)).rev===7,'migration: KV record is not modified');
  // only SYNC (KV) still works as before
  r=await S('GET',{env:{...e,SYNC_DO:undefined}});ok3(r.status===200,'no DO bound: KV path still works');
  r=await S('GET',{env:{...e,SYNC_DO:undefined,SYNC:undefined}});ok3(r.status===501,'neither bound: 501');
  console.log(f3?'DO SYNC FAILS '+f3:'DO SYNC OK');
  if(f3||fails)process.exit(1);
}
