const {JSDOM}=require('jsdom');
const html=require('fs').readFileSync(''+process.env.CT_SINGLE+'/index.html','utf8');
const nodeCrypto=require('crypto').webcrypto,{Blob:NBlob}=require('buffer');
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
(async()=>{
 const worker=(await import(require('url').pathToFileURL(require('path').join(__dirname,'..','proxy','proxy-worker.js')).href)).default;
 const kv=new Map(),ENV={ACCESS_CODES:'abc,def',SYNC:{get:async k=>kv.has(k)?JSON.parse(kv.get(k)):null,put:async(k,v)=>{kv.set(k,v)}},RATE_PER_MIN:'1000'};
 let netDown=false,noKV=false;
 const make=()=>new Promise(res=>{
  const log={confirms:[],downloads:[],confirmAnswer:true};
  const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){
   w.scrollTo=()=>{};w.HTMLCanvasElement.prototype.getContext=()=>null;
   Object.defineProperty(w,'crypto',{value:nodeCrypto,configurable:true});
   w.TextEncoder=TextEncoder;w.TextDecoder=TextDecoder;w.CompressionStream=CompressionStream;w.DecompressionStream=DecompressionStream;w.Blob=NBlob;w.Response=Response;
   w.confirm=m=>{log.confirms.push(m);return log.confirmAnswer};w.prompt=()=>'';
   w.URL.createObjectURL=b=>{log.lastBlob=b;return 'blob:x'};
   w.HTMLAnchorElement.prototype.click=function(){log.downloads.push(this.download)};
   w.fetch=async(u,o)=>{if(netDown)throw new w.TypeError('Failed to fetch');return worker.fetch(new Request(u,{...o,headers:{Origin:'https://me.app',...(o.headers||{})}}),noKV?{...ENV,SYNC:undefined}:ENV)};
  }});
  setTimeout(()=>res({w:dom.window,app:dom.window.eval('app'),d:dom.window.document,log}),400);
 });
 const A=await make(),B=await make();
 const cfg=(X,pass='correct horse battery')=>{X.app.state.provs={proxy:{key:'abc',base:'https://p.dev/v1',model:'m'}};X.d.getElementById('sync-pass').value=pass};
 [A,B].forEach(x=>cfg(x));
 const T=(X,n)=>new Promise(r=>setTimeout(r,n));
 // ---------- crypto
 const {w}=A,enc=w.eval('encryptJSON'),dec=w.eval('decryptEnvelope'),open=w.eval('openBackupText');
 const data={v:3,xp:42,streak:3,note:'héllo ✓',big:'x'.repeat(50000)};
 const env=await enc(data,'pw1');
 ok(env.enc==='aes-gcm-pbkdf2'&&env.gz===true&&!JSON.stringify(env).includes('héllo'),'encrypted envelope hides content and is compressed');
 ok(env.ct.length<20000,'compression shrinks repetitive data ('+env.ct.length+' chars for 50 KB)');
 const back=await dec(env,'pw1');ok(back.xp===42&&back.note==='héllo ✓'&&back.big.length===50000,'encrypt/decrypt round trip (unicode, large)');
 let e1;try{await dec(env,'wrong')}catch(x){e1=x.message}ok(/Wrong passphrase/.test(e1),'wrong passphrase -> clear error');
 const bad={...env,ct:env.ct.slice(0,40)+(env.ct[40]==='A'?'B':'A')+env.ct.slice(41)};e1=null;try{await dec(bad,'pw1')}catch(x){e1=x.message}ok(/Wrong passphrase|damaged/.test(e1),'tampered data is detected');
 e1=null;try{await dec(env,'')}catch(x){e1=x.message}ok(/passphrase/.test(e1),'empty passphrase -> asks for it');
 ok((await open(JSON.stringify({v:3,xp:5}),'')).xp===5,'legacy plain Export JSON still opens');
 ok((await open(JSON.stringify({format:'cert-terminal-backup',enc:'none',data:{v:3,xp:6}}),'')).xp===6,'unencrypted backup opens');
 e1=null;try{await open('{"hello":1}','')}catch(x){e1=x.message}ok(/not a CERT/.test(e1),'foreign JSON rejected');
 e1=null;try{await open('not json','')}catch(x){e1=x.message}ok(/valid JSON/.test(e1),'garbage rejected');
 // ---------- snapshot & backup file
 A.app.state.apiKey='SECRET-KEY-123';A.app.state.provs.proxy.key='SECRET-CODE-9';A.app.state.xp=100;A.app.state.streak=4;
 const snap=A.app.snapshot();const js=JSON.stringify(snap);
 ok(!js.includes('SECRET-KEY-123')&&!js.includes('SECRET-CODE-9')&&!('sync' in snap)&&!('cached' in snap)&&snap.provs.proxy.model==='m','snapshot has no API key or access code');
 ok(A.app.snapHash(snap)===A.app.snapHash(JSON.parse(JSON.stringify(Object.fromEntries(Object.entries(snap).reverse())))),'hash ignores key order');
 await A.app.backupNow();
 const txt=await A.log.lastBlob.text(),bf=JSON.parse(txt);
 ok(A.log.downloads.at(-1).endsWith('.ctbak')&&bf.enc==='aes-gcm-pbkdf2'&&!txt.includes('SECRET'),'backupNow with passphrase downloads an encrypted .ctbak without secrets');
 A.d.getElementById('sync-pass').value='';A.w.localStorage.removeItem('certTerminalPass');
 await A.app.backupNow();const t2=await A.log.lastBlob.text();ok(JSON.parse(t2).enc==='none'&&!t2.includes('SECRET'),'without passphrase: plain backup, still no secrets');
 A.d.getElementById('sync-pass').value='correct horse battery';
 // restore
 B.app.state.apiKey='B-KEY';B.app.state.xp=7;B.log.confirmAnswer=false;
 let r=await B.app.restoreText(txt,'correct horse battery');ok(r===false&&B.app.state.xp===7,'restore: Cancel changes nothing');
 B.log.confirmAnswer=true;r=await B.app.restoreText(txt,'correct horse battery');
 ok(r===true&&B.app.state.xp===100&&B.app.state.streak===4&&B.app.state.apiKey==='B-KEY','restore applies progress and keeps this device\'s API key');
 ok(B.log.confirms.at(-1).includes('XP 100')&&B.log.confirms.at(-2).includes('XP 100'),'restore confirmation shows both sides');
 e1=null;try{await B.app.restoreText(txt,'nope')}catch(x){e1=x.message}ok(/Wrong passphrase/.test(e1),'restore with wrong passphrase fails safely');ok(B.app.state.xp===100,'state untouched after failed restore');
 B.app.session={active:true,mode:'daily',steps:[],step:0};e1=null;try{await B.app.restoreText(txt,'correct horse battery')}catch(x){e1=x.message}ok(/Finish or pause/.test(e1),'restore refused during an active session');B.app.session.active=false;
 B.app.state.xp=0;B.app.state.streak=0;
 // ---------- auto-backup to a file (fake File System Access handle)
 {const X=A;let written=null,perm='granted',asked=0;
  X.app.fileHandle={queryPermission:async()=>perm,requestPermission:async()=>{asked++;perm='granted';return perm},createWritable:async()=>({write:async d=>{written=d},close:async()=>{}})};
  X.app.state.autoBackup=true;X.app.state.backupEnc=true;
  await X.app.writeBackupFile(false);ok(written&&JSON.parse(written).enc==='aes-gcm-pbkdf2'&&!written.includes('SECRET'),'auto-backup writes an encrypted file');
  const bk=await dec(JSON.parse(written),'correct horse battery');ok(bk.xp===100,'auto-backup file restores');
  written=null;X.d.getElementById('sync-pass').value='';await X.app.writeBackupFile(false);ok(written===null&&/passphrase/.test(X.app.bkErr),'encrypted auto-backup without passphrase writes nothing (never silently plain)');
  X.d.getElementById('sync-pass').value='correct horse battery';
  perm='prompt';X.app.backupPerm=undefined;await X.app.writeBackupFile(false);ok(written===null&&asked===0&&/Permission/.test(X.app.bkErr),'no write and no prompt without a user click when permission lapsed');
  await X.app.resumeBackup();ok(asked===1&&written!==null,'Resume asks permission then writes');
  X.app.fileHandle.createWritable=async()=>{throw new Error('disk full')};await X.app.writeBackupFile(true);ok(/disk full/.test(X.app.bkErr),'write errors surface in the status');
  X.app.save();ok(!!X.app.bkT,'save() schedules a debounced backup');clearTimeout(X.app.bkT);
  X.app.renderBackup();ok(X.d.getElementById('bk-file-status').textContent.includes('disk full'),'status line shows the error');
  await X.app.unlinkBackupFile();ok(!X.app.fileHandle&&!X.app.state.autoBackup,'unlink works');}
 // ---------- cloud sync between two devices
 const S=x=>x.app.state;
