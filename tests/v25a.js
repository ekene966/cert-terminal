// Local profiles: old data loads as the first profile, profiles are isolated, PIN gate, delete wipes only that profile.
const fs=require('fs');const {JSDOM}=require('jsdom');const nodeCrypto=require('crypto');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
const mk=(ls={},ss={})=>new Promise(res=>{
 const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){
  for(const k in ls)w.localStorage.setItem(k,ls[k]);for(const k in ss)w.sessionStorage.setItem(k,ss[k]);
  w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
  // jsdom has no WebCrypto and Node's rejects jsdom typed arrays, so hand it Node-realm copies (real browsers need none of this)
  const sub=nodeCrypto.webcrypto.subtle;
  w.TextEncoder=require('util').TextEncoder;
  Object.defineProperty(w,'crypto',{configurable:true,value:{getRandomValues:a=>{a.set(nodeCrypto.randomBytes(a.length));return a},
   subtle:{importKey:(f,d,al,e,u)=>sub.importKey(f,Buffer.from(d),al,e,u),deriveBits:(p,k,l)=>sub.deriveBits({...p,salt:Buffer.from(p.salt)},k,l)}}});
  const mq={matches:false,addEventListener(){},removeEventListener(){}};w.matchMedia=q=>/prefers-color-scheme: dark/.test(q)?mq:{matches:false,addEventListener(){},removeEventListener(){}};
  w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
 setTimeout(()=>res({w:dom.window,a:dom.window.eval('app'),D:dom.window.document}),500)});
