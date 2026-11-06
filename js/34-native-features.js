'use strict';
/* 34-native-features: features that only exist inside the Capacitor app (Android now, iOS later). Everything is a no-op on the web.
   - Secure key storage: API keys live in the Android Keystore (AES-GCM) and are never written to localStorage.
   - App lock: fingerprint / face / device PIN on start and after 30 s in the background; content is hidden while locked.
   - Study reminders: local notifications planned for the next 7 days; today's is skipped once you have studied.
   - Haptics on correct / wrong answers.
   Plugins are reached through window.Capacitor.Plugins (no bundler): SecureStorage, BiometricAuthNative, LocalNotifications, Haptics, App, PrivacyScreen. */
const NAT_GRACE_MS=30000,RM_DAYS=7,RM_BASE_ID=9100,RM_CHANNEL='study',NK_KEY='ct_keys'+CT_PROF.sfx;
const RM_LINES=['Your daily session is ready. About 10 minutes.','Keep your streak going: one session today.','A short review now beats a long one later.','Time to study. Your review queue is waiting.'];
Object.assign(app,{
  natP(n){return this.nativePlugin?this.nativePlugin(n):null},
  dvKeep(cur){const o={};for(const k of ['appLock','privacy','remindOn','remindAt','haptics'])if(cur&&cur[k]!==undefined)o[k]=cur[k];return o},
  /* ---------------- secure key storage ---------------- */
  nkBusy:false,nkJson:'',nkWarned:false,
  nkActive(){return this.isNative()&&!!this.natP('SecureStorage')},
  nkFail(kind){
    if(this.nkWarned)return;this.nkWarned=true;
    try{toast(kind==='read'?'Could not read your API key from secure storage. Enter it again in Settings.':'Could not save your API key to secure storage. It works for this session only.','amber')}catch(e){}
  },
  async nkLoad(){
    if(!this.nkActive())return;
    try{
      const r=await this.natP('SecureStorage').internalGetItem({prefixedKey:NK_KEY,sync:false}),raw=r&&r.data;
      if(raw){
        const o=JSON.parse(raw),s=this.state;
        if(o.apiKey)s.apiKey=o.apiKey;
        for(const [k,v] of Object.entries(o.provs||{})){if(!s.provs)s.provs={};s.provs[k]=Object.assign({},s.provs[k],{key:v})}
        if(!s.apiKey&&s.provs&&s.provs[s.provider])s.apiKey=s.provs[s.provider].key||'';
        this.nkJson=JSON.stringify(this.dsPayload());
      }else this.nkJson='';
      try{this.fillSettings();this.renderDash()}catch(e){}
      this.nkSync();
    }catch(e){this.nkFail('read')}
  },
  /* write the keys to the keystore whenever they change; storage never gets them (dsSerialize strips them while the keystore is active) */
  async nkSync(){
    if(!this.nkActive()||this.nkBusy||this.state.keyVault||this.lkLocked)return;
    const kj=JSON.stringify(this.dsPayload());if(kj===this.nkJson)return;
    this.nkBusy=true;
    try{
      const P=this.natP('SecureStorage'),pl=JSON.parse(kj);
      if(!pl.apiKey&&!Object.keys(pl.provs).length)await P.internalRemoveItem({prefixedKey:NK_KEY,sync:false});
      else await P.internalSetItem({prefixedKey:NK_KEY,data:kj,sync:false});
      this.nkJson=kj;this.dsScrubCopies();
    }catch(e){this.nkFail('write')}
    finally{this.nkBusy=false}
  },
  /* ---------------- app lock ---------------- */
  lkLocked:false,lkCover:false,lkBusy:false,lkNeedPrompt:false,lkHiddenAt:0,
  lkNow(){return Date.now()},
  lkEnabled(){return this.isNative()&&!!this.state.appLock&&!!this.natP('BiometricAuthNative')},
  lkShow(){document.documentElement.setAttribute('data-locked','1');this.lkLocked=true},
  lkHide(){document.documentElement.removeAttribute('data-locked');this.lkLocked=false;this.lkCover=false;const m=$('lock-msg');if(m)m.textContent=''},
  lkMsg(t){const m=$('lock-msg');if(m)m.textContent=t},
  async lkAuth(reason){
    const B=this.natP('BiometricAuthNative');this.lkBusy=true;
    try{await B.internalAuthenticate({reason,androidTitle:'CERT//TERMINAL',androidSubtitle:reason,cancelTitle:'Cancel',allowDeviceCredential:true});return{ok:true}}
    catch(e){return{ok:false,code:String(e&&e.code||''),message:String(e&&e.message||'')}}
    finally{this.lkBusy=false}
  },
  async lkTry(){
    if(this.lkBusy||!this.lkEnabled())return;
    this.lkNeedPrompt=false;
    const r=await this.lkAuth('Unlock to study');
    if(r.ok){this.lkHide();await this.nkLoad();this.natAfterUnlock();return}
    if(r.code==='passcodeNotSet'||r.code==='noDeviceCredential'){   // no screen lock on the device: never trap the user outside their own app
      this.state.appLock=false;this.save();try{localStorage.removeItem('certTerminalLock')}catch(e){}
      this.lkHide();toast('This device has no screen lock, so app lock was turned off.','amber');await this.nkLoad();this.natAfterUnlock();return;
    }
    this.lkMsg(r.code==='biometryLockout'?'Too many attempts. Use your device PIN, or try again later.':(/cancel/i.test(r.code)?'Locked. Tap Unlock to continue.':'That did not work. Tap Unlock to try again.'));
  },
  lkApplyPrivacy(){const P=this.natP('PrivacyScreen');if(!P)return;try{(this.lkEnabled()&&this.state.privacy!==false)?P.enable():P.disable()}catch(e){}},
  async lkToggle(el){
    const want=!!el.checked,B=this.natP('BiometricAuthNative');
    if(!B){el.checked=!want;return}
    try{
      if(want){const info=await B.checkBiometry();if(!(info&&(info.isAvailable||info.deviceIsSecure))){el.checked=false;toast('Set up a screen lock (PIN, pattern or fingerprint) in Android settings first.','amber');return}}
      const r=await this.lkAuth(want?'Confirm to turn on app lock':'Confirm to turn off app lock');
      if(!r.ok){el.checked=!want;if(!/cancel/i.test(r.code))toast('Could not confirm. App lock is unchanged.','amber');return}
      this.state.appLock=want;try{want?localStorage.setItem('certTerminalLock','1'):localStorage.removeItem('certTerminalLock')}catch(e){}
      this.save();this.lkApplyPrivacy();toast(want?'App lock is on.':'App lock is off.','g');
    }catch(e){el.checked=!want;toast('App lock is not available on this device.','amber')}
  },
  lkPrivacy(el){this.state.privacy=!!el.checked;this.save();this.lkApplyPrivacy()},
  /* the app going to the background: cover the content at once (so the recent-apps thumbnail is blank); coming back within 30 s just uncovers it */
  natState(active){
    if(!this.isNative())return;
    if(this.lkEnabled()&&!this.lkBusy){
      if(!active){if(!this.lkLocked){this.lkHiddenAt=this.lkNow();this.lkCover=true;this.lkShow()}}
      else if(this.lkLocked){
        if(this.lkCover&&this.lkNow()-this.lkHiddenAt<NAT_GRACE_MS)this.lkHide();
        else if(this.lkCover){this.lkCover=false;this.lkNeedPrompt=true;this.lkTry()}
        else if(this.lkNeedPrompt)this.lkTry();
      }
    }
    if(active)this.rmPlanSoon();
  },
  /* ---------------- study reminders ---------------- */
  rmOk(){return this.isNative()&&!!this.natP('LocalNotifications')},
  rmClock(){const m=/^(\d{1,2}):(\d{2})$/.exec(this.state.remindAt||'19:00');return{h:m?Math.min(23,+m[1]):19,mi:m?Math.min(59,+m[2]):0}},
  rmDay(d){const p=n=>String(n).padStart(2,'0');return d.getFullYear()+'-'+p(d.getMonth()+1)+'-'+p(d.getDate())},
  /* pure: the notifications to schedule from `now` (tests pass a fixed date) */
  rmBuild(now){
    now=now||new Date();const s=this.state,{h,mi}=this.rmClock(),out=[],studied=s.lastActive===this.rmDay(now);
    const cert=s.track==='Mixed'?'Security+':s.track,ex=(this.examDateFor&&this.examDateFor(cert))||s.examDate||'';
    for(let i=0;i<RM_DAYS;i++){
      const d=new Date(now.getFullYear(),now.getMonth(),now.getDate()+i,h,mi,0,0);
      if(d<=now||(i===0&&studied))continue;
      let body=RM_LINES[(dayNum(this.rmDay(d)))%RM_LINES.length];
      if(/^\d{4}-\d{2}-\d{2}$/.test(ex)){const n=dayNum(ex)-dayNum(this.rmDay(d));if(n>=1&&n<=30)body=n+' day'+(n===1?'':'s')+' to your exam. Do today\'s session.';else if(n===0)body='Exam day. You are ready. Good luck!'}
      out.push({id:RM_BASE_ID+i,at:d,title:'CERT//TERMINAL',body});
    }
    return out;
  },
  async rmPlan(now){
    if(!this.rmOk())return;
    const LN=this.natP('LocalNotifications');
    try{
      await LN.cancel({notifications:Array.from({length:RM_DAYS+2},(_,i)=>({id:RM_BASE_ID+i}))});
      if(!this.state.remindOn)return;
      const perm=await LN.checkPermissions();if(!perm||perm.display!=='granted')return;
      const list=this.rmBuild(now);if(!list.length)return;
      await LN.createChannel({id:RM_CHANNEL,name:'Study reminders',description:'Your daily study reminder',importance:3,visibility:1});
      await LN.schedule({notifications:list.map(x=>({id:x.id,title:x.title,body:x.body,channelId:RM_CHANNEL,smallIcon:'ic_stat_notify',schedule:{at:x.at,allowWhileIdle:true}}))});
    }catch(e){try{dxRecord('error','reminder plan failed: '+(e&&e.message),'',e&&e.stack)}catch(x){}}
  },
  rmPlanSoon(){clearTimeout(this.rmT);this.rmT=setTimeout(()=>this.rmPlan(),1500)},
  async rmToggle(el){
    const on=!!el.checked,LN=this.natP('LocalNotifications');
    if(!on){this.state.remindOn=false;this.save();await this.rmPlan();return}
    if(!LN){el.checked=false;return}
    try{
      let p=await LN.checkPermissions();
      if(p.display==='prompt'||p.display==='prompt-with-rationale')p=await LN.requestPermissions();
      if(p.display!=='granted'){el.checked=false;toast('Notifications are blocked. Turn them on in Android Settings, Apps, CERT//TERMINAL, Notifications.','amber');return}
    }catch(e){el.checked=false;toast('Could not ask for notification permission.','red');return}
    this.state.remindOn=true;this.save();await this.rmPlan();toast('Daily reminder is on.','g');
  },
  rmTimeSet(el){const v=String(el.value||'');if(!/^\d{2}:\d{2}$/.test(v))return;this.state.remindAt=v;this.save();this.rmPlanSoon()},
  /* ---------------- haptics ---------------- */
  hpOn(){return this.isNative()&&this.state.haptics!==false&&!!this.natP('Haptics')},
  hp(kind){
    try{if(!this.hpOn())return;const H=this.natP('Haptics');
      if(kind==='bad')H.notification({type:'ERROR'});else if(kind==='ok'||kind==='done')H.notification({type:'SUCCESS'});else H.impact({style:'LIGHT'})}catch(e){}
  },
  hpToggle(el){this.state.haptics=!!el.checked;this.save();if(el.checked)this.hp('tap')},
  /* ---------------- settings card and boot ---------------- */
  natRender(){
    const c=$('nat-card');if(!c)return;
    if(!this.isNative()){c.classList.add('h');return}
    c.classList.remove('h');const s=this.state,set=(id,v)=>{const e=$(id);if(e)e.checked=!!v};
    set('nat-lock',s.appLock);set('nat-priv',s.privacy!==false);set('nat-remind',s.remindOn);set('nat-hap',s.haptics!==false);
    const t=$('nat-time');if(t)t.value=s.remindAt||'19:00';
    for(const [id,p] of [['nat-lock-row','BiometricAuthNative'],['nat-priv-row','PrivacyScreen'],['nat-remind-row','LocalNotifications'],['nat-hap-row','Haptics']]){const e=$(id);if(e)e.classList.toggle('h',!this.natP(p))}
    const k=$('nat-keys');if(k)k.textContent=this.nkActive()?'Your API key is stored in the Android Keystore, not in the app\'s normal storage.':'Secure key storage is not available in this build.';
  },
  natAfterUnlock(){this.lkApplyPrivacy();this.rmPlanSoon();try{this.natRender()}catch(e){}},
  natBoot(){
    if(!this.isNative())return;
    const A=this.natP('App');try{if(A&&A.addListener)A.addListener('appStateChange',s=>this.natState(!!(s&&s.isActive)))}catch(e){}
    if(this.lkEnabled()){this.lkShow();this.lkNeedPrompt=true;this.lkApplyPrivacy();this.lkTry()}
    else{this.lkHide();this.nkLoad();this.natAfterUnlock()}
  }
});
