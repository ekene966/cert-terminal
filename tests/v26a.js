// Restore a profile from the cloud on a new device: real proxy Worker code with an in-memory KV, two devices.
const {JSDOM,VirtualConsole}=require('jsdom');
const html=require('fs').readFileSync(''+process.env.CT_SINGLE+'/index.html','utf8');
const nodeCrypto=require('crypto').webcrypto,{Blob:NBlob}=require('buffer');
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
(async()=>{
 const worker=(await import(require('url').pathToFileURL(require('path').join(__dirname,'..','proxy','proxy-worker.js')).href)).default;
 const kv=new Map(),ENV={ACCESS_CODES:'abc,def,ghi',SYNC:{get:async k=>kv.has(k)?JSON.parse(kv.get(k)):null,put:async(k,v)=>{kv.set(k,v)}},RATE_PER_MIN:'1000'};
 const make=(ls={},ss={})=>new Promise(res=>{
  const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',virtualConsole:new VirtualConsole(),beforeParse(w){
   for(const k in ls)w.localStorage.setItem(k,ls[k]);for(const k in ss)w.sessionStorage.setItem(k,ss[k]);
   w.scrollTo=()=>{};w.HTMLCanvasElement.prototype.getContext=()=>null;
   Object.defineProperty(w,'crypto',{value:nodeCrypto,configurable:true});
   w.TextEncoder=TextEncoder;w.TextDecoder=TextDecoder;w.CompressionStream=CompressionStream;w.DecompressionStream=DecompressionStream;w.Blob=NBlob;w.Response=Response;
   w.confirm=()=>true;w.prompt=()=>'';
   w.fetch=async(u,o={})=>worker.fetch(new Request(u,{...o,headers:{Origin:'https://me.app',...(o.headers||{})}}),ENV)}});
  setTimeout(()=>res({w:dom.window,app:dom.window.eval('app'),d:dom.window.document}),400)});
 const fill=(X,o)=>{for(const [k,v] of Object.entries(o))X.d.getElementById(k).value=v};
 // ---- device A: has progress, uploads to the cloud under access code "abc"
 const A=await make();
 A.app.state.provs={proxy:{key:'abc',base:'https://p.dev/v1',model:'m'}};A.d.getElementById('sync-pass').value='correct horse battery';
 A.app.state.xp=100;A.app.state.streak=4;A.app.state.completed=2;A.app.state.log=[{d:'2026-10-24',m:'daily',p:80,x:50}];
 await A.app.syncNow();ok(A.app.state.sync&&A.app.state.sync.rev===1,'device A uploaded its progress');
 // ---- validation and every error, on a fresh device B (nothing changes on failure)
 const B=await make();
 const msg=()=>B.d.getElementById('pf-rs-msg').textContent;
 fill(B,{'pf-rs-url':'http://p.dev/v1','pf-rs-code':'abc','pf-rs-pass':'correct horse battery'});await B.app.pfRestore();ok(/https/.test(msg()),'a plain http:// URL is refused');
 fill(B,{'pf-rs-url':'https://p.dev/v1','pf-rs-code':'','pf-rs-pass':'x'});await B.app.pfRestore();ok(/access code/.test(msg()),'an empty access code is refused');
 fill(B,{'pf-rs-code':'abc','pf-rs-pass':''});await B.app.pfRestore();ok(/passphrase/.test(msg()),'an empty passphrase is refused');
 fill(B,{'pf-rs-code':'zzz','pf-rs-pass':'correct horse battery'});await B.app.pfRestore();ok(/did not accept that access code/.test(msg()),'a wrong access code is reported');
 fill(B,{'pf-rs-code':'def','pf-rs-pass':'correct horse battery'});await B.app.pfRestore();ok(/No cloud copy exists/.test(msg()),'a code with no stored copy says so');
 fill(B,{'pf-rs-code':'abc','pf-rs-pass':'wrong passphrase'});await B.app.pfRestore();ok(/does not open/.test(msg()),'a wrong passphrase is reported');
 ok(B.app.state.xp===0&&!(B.app.state.provs&&B.app.state.provs.proxy&&B.app.state.provs.proxy.key),'nothing was changed by any failed attempt');
 // ---- success on a brand-new device: restored into the empty profile, no extra profile
 fill(B,{'pf-rs-code':'abc','pf-rs-pass':'correct horse battery'});await B.app.pfRestore();
 ok(B.app.state.xp===100&&B.app.state.streak===4&&B.app.state.completed===2,'a brand-new device restores the cloud progress into its own profile');
 ok(B.app.state.provs.proxy.key==='abc'&&B.app.state.provs.proxy.base==='https://p.dev/v1'&&B.app.state.sync.rev===1,'the sync settings are saved with the profile');
 ok(!B.w.localStorage.getItem('certTerminalProfiles'),'no extra profile was created');
 ok(/Restored/.test(B.d.getElementById('pf-rs-msg').textContent),'the screen confirms the restore');
 // ---- a device that already has progress: restored into a NEW profile through a reload
 const C=await make();C.app.state.xp=7;C.app.state.completed=1;C.app.state.log=[{d:'2026-10-25',m:'daily',p:50,x:10}];C.app.save();
 let reloaded=0;try{C.w.location.reload=()=>{reloaded++}}catch(e){}
 fill(C,{'pf-rs-url':'https://p.dev/v1','pf-rs-code':'abc','pf-rs-pass':'correct horse battery','pf-rs-name':'Synced'});await C.app.pfRestore();
 const reg=JSON.parse(C.w.localStorage.getItem('certTerminalProfiles')||'null');
 ok(reg&&reg.list.length===2&&reg.list[1].name==='Synced'&&reg.active===reg.list[1].id,'a used device gets a new profile and switches to it');
 ok(JSON.parse(C.w.localStorage.getItem('certTerminalState')).xp===7,'the existing profile keeps its own progress');
 const nid=reg.list[1].id,ctJoin=C.w.sessionStorage.getItem('ctJoin'),pk=C.w.sessionStorage.getItem('certTerminalPass.'+nid);
 ok(ctJoin&&JSON.parse(ctJoin).key==='abc'&&pk==='correct horse battery','the hand-off for the reload sits in sessionStorage only');
 ok(!/abc|correct horse/.test(C.w.localStorage.getItem('certTerminalProfiles')),'neither the code nor the passphrase is written to localStorage by the hand-off');
 // simulate the reload: a fresh page with that storage
 const ls={};for(let i=0;i<C.w.localStorage.length;i++){const k=C.w.localStorage.key(i);ls[k]=C.w.localStorage.getItem(k)}
 const ss={ctJoin,['certTerminalPass.'+nid]:pk,ctPicked:'1'};
 const D=await make(ls,ss);await new Promise(r=>setTimeout(r,1500));
 ok(D.w.eval('CT_PROF.cur.id')===nid&&D.app.state.xp===100,'after the reload the new profile has the cloud progress');
 ok(D.w.sessionStorage.getItem('ctJoin')===null,'the one-time hand-off is removed after use');
 ok(JSON.parse(D.w.localStorage.getItem('certTerminalState')).xp===7,'the first profile is still untouched');
 console.log(fails?'FAILED':'ALL PASS');process.exit(fails?1:0)})();
