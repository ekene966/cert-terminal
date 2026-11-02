const fs=require('fs');const {JSDOM}=require('jsdom');
const nodeCrypto=require('crypto').webcrypto,{Blob:NBlob}=require('buffer');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
const mk=(seed)=>new Promise(res=>{
 const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){
  w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
  Object.defineProperty(w,'crypto',{value:nodeCrypto,configurable:true});
  w.TextEncoder=TextEncoder;w.TextDecoder=TextDecoder;w.CompressionStream=CompressionStream;w.DecompressionStream=DecompressionStream;w.Blob=NBlob;w.Response=Response;
  for(const k in (seed||{}))w.localStorage.setItem(k,seed[k]);
  w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
 setTimeout(()=>res(dom),400)});
const dump=w=>{const o={};for(let i=0;i<w.localStorage.length;i++){const k=w.localStorage.key(i);o[k]=w.localStorage.getItem(k)}return o};
const wait=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{
 const K='certTerminalState',SECRET='sk-secret-ABC123xyz',SECRET2='sk-NEW-KEY-987654';
 let d=await mk({[K+'.prev']:JSON.stringify({v:3,xp:9,apiKey:SECRET,provs:{openai:{key:SECRET}}}),[K+'.corrupt']:'{"apiKey":"'+SECRET+'"'});let w=d.window,a=w.eval('app'),D=w.document;
 a.state.seenWelcome=true;a.state.provider='openai';a.state.apiKey=SECRET;a.state.provs={openai:{key:SECRET,model:'gpt-4o-mini',base:''}};a.save();
 ok(w.localStorage.getItem(K).includes(SECRET),'baseline: without protection the key is stored in plain text (documented default)');
 a.showView('settings');a.fillSettings();
 D.getElementById('dsl-1').value='correct horse';D.getElementById('dsl-2').value='different';await a.dsLockKey();
 ok(!a.state.keyVault,'mismatched passphrases are refused');
 D.getElementById('dsl-1').value='short';D.getElementById('dsl-2').value='short';await a.dsLockKey();
 ok(!a.state.keyVault,'passphrases under 8 characters are refused');
 D.getElementById('dsl-1').value='correct horse battery';D.getElementById('dsl-2').value='correct horse battery';await a.dsLockKey();
 ok(!!a.state.keyVault&&a.keyLocked===false,'protecting the key succeeds and leaves it usable this session');
 const all=JSON.stringify(dump(w));
 ok(!all.includes(SECRET),'the key appears nowhere in storage after protection, including older recovery copies');
 ok(a.state.apiKey===SECRET,'the key stays available in memory for this session');
 // the helper text under the key field must describe the real storage state
 a.fillSettings();
 ok(/Stored encrypted/.test(D.getElementById('cfg-key-note').textContent)&&!/plain text/.test(D.getElementById('cfg-key-note').textContent),'key note says encrypted (not plain text) while protected');
 // reload
 let seed=dump(w);d=await mk(seed);w=d.window;a=w.eval('app');D=w.document;
 ok(a.keyLocked===true&&a.state.apiKey==='','after reload the key is locked and AI is off (offline mode)');
 ok(/AI key is locked/.test(D.getElementById('v-dash').textContent),'Dash shows an unlock prompt');
 D.getElementById('dsu-dash').value='wrong passphrase';await a.dsUnlock('dsu-dash');
 ok(a.keyLocked===true&&a.state.apiKey==='','wrong passphrase leaves it locked');
 D.getElementById('dsu-dash').value='correct horse battery';await a.dsUnlock('dsu-dash');
 ok(a.keyLocked===false&&a.state.apiKey===SECRET&&a.state.provs.openai.key===SECRET,'correct passphrase restores the key');
 // change key while unlocked: resealed, never plain
 a.state.apiKey=SECRET2;a.state.provs.openai.key=SECRET2;a.save();await wait(300);
 ok(!JSON.stringify(dump(w)).includes(SECRET2),'a new key is never written in plain text while protected');
 seed=dump(w);d=await mk(seed);w=d.window;a=w.eval('app');D=w.document;
 a.showView('settings');a.fillSettings();D.getElementById('dsu-set').value='correct horse battery';await a.dsUnlock('dsu-set');
 ok(a.state.apiKey===SECRET2,'after reload the NEW key is what unlocks');
 // exports and snapshots never carry the vault or key
 const snap=a.snapshot();ok(!('keyVault' in snap)&&!JSON.stringify(snap).includes(SECRET2),'sync/backup snapshot excludes the vault and the key');
 // state replacement keeps the vault
 a.applySnapshot(Object.assign({},snap));
 ok(!!a.state.keyVault,'restoring a backup keeps the key vault');
 // safety copies are stripped too
 a.dsStash('presync');ok(!w.localStorage.getItem(K+'.presync').includes(SECRET2),'recovery copies never contain the key');
 // remove protection
 w.confirm=()=>true;a.dsRemoveLock();ok(!a.state.keyVault&&w.localStorage.getItem(K).includes(SECRET2),'removing protection stores the key unencrypted again (as before)');
 a.fillSettings();ok(/plain text/.test(D.getElementById('cfg-key-note').textContent),'key note says plain text again after protection is removed');
 console.log(fails?'FAILED':'ALL PASS');process.exit(fails?1:0)})();
