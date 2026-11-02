// Native features with a fake Capacitor: secure key storage, app lock, reminders, haptics. Plugin method names match the real plugins.
const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
const wait=ms=>new Promise(r=>setTimeout(r,ms));
function fake(opts){
 const L={store:opts.store||new Map(),calls:[],auth:[],haptic:[],sched:[],cancels:0,channels:0,privacy:[],listeners:[],perm:opts.perm||'granted',authMode:opts.authMode||'ok',failSet:!!opts.failSet,pendingAuth:null,toasts:[]};
 const P={
  SecureStorage:{internalGetItem:async o=>({data:L.store.has(o.prefixedKey)?L.store.get(o.prefixedKey):null}),internalSetItem:async o=>{if(L.failSet)throw new Error('keystore down');L.store.set(o.prefixedKey,o.data)},internalRemoveItem:async o=>({success:L.store.delete(o.prefixedKey)})},
  BiometricAuthNative:{checkBiometry:async()=>opts.bio||({isAvailable:true,deviceIsSecure:true}),internalAuthenticate:o=>{L.auth.push(o);
    if(L.authMode==='hang')return new Promise((res,rej)=>{L.pendingAuth={res,rej}});
    if(L.authMode==='ok')return Promise.resolve();
    const e=new Error('x');e.code=L.authMode;return Promise.reject(e)}},
  LocalNotifications:{checkPermissions:async()=>({display:L.perm}),requestPermissions:async()=>{L.perm=opts.askResult||L.perm;return{display:L.perm}},cancel:async()=>{L.cancels++},createChannel:async()=>{L.channels++},schedule:async o=>{L.sched.push(o)}},
  Haptics:{notification:o=>L.haptic.push(['n',o.type]),impact:o=>L.haptic.push(['i',o.style])},
  App:{addListener:(n,cb)=>{L.listeners.push({n,cb});return Promise.resolve({remove(){}})}},
  PrivacyScreen:{enable:async()=>L.privacy.push('on'),disable:async()=>L.privacy.push('off')}};
 for(const k of (opts.without||[]))delete P[k];
 return {L,P};
}
const mk=(opts)=>new Promise(res=>{
 const f=fake(opts||{});
 const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){
  w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
  if(!opts||opts.native!==false)w.Capacitor={isNativePlatform:()=>true,Plugins:f.P};
  for(const k in ((opts&&opts.seed)||{}))w.localStorage.setItem(k,opts.seed[k]);
  w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
 setTimeout(()=>res({dom,w:dom.window,a:dom.window.eval('app'),D:dom.window.document,L:f.L}),500)});