const state=(xp)=>JSON.stringify({v:3,xp,streak:0,bestStreak:0,sr:{},domains:{},log:[],ach:{},notes:[],done:{},ptr:{},completed:0,freezes:0,graduated:0,hist:{},myCerts:[],lv:{},drillXp:{date:'',xp:0}});
(async()=>{
 // ---- an existing user: old key, no registry
 let t=await mk({certTerminalState:state(1234)});
 ok(t.w.eval('CT_PROF.cur.id')==='p1'&&t.w.eval('DS_KEY')==='certTerminalState','existing data loads as the first profile on the original key');
 ok(t.a.state.xp===1234,'existing progress is intact');
 ok(!t.D.documentElement.hasAttribute('data-signin'),'a single profile with no PIN shows no sign-in screen');
 ok(!t.w.localStorage.getItem('certTerminalProfiles'),'nothing extra is written for a user who never adds a profile');
 // ---- add a profile, switch: separate storage
 t.D.getElementById('pf-new').value='Sam';t.a.pfAdd();
 const reg=JSON.parse(t.w.localStorage.getItem('certTerminalProfiles'));const sam=reg.list.find(p=>p.name==='Sam');
 ok(reg.list.length===2&&sam&&/^[a-z0-9]{3,12}$/.test(sam.id)&&sam.id!=='p1','a second profile is added with a safe id');
 t.D.getElementById('pf-new').value='sam';t.a.pfAdd();ok(JSON.parse(t.w.localStorage.getItem('certTerminalProfiles')).list.length===2,'duplicate names are refused (case-insensitive)');
 // ---- second profile loads on its own key, isolated from the first
 const reg2=JSON.stringify({v:1,active:sam.id,list:reg.list});
 t=await mk({certTerminalState:state(1234),certTerminalProfiles:reg2},{ctPicked:'1'});
 ok(t.w.eval('DS_KEY')==='certTerminalState.p.'+sam.id&&t.a.state.xp===0,'the second profile starts empty on its own key');
 t.a.state.xp=77;t.a.save();
 ok(JSON.parse(t.w.localStorage.getItem('certTerminalState.p.'+sam.id)).xp===77&&JSON.parse(t.w.localStorage.getItem('certTerminalState')).xp===1234,'saving in one profile never touches the other');
 ok(t.w.eval('NK_KEY')==='ct_keys.'+sam.id,'the Keystore slot follows the profile');
 // ---- multiple profiles: sign-in screen until one is picked
 t=await mk({certTerminalProfiles:reg2,certTerminalState:state(5)});
 ok(t.D.documentElement.hasAttribute('data-signin')&&t.D.querySelectorAll('#signin-list button').length===2,'with two profiles the sign-in screen lists both');
 t.a.pfPick(sam.id);
 ok(!t.D.documentElement.hasAttribute('data-signin')&&t.w.sessionStorage.getItem('ctPicked')==='1','choosing the active profile opens the app');
 // ---- PIN gate
 const salt='00112233445566778899aabbccddeeff';
 const h=await (async()=>{const k=await nodeCrypto.webcrypto.subtle.importKey('raw',new TextEncoder().encode('4321'),'PBKDF2',false,['deriveBits']);return Buffer.from(new Uint8Array(await nodeCrypto.webcrypto.subtle.deriveBits({name:'PBKDF2',salt:Buffer.from(salt,'hex'),iterations:150000,hash:'SHA-256'},k,256))).toString('hex')})();
 const regPin=JSON.stringify({v:1,active:'p1',list:[{id:'p1',name:'Me',created:0,pin:{s:salt,h}}]});
 t=await mk({certTerminalProfiles:regPin,certTerminalState:state(9)});
 ok(t.D.documentElement.hasAttribute('data-signin'),'a profile with a PIN gates the app');
 t.a.pfPick('p1');ok(!t.D.getElementById('signin-pin-row').classList.contains('h'),'picking it asks for the PIN');
 t.D.getElementById('signin-pin').value='0000';await t.a.pfPinSubmit();
 ok(t.D.documentElement.hasAttribute('data-signin')&&/not right/.test(t.D.getElementById('signin-msg').textContent),'a wrong PIN is refused');
 t.D.getElementById('signin-pin').value='4321';await t.a.pfPinSubmit();
 ok(!t.D.documentElement.hasAttribute('data-signin')&&t.w.sessionStorage.getItem('ctOk')==='p1','the right PIN opens the app for this session');
 t=await mk({certTerminalProfiles:regPin,certTerminalState:state(9)},{ctOk:'p1',ctPicked:'1'});
 ok(!t.D.documentElement.hasAttribute('data-signin'),'an unlocked session is not asked again on reload');
 // ---- setting and clearing a PIN
 t=await mk({certTerminalState:state(3)});
 t.D.getElementById('pf-pin1').value='ab';t.D.getElementById('pf-pin2').value='ab';await t.a.pfSetPin();ok(!t.w.eval('CT_PROF.cur.pin'),'a PIN under 4 characters is refused');
 t.D.getElementById('pf-pin1').value='secret1';t.D.getElementById('pf-pin2').value='secret2';await t.a.pfSetPin();ok(!t.w.eval('CT_PROF.cur.pin'),'mismatched PINs are refused');
 t.D.getElementById('pf-pin1').value='secret1';t.D.getElementById('pf-pin2').value='secret1';await t.a.pfSetPin();
 const stored=JSON.parse(t.w.localStorage.getItem('certTerminalProfiles')).list[0].pin;
 ok(stored&&stored.h&&stored.s&&!JSON.stringify(stored).includes('secret1'),'a PIN is stored only as a salted hash');
 t.a.pfClearPin();ok(!JSON.parse(t.w.localStorage.getItem('certTerminalProfiles')).list[0].pin,'a PIN can be removed');
 // ---- delete wipes only that profile
 t=await mk({certTerminalProfiles:JSON.stringify({v:1,active:'p1',list:[{id:'p1',name:'Me',created:0},{id:'abc123',name:'Sam',created:1}]}),certTerminalState:state(11),'certTerminalState.p.abc123':state(22),'certTerminalState.p.abc123.prev':state(21)},{ctPicked:'1'});
 t.a.pfDelete('abc123');
 ok(t.w.localStorage.getItem('certTerminalState.p.abc123')===null&&t.w.localStorage.getItem('certTerminalState.p.abc123.prev')===null,'deleting a profile removes its saved data and recovery copies');
 ok(JSON.parse(t.w.localStorage.getItem('certTerminalState')).xp===11&&JSON.parse(t.w.localStorage.getItem('certTerminalProfiles')).list.length===1,'the other profile is untouched');
 t.a.pfDelete('p1');ok(JSON.parse(t.w.localStorage.getItem('certTerminalProfiles')).list.length===1,'the last profile cannot be deleted');
 // ---- a damaged registry falls back safely
 t=await mk({certTerminalProfiles:'{"v":1,"active":"zz","list":[{"id":"../x","name":"bad"}]}',certTerminalState:state(8)});
 ok(t.w.eval('CT_PROF.cur.id')==='p1'&&t.a.state.xp===8,'a damaged or unsafe registry falls back to the original profile');
 console.log(fails?'FAILED':'ALL PASS');process.exit(fails?1:0)})();