cfg(A);A.app.state.xp=100;A.app.state.streak=4;A.app.state.completed=2;A.app.state.log=[{d:'2026-10-24',m:'daily',p:80,x:50}];
 await A.app.syncNow();
 ok(/Uploaded/.test(A.app.syncMsg)&&S(A).sync.rev===1,'A: first sync uploads (rev 1)');
 const stored=[...kv.values()][0];ok(!stored.includes('"xp"')&&!stored.includes('streak')&&!stored.includes('daily'),'server stores only ciphertext');
 await A.app.syncNow();ok(/Already in sync/.test(A.app.syncMsg)&&S(A).sync.rev===1,'A: nothing changed -> no upload');
 A.app.state.xp=150;await A.app.syncNow();ok(S(A).sync.rev===2&&/uploaded/i.test(A.app.syncMsg),'A: change -> uploads rev 2');
 B.app.state.apiKey='B-KEY';B.app.state.provider='openai';B.log.confirms.length=0;
 await B.app.syncNow();
 ok(S(B).xp===150&&S(B).sync.rev===2&&B.log.confirms.length===0,'B (new device) pulls without a prompt');
 ok(S(B).apiKey==='B-KEY'&&S(B).provider==='openai'&&S(B).provs.proxy.key==='abc','B keeps its own provider settings and keys');
 await B.app.syncNow();ok(/Already in sync/.test(B.app.syncMsg),'B: after pull, in sync (hash stable)');
 // reload-like check: key order differences must not look like changes
 const re=JSON.parse(JSON.stringify(S(B)));B.app.state=Object.assign({},Object.fromEntries(Object.entries(re).reverse()));
 await B.app.syncNow();ok(/Already in sync/.test(B.app.syncMsg),'B: reordered state is not mistaken for a change');
 B.app.state.xp=200;await B.app.syncNow();ok(S(B).sync.rev===3,'B pushes rev 3');
 await A.app.syncNow();ok(S(A).xp===200&&S(A).sync.rev===3,'A pulls B\'s change');
 // conflict -> choose cloud
 A.app.state.xp=300;B.app.state.xp=250;await B.app.syncNow();ok(S(B).sync.rev===4,'B pushes rev 4');
 A.log.confirms.length=0;A.log.confirmAnswer=true;await A.app.syncNow();
 ok(A.log.confirms.length===1&&A.log.confirms[0].includes('XP 250')&&A.log.confirms[0].includes('XP 300'),'conflict dialog shows both sides');
 ok(S(A).xp===250&&S(A).sync.rev===4,'conflict: OK = cloud wins');
 // conflict -> keep device
 A.app.state.xp=400;B.app.state.xp=260;await B.app.syncNow();A.log.confirmAnswer=false;await A.app.syncNow();
 ok(S(A).xp===400&&S(A).sync.rev===6,'conflict: Cancel = this device overwrites the cloud (rev 6)');
 await B.app.syncNow();ok(S(B).xp===400,'B then pulls the overwritten copy');
 // auto mode never prompts on conflict
 A.app.state.xp=410;B.app.state.xp=420;await B.app.syncNow();A.log.confirms.length=0;await A.app.syncNow(true);
 ok(A.log.confirms.length===0&&S(A).xp===410&&/Conflict/.test(A.app.syncMsg),'auto-sync: conflict is reported, never resolved silently');
 A.log.confirmAnswer=true;await A.app.syncNow(); // resolve: cloud (B's 420) wins
 // active session blocks a pull
 B.app.state.xp=430;await B.app.syncNow();A.app.session={active:true,mode:'daily',steps:[],step:0};A.log.confirms.length=0;
 await A.app.syncNow();console.log('DBG msg:',A.app.syncMsg,'| xp',S(A).xp,'rev',S(A).sync.rev);ok(/Finish or pause/.test(A.app.syncMsg),'pull refused during a session');A.app.session.active=false;
 // wrong passphrase, missing passphrase, no config, offline, no KV
 cfg(A,'other passphrase');A.app.state.xp=777;const before=S(A).xp,revBefore=JSON.parse([...kv.values()][0]).rev;await A.app.syncNow();ok(JSON.parse([...kv.values()][0]).rev===revBefore,'wrong passphrase cannot overwrite the cloud copy');console.log('DBG msg2:',A.app.syncMsg);ok(/Wrong passphrase/.test(A.app.syncMsg)&&S(A).xp===before,'wrong passphrase: error and local data untouched');
 cfg(A);A.d.getElementById('sync-pass').value='';await A.app.syncNow();ok(/passphrase/.test(A.app.syncMsg),'missing passphrase explained');
 cfg(A);A.app.state.provs={};await A.app.syncNow();ok(/My own proxy/.test(A.app.syncMsg),'missing proxy setup explained');
 cfg(A);netDown=true;await A.app.syncNow();ok(/Could not reach/.test(A.app.syncMsg),'network failure explained');netDown=false;
 noKV=true;await A.app.syncNow();ok(/KV namespace/.test(A.app.syncMsg),'server without KV explained');noKV=false;
 // remember passphrase + auto flag + UI
 A.d.getElementById('sync-pass').value='pp-remember';A.d.getElementById('sync-remember').checked=true;A.app.rememberPass();
 ok(A.w.sessionStorage.getItem('certTerminalPass')==='pp-remember'&&A.w.localStorage.getItem('certTerminalPass')===null,'remember keeps the passphrase for the session only, never on disk');
 A.d.getElementById('sync-pass').value='';ok(A.app.passphrase()==='pp-remember','remembered passphrase used when the field is empty (auto-sync)');
 A.d.getElementById('sync-remember').checked=false;A.app.rememberPass();ok(A.w.sessionStorage.getItem('certTerminalPass')===null,'un-ticking forgets it');
 A.d.getElementById('sync-auto').checked=true;A.app.setAutoSync();ok(S(A).sync.auto===true,'auto-sync flag saved');
 A.app.fillSettings();A.app.showView('settings');await T(A,100);
 ok(A.d.getElementById('off-status').textContent.length>10&&A.d.getElementById('bk-sync-status').textContent.length>5,'settings panels render');
 // export strips new fields; import keeps local sync state
 let exported='';const OB=A.w.Blob;A.w.Blob=function(p){exported=p.join('');return new OB(p)};A.app.exportData();A.w.Blob=OB;
 ok(exported&&!exported.includes('"sync"')&&!exported.includes('autoBackup'),'Export JSON omits sync bookkeeping');
 console.log(fails?'BK10 FAILS '+fails:'BK10 OK');process.exit(fails?1:0);
})().catch(e=>{console.log('FAIL exception',e.stack);process.exit(1)});