const stateJson=(o)=>JSON.stringify(Object.assign({v:3,xp:5,streak:1,seenWelcome:true,myCerts:['Security+'],track:'Security+'},o||{}));
(async()=>{
 const SECRET='gsk_SECRETKEY1234567890abcdef',K='certTerminalState';
 // ===== secure key storage
 let t=await mk({});
 t.a.state.provider='groq';t.a.state.apiKey=SECRET;t.a.state.provs={groq:{key:SECRET,model:'openai/gpt-oss-120b',base:''}};t.a.save();await wait(80);
 ok(t.a.nkActive()===true,'keystore is detected');
 ok(JSON.parse(t.L.store.get('ct_keys')).apiKey===SECRET,'the key is written to the keystore');
 ok(!JSON.stringify(Object.assign({},t.w.localStorage)).includes(SECRET),'the key is not in localStorage (live, recovery copies)');
 ok(/Android Keystore/.test(t.D.getElementById('cfg-key-note').textContent||(t.a.fillSettings(),t.D.getElementById('cfg-key-note').textContent)),'the note under the key field says Keystore');
 let seed={};for(let i=0;i<t.w.localStorage.length;i++){const k=t.w.localStorage.key(i);seed[k]=t.w.localStorage.getItem(k)}
 let t2=await mk({store:t.L.store,seed});
 ok(t2.a.state.apiKey===SECRET&&t2.a.state.provs.groq.key===SECRET,'after a restart the key comes back from the keystore');
 // keystore failure: fail closed
 t=await mk({failSet:true});t.a.state.provider='groq';t.a.state.apiKey=SECRET;t.a.state.provs={groq:{key:SECRET}};t.a.save();await wait(80);
 ok(!JSON.stringify(Object.assign({},t.w.localStorage)).includes(SECRET),'if the keystore write fails the key is still NOT written to storage');
 ok(t.a.state.apiKey===SECRET,'...and stays usable for this session');
 ok(/secure storage/.test(t.D.getElementById('toast').textContent),'the user is told');
 // clearing the key removes it from the keystore
 t=await mk({});t.a.state.provider='groq';t.a.state.apiKey=SECRET;t.a.state.provs={groq:{key:SECRET}};t.a.save();await wait(60);
 t.a.state.apiKey='';t.a.state.provs={groq:{key:''}};t.a.save();await wait(60);
 ok(!t.L.store.has('ct_keys'),'clearing the key removes it from the keystore');
 // ===== app lock
 const lockSeed=(extra)=>({[K]:stateJson(Object.assign({appLock:true},extra||{})),certTerminalLock:'1'});
 const keyStore=()=>new Map([['ct_keys',JSON.stringify({apiKey:SECRET,provs:{groq:SECRET}})]]);
 t=await mk({seed:lockSeed({provider:'groq'}),store:keyStore(),authMode:'hang'});
 ok(t.D.documentElement.hasAttribute('data-locked'),'locked from the first frame (head guard + boot)');
 ok(t.L.auth.length===1&&t.L.auth[0].allowDeviceCredential===true,'the system prompt opens at start and allows the device PIN');
 ok(t.a.state.apiKey==='','keys are not loaded while locked');
 t.L.pendingAuth.res();await wait(80);
 ok(!t.D.documentElement.hasAttribute('data-locked')&&t.a.state.apiKey===SECRET,'unlock reveals the app and then loads the keys');
 ok(t.L.privacy.includes('on'),'privacy screen (hide in recents, block screenshots) is on while the lock is on');
 // cancel stays locked
 t=await mk({seed:lockSeed(),authMode:'userCancel'});
 ok(t.D.documentElement.hasAttribute('data-locked')&&/Tap Unlock/.test(t.D.getElementById('lock-msg').textContent),'cancelling the prompt keeps the app locked with a message');
 t.L.authMode='ok';await t.a.lkTry();await wait(30);
 ok(!t.D.documentElement.hasAttribute('data-locked'),'the Unlock button can retry and succeed');
 // no screen lock: never trap the user
 t=await mk({seed:lockSeed(),authMode:'passcodeNotSet'});
 ok(!t.D.documentElement.hasAttribute('data-locked')&&t.a.state.appLock===false&&t.w.localStorage.getItem('certTerminalLock')===null,'a device with no screen lock turns app lock off instead of locking you out');
 // background behaviour
 t=await mk({seed:lockSeed(),authMode:'ok'});const fire=a=>t.L.listeners.find(x=>x.n==='appStateChange').cb({isActive:a});
 let clock=1000000;t.a.lkNow=()=>clock;
 const authsBefore=t.L.auth.length;
 fire(false);ok(t.D.documentElement.hasAttribute('data-locked'),'going to the background covers the content at once');
 clock+=5000;fire(true);await wait(20);
 ok(!t.D.documentElement.hasAttribute('data-locked')&&t.L.auth.length===authsBefore,'coming back within 30 s uncovers without asking again');
 fire(false);clock+=60000;t.L.authMode='userCancel';fire(true);await wait(40);
 ok(t.D.documentElement.hasAttribute('data-locked')&&t.L.auth.length===authsBefore+1,'after 60 s away it locks and asks again');
 const n=t.L.auth.length;fire(false);fire(true);await wait(30);fire(true);await wait(30);
 ok(t.D.documentElement.hasAttribute('data-locked')&&t.L.auth.length===n,'cancelling then resuming never uncovers the app and never loops the prompt');
 // toggle on/off
 t=await mk({});t.a.showView('settings');t.a.fillSettings();
 const cb=t.D.getElementById('nat-lock');cb.checked=true;await t.a.lkToggle(cb);
 ok(t.a.state.appLock===true&&t.w.localStorage.getItem('certTerminalLock')==='1'&&t.L.privacy.includes('on'),'turning app lock on (after confirming) saves it and enables the privacy screen');
 cb.checked=false;await t.a.lkToggle(cb);
 ok(t.a.state.appLock===false&&t.w.localStorage.getItem('certTerminalLock')===null,'turning it off needs confirmation too, then clears it');
 t=await mk({bio:{isAvailable:false,deviceIsSecure:false}});t.a.showView('settings');
 const cb2=t.D.getElementById('nat-lock');cb2.checked=true;await t.a.lkToggle(cb2);
 ok(cb2.checked===false&&t.a.state.appLock!==true&&/screen lock/.test(t.D.getElementById('toast').textContent),'cannot turn the lock on when the device has no screen lock');
 // ===== reminders
 t=await mk({});t.a.state.remindOn=true;t.a.state.remindAt='19:00';t.a.state.examDate='';t.a.state.examDates={};t.a.state.lastActive='2000-01-01';
 const now=new Date(2026,10,2,10,0,0);
 let list=t.a.rmBuild(now);
 ok(list.length===7&&list[0].at.getDate()===2&&list[0].at.getHours()===19&&list[6].at.getDate()===8,'plans the next 7 evenings at the chosen time');
 t.a.state.lastActive='2026-11-02';list=t.a.rmBuild(now);
 ok(list.length===6&&list[0].at.getDate()===3,'skips today once you have studied today');
 t.a.state.lastActive='2000-01-01';list=t.a.rmBuild(new Date(2026,10,2,20,0,0));
 ok(list.length===6&&list[0].at.getDate()===3,'skips today when the reminder time has already passed');
 t.a.examDateFor=()=> '2026-11-07';list=t.a.rmBuild(now);
 ok(/5 days to your exam/.test(list[0].body)&&/1 day to your exam/.test(list[4].body)&&/Exam day/.test(list[5].body),'messages count down to the exam date');
 t.a.examDateFor=()=> '';
 ok(list.every(x=>!/gsk_|sk-/.test(x.body+x.title)),'notifications carry no keys or personal data');
 t.a.state.examDate='';await t.a.rmPlan(now);
 ok(t.L.cancels>=1&&t.L.channels===1&&t.L.sched.length===1&&t.L.sched[0].notifications.length===7&&t.L.sched[0].notifications.every(x=>x.schedule.allowWhileIdle===true&&x.channelId==='study'),'schedules 7 inexact, idle-safe notifications on the study channel (after clearing old ones)');
 t.L.sched.length=0;t.L.perm='denied';await t.a.rmPlan(now);
 ok(t.L.sched.length===0,'nothing is scheduled without notification permission');
 t.L.perm='granted';t.a.state.remindOn=false;await t.a.rmPlan(now);
 ok(t.L.sched.length===0,'turning reminders off schedules nothing');
 t=await mk({perm:'denied',askResult:'denied'});t.a.showView('settings');
 const rc=t.D.getElementById('nat-remind');rc.checked=true;await t.a.rmToggle(rc);
 ok(rc.checked===false&&t.a.state.remindOn!==true&&/blocked/.test(t.D.getElementById('toast').textContent),'denied permission turns the toggle back off and explains how to fix it');
 t=await mk({perm:'prompt',askResult:'granted'});t.a.showView('settings');
 const rc2=t.D.getElementById('nat-remind');rc2.checked=true;await t.a.rmToggle(rc2);
 ok(t.a.state.remindOn===true&&t.L.sched.length===1,'granting permission turns reminders on and schedules them');
 // ===== haptics
 t=await mk({});t.w.eval('sfx').ok();t.w.eval('sfx').bad();
 ok(JSON.stringify(t.L.haptic)==='[["n","SUCCESS"],["n","ERROR"]]','correct and wrong answers vibrate (success / error)');
 t.a.state.haptics=false;t.L.haptic.length=0;t.w.eval('sfx').ok();
 ok(t.L.haptic.length===0,'haptics can be turned off');
 // ===== device-only settings never travel
 t=await mk({});Object.assign(t.a.state,{appLock:true,privacy:false,remindOn:true,remindAt:'07:30',haptics:false});
 const snap=t.a.snapshot();
 ok(!['appLock','privacy','remindOn','remindAt','haptics'].some(k=>k in snap),'app lock, reminder and haptic settings are not in backups or sync');
 t.a.applySnapshot(Object.assign({},snap,{xp:9}));
 ok(t.a.state.appLock===true&&t.a.state.remindAt==='07:30'&&t.a.state.haptics===false,'restoring a backup keeps this device\'s own settings');
 // ===== settings card
 t=await mk({without:['PrivacyScreen','Haptics']});t.a.showView('settings');
 ok(!t.D.getElementById('nat-card').classList.contains('h')&&t.D.getElementById('nat-priv-row').classList.contains('h')&&t.D.getElementById('nat-hap-row').classList.contains('h')&&!t.D.getElementById('nat-lock-row').classList.contains('h'),'settings show only the controls this build supports');
 // ===== plain web is untouched
 t=await mk({native:false});t.a.showView('settings');
 ok(t.D.getElementById('nat-card').classList.contains('h')&&!t.D.documentElement.hasAttribute('data-locked'),'on the web the native card is hidden and nothing is locked');
 t.a.state.apiKey=SECRET;t.a.save();
 ok(t.w.localStorage.getItem(K).includes(SECRET)||t.a.state.keyVault,'on the web keys keep the existing behaviour (plain unless the passphrase vault is on)');
 t.w.eval('sfx').ok();ok(true,'sound/haptic hook does not throw on the web');
 console.log(fails?'FAILED':'ALL PASS');process.exit(fails?1:0)})();
