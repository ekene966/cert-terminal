const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
const mk=(seed,hook)=>new Promise(res=>{
 const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
  for(const k in (seed||{}))w.localStorage.setItem(k,seed[k]);if(hook)hook(w);
  w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
 setTimeout(()=>res(dom),400)});
(async()=>{
 const K='certTerminalState',good=(xp)=>JSON.stringify({v:3,xp,streak:2,seenWelcome:true,myCerts:['Security+']});
 // 1 corrupt, no previous copy: never overwritten
 let d=await mk({[K]:'{"v":3,"xp":12,'});let w=d.window,a=w.eval('app');
 ok(a.dsBlocked===true,'unreadable save blocks saving');
 a.save();a.save();
 ok(w.localStorage.getItem(K)==='{"v":3,"xp":12,','damaged save is not overwritten by later saves');
 ok(w.localStorage.getItem(K+'.corrupt')==='{"v":3,"xp":12,','raw damaged text kept in a separate key');
 ok(/could not be read/.test(w.document.getElementById('v-dash').textContent)&&!!w.document.querySelector('#v-dash [role="alert"]'),'Dash shows a recovery notice');
 ok(!w.document.getElementById('welcome').classList.contains('h')===false,'welcome modal not forced over the notice');
 w.confirm=()=>true;a.dsStartFresh();
 ok(a.dsBlocked===false&&!!a.dsParse(w.localStorage.getItem(K)),'Start fresh unblocks and writes a valid save');
 // 2 corrupt but previous copy exists: automatic recovery
 d=await mk({[K]:'garbage',[K+'.prev']:good(777)});w=d.window;a=w.eval('app');
 ok(a.state.xp===777&&a.dsBlocked===false,'previous copy recovered automatically (xp 777)');
 ok(w.localStorage.getItem(K+'.corrupt')==='garbage','damaged text still preserved after recovery');
 // 3 failed save is reported, not swallowed
 d=await mk({[K]:good(5)},(win)=>{});w=d.window;a=w.eval('app');
 w.Storage.prototype.setItem=function(){throw new w.Error('QuotaExceededError')};
 let threw=false;try{a.state.xp=99;a.save()}catch(e){threw=true}
 ok(!threw&&a.dsErrN>=1,'save failure does not throw and is counted');
 ok(/Could not save/.test(w.document.getElementById('toast').textContent),'user is told that saving failed');
 // 4 rolling previous copy
 d=await mk({[K]:good(10)});w=d.window;a=w.eval('app');
 a.dsLastRot=0;a.state.xp=20;a.save();
 const prev=w.localStorage.getItem(K+'.prev');
 ok(!!prev&&JSON.parse(prev).xp===10&&JSON.parse(w.localStorage.getItem(K)).xp===20,'rolling copy keeps the last good save (xp 10) while live is xp 20');
 a.state.xp=30;a.save();
 ok(JSON.parse(w.localStorage.getItem(K+'.prev')).xp===10,'rotation is rate-limited (prev not rewritten within 2 minutes)');
 // 5 newer-version save kept
 d=await mk({[K]:JSON.stringify({v:9,xp:50,streak:1})});w=d.window;a=w.eval('app');
 ok(!!w.localStorage.getItem(K+'.newer'),'save from a newer version is copied aside');
 // 6 reset wipes all copies
 d=await mk({[K]:good(1),[K+'.prev']:good(1),[K+'.corrupt']:'x',[K+'.newer']:'y'});w=d.window;a=w.eval('app');
 a.dsWipeAll();
 ok([K,K+'.prev',K+'.corrupt',K+'.newer'].every(k=>w.localStorage.getItem(k)===null),'reset removes live, previous, damaged and newer copies');
 // 7 normal path unaffected
 d=await mk({[K]:good(42)});w=d.window;a=w.eval('app');
 ok(a.state.xp===42&&!a.dsBlocked,'normal load unaffected');
 // 8 recovery list and restore
 d=await mk({[K]:good(100),[K+'.prev']:good(60),[K+'.presync']:good(40)});w=d.window;a=w.eval('app');
 a.showView('settings');a.fillSettings();
 const rec=w.document.getElementById('ds-recovery').textContent;
 ok(/Previous save: 60 XP/.test(rec)&&/Before the last cloud sync: 40 XP/.test(rec),'Settings lists recovery copies with their XP');
 w.confirm=()=>true;a.dsRestore('prev');
 ok(a.state.xp===60&&JSON.parse(w.localStorage.getItem(K)).xp===60,'restoring a copy makes it the live save');
 ok(JSON.parse(w.localStorage.getItem(K+'.beforerestore')).xp===100,'current progress is stashed before a restore (xp 100)');
 // 9 sync pull stashes this device first (stash helper used by the sync path)
 a.state.xp=500;a.dsStash('presync');ok(JSON.parse(w.localStorage.getItem(K+'.presync')).xp===500,'dsStash writes a pre-sync copy');
 // 10 persistent storage is requested only once, and only with progress
 let asked=0;d=await mk({[K]:good(5)},(win)=>{Object.defineProperty(win.navigator,'storage',{value:{persisted:async()=>false,persist:async()=>{asked++;return true}},configurable:true})});w=d.window;a=w.eval('app');
 a.save();a.save();await new Promise(r=>setTimeout(r,50));
 ok(asked===1,'persistent storage requested once (asked '+asked+')');
 console.log(fails?'FAILED':'ALL PASS');process.exit(fails?1:0)})();
