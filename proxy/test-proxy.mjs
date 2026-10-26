import worker from './proxy-worker.js';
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
const noOriginEnv={...env};delete noOriginEnv.ALLOWED_ORIGINS;
r=await worker.fetch(new Request('https://p.dev/v1/chat/completions',{method:'POST',headers:{Origin:'https://me.github.io',Authorization:'Bearer abc','Content-Type':'application/json'},body:JSON.stringify({model:'gpt-4o-mini',messages:[]})}),noOriginEnv);ok(r.status===403,'missing origin allowlist refused');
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
