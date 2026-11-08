'use strict';
/* 31-data-safety: protects saved progress.
   - A damaged or unreadable save is never overwritten: the raw text is kept and the user is told.
   - A rolling previous copy (certTerminalState.prev) is used to recover automatically.
   - Failed saves (storage full or blocked) are reported instead of swallowed.
   - A save written by a newer app version is preserved and flagged.
   Keys: certTerminalState (live), .prev (last good, rotated at most every 2 minutes), .corrupt (unreadable raw text), .newer. */
const DS_KEY=CT_PROF.key,DS_ROT_MS=120000;
Object.assign(app,{
  dsBlocked:false,dsLastRot:0,dsErrN:0,dsWarned:false,
  dsGet(k){try{return localStorage.getItem(k)}catch(e){return null}},
  dsSet(k,v){try{localStorage.setItem(k,v);return true}catch(e){return false}},
  dsParse(raw){try{const p=JSON.parse(raw);return p&&typeof p==='object'&&typeof p.v==='number'&&typeof p.xp==='number'?p:null}catch(e){return null}},
  /* ONE validation boundary for saved state: local load, import, recovery copy, backup restore and decrypted sync payload all pass through here.
     Returns a cleaned shallow copy (parse into a temp value, commit only after this returns) or throws an Error with a user-readable reason. */
  dsValidate(p){
    const isObj=x=>!!x&&typeof x==='object'&&!Array.isArray(x),bad=m=>{throw new Error(m)};
    if(!isObj(p)||typeof p.v!=='number'||!Number.isFinite(p.xp))bad('This is not a CERT//TERMINAL save.');
    if(p.v>DEFAULT_STATE().v)bad('This save is from a newer version of the app (v'+p.v+'). Update the app first; nothing was changed.');
    if(p.v<3)bad('This save is too old to import (v'+p.v+').');
    const d=DEFAULT_STATE(),o={...p};
    if(p.track==null||p.track==='')o.track='Mixed';
    else if(p.track!=='Mixed'&&!(typeof p.track==='string'&&Object.prototype.hasOwnProperty.call(TRACK_META,p.track)))bad('This save uses an unknown track ("'+String(p.track).slice(0,40)+'"). Nothing was changed.');
    if(p.myCerts!=null){
      if(!Array.isArray(p.myCerts))bad('Field "myCerts" is damaged (expected a list).');
      const known=EXAM_TRACKS(),unk=p.myCerts.find(c=>typeof c!=='string'||!known.includes(c));
      if(unk!==undefined)bad('This save lists an unknown certification ("'+String(unk).slice(0,40)+'"). Nothing was changed.');
      o.myCerts=[...new Set(p.myCerts)];
    }
    for(const k of ['done','domains','sr','ach','lessons','hist','lv','aqs','examDates','qbank','qs','ptr','ui','ios','drillXp','packQ','mocks']){
      if(o[k]==null)o[k]=d[k]??{};else if(!isObj(o[k]))bad('Field "'+k+'" is damaged (expected an object).');
    }
    for(const k of ['log','seen','notes','flagged','hidden','exams','packs','myCerts','aiq']){
      if(o[k]==null)o[k]=[];else if(!Array.isArray(o[k]))bad('Field "'+k+'" is damaged (expected a list).');
    }
    // Drop rows that would crash rendering or scoring instead of rejecting a whole backup over one bad row.
    const num=x=>typeof x==='number'&&Number.isFinite(x),day=x=>typeof x==='string'&&/^\d{4}-\d{2}-\d{2}$/.test(x),keep=(m,f)=>Object.fromEntries(Object.entries(m).filter(([k,v])=>f(v,k)));
    o.sr=keep(o.sr,v=>isObj(v)&&isObj(v.data)&&(typeof v.data.question==='string'||typeof v.data.front==='string')&&day(v.due));
    o.sr=Object.fromEntries(Object.entries(o.sr).map(([k,v])=>[k,{...v,box:num(v.box)?v.box:0}]));
    o.domains=keep(o.domains,v=>isObj(v)&&num(v.correct)&&num(v.total));
    o.hist=keep(o.hist,v=>isObj(v)&&num(v.n)&&num(v.c));o.hist=Object.fromEntries(Object.entries(o.hist).map(([k,v])=>[k,{...v,rd:isObj(v.rd)?v.rd:{}}]));
    o.lv=keep(o.lv,num);o.examDates=keep(o.examDates,day);o.qbank=keep(o.qbank,isObj);
    o.log=o.log.filter(isObj);
    // AI-question cache: same shape cleanMCQ() demands. A bad entry is a regenerable cache row, so drop it (progress is untouched) and count it.
    const str=x=>typeof x==='string',aq=e=>isObj(e)&&str(e.q)&&e.q&&Array.isArray(e.o)&&e.o.length>=2&&e.o.every(str)&&Number.isInteger(e.a)&&e.a>=0&&e.a<e.o.length&&str(e.cp)&&str(e.ob);
    o.mocks=keep(o.mocks,v=>isObj(v)&&num(v.n)&&Array.isArray(v.ids)&&v.ids.every(str)&&Array.isArray(v.pbq)&&v.pbq.every(str));
    o.aiq=o.aiq.filter(aq).map(e=>({...e,d:str(e.d)?e.d:'',why:str(e.why)?e.why:'',w:Array.isArray(e.w)?e.w:[]}));
    this.dsDropped={aiq:p.aiq==null?0:p.aiq.length-o.aiq.length};
    o.aqs=keep(o.aqs,v=>isObj(v)&&num(v.n)&&num(v.c));
    o.exams=o.exams.filter(e=>isObj(e)&&typeof e.track==='string'&&num(e.pct)&&num(e.n)&&num(e.secs)).map(e=>({...e,by:isObj(e.by)?keep(e.by,v=>Array.isArray(v)&&v.length===2&&num(v[0])&&num(v[1])):{}}));
    return o;
  },
  /* called when loadState() throws: keep the evidence, try the previous copy, otherwise block saving */
  dsLoadFailed(err){
    const raw=this.dsGet(DS_KEY);
    if(raw)this.dsSet(DS_KEY+'.corrupt',raw);
    let prev=this.dsGet(DS_KEY+'.prev'),p=prev&&this.dsParse(prev);if(p)try{p=this.dsValidate(p)}catch(e){p=null}
    if(p){
      this.state=Object.assign(DEFAULT_STATE(),p);
      this.dsRecovered=true;
      setTimeout(()=>{try{toast('Your latest save could not be read. Recovered the previous copy; a few recent answers may be missing.','amber')}catch(e){}},300);
      return;
    }
    this.state=DEFAULT_STATE();this.state.seenWelcome=true;
    if(raw){this.dsBlocked=true}
  },
  /* newer app version wrote this save: keep a copy so nothing is lost if the user downgrades */
  dsCheckNewer(p){
    if(p&&typeof p.v==='number'&&p.v>3){const raw=this.dsGet(DS_KEY);if(raw)this.dsSet(DS_KEY+'.newer',raw);setTimeout(()=>{try{toast('This save came from a newer version of the app. A copy was kept.','amber')}catch(e){}},300)}
  },
  dsWrite(){
    if(this.dsBlocked)return false;
    let json;try{json=this.dsSerialize()}catch(e){return this.dsFail(e)}
    this.dsReseal();this.dsKeyWarn();if(this.nkSync)this.nkSync();
    const now=Date.now();
    if(now-this.dsLastRot>DS_ROT_MS){
      const cur=this.dsGet(DS_KEY);
      if(cur&&cur!==json&&this.dsParse(cur)){this.dsSet(DS_KEY+'.prev',cur)}
      this.dsLastRot=now;
    }
    if(this.dsSet(DS_KEY,json)){this.dsErrN=0;this.dsPersist();return true}
    return this.dsFail();
  },
  dsFail(){
    this.dsErrN++;
    if(!this.dsWarned||this.dsErrN%25===0){this.dsWarned=true;try{toast('Could not save your progress (storage full or blocked). Back it up now in Settings.','red')}catch(e){}}
    return false;
  },
  /* an explicit import, restore or sync pull replaces the state on purpose, so saving is allowed again */
  dsUnblock(){this.dsBlocked=false},
  dsBanner(){
    if(this.keyLocked&&!this.dsBlocked)return`<div class="box amber mb" role="status"><h2>Your AI key is locked</h2><p class="small">The app works offline with the built-in questions. Enter your key passphrase to use AI features this session.</p><div class="row"><input type="password" id="dsu-dash" class="grow" placeholder="Key passphrase" autocomplete="current-password" aria-label="Key passphrase"><button class="btn" data-click="app.dsUnlock('dsu-dash')">Unlock</button></div></div>`;
    if(!this.dsBlocked)return'';
    return`<div class="box red mb" role="alert"><h2>Your saved progress could not be read</h2><p class="small">The app did not overwrite it. A copy of the unreadable data was kept on this device. You can download it, restore a backup in Settings, or start fresh.</p><div class="row"><button class="btn" data-click="app.dsDownloadCorrupt()">Download the damaged copy</button><button class="btn red" data-click="app.dsStartFresh()">Start fresh</button></div></div>`;
  },
  dsDownloadCorrupt(){
    const raw=this.dsGet(DS_KEY+'.corrupt')||this.dsGet(DS_KEY)||'';
    try{this.dlText('cert-terminal-damaged-save.txt',raw,'text/plain')}catch(e){toast('Could not create the download.','red')}
  },
  dsStartFresh(){
    if(!confirm('Start with empty progress? The damaged copy stays on this device until you reset all data.'))return;
    this.dsBlocked=false;this.save();this.renderDash();this.openSetup();
  },
  /* a safety copy of this device's data before sync, restore or import replaces it */
  dsStash(kind){try{this.dsSet(DS_KEY+'.'+kind,this.dsSerialize())}catch(e){}},
  dsKinds:[['prev','Previous save'],['presync','Before the last cloud sync'],['beforerestore','Before the last restore']],
  dsRenderRecovery(){
    const el=document.getElementById('ds-recovery');if(!el)return;
    const rows=[];
    for(const [k,label] of this.dsKinds){
      const p=this.dsParse(this.dsGet(DS_KEY+'.'+k));if(!p)continue;
      rows.push(`<div class="row small"><span class="grow">${esc(label)}: ${esc(String(p.xp))} XP, streak ${esc(String(p.streak||0))}</span><button class="btn sm" data-click="app.dsRestore('${k}')">Restore</button></div>`);
    }
    const bad=this.dsGet(DS_KEY+'.corrupt');
    if(bad)rows.push(`<div class="row small"><span class="grow">Unreadable save kept for inspection</span><button class="btn sm" data-click="app.dsDownloadCorrupt()">Download</button></div>`);
    el.innerHTML=rows.length?`<label class="mt">Recovery copies on this device</label>${rows.join('')}<p class="tiny dim">The app keeps these automatically. Restoring first saves your current progress as a recovery copy.</p>`:'';
  },
  dsRestore(kind){
    let p=this.dsParse(this.dsGet(DS_KEY+'.'+kind));if(p)try{p=this.dsValidate(p)}catch(e){toast('That copy cannot be restored: '+e.message,'red');return}if(!p){toast('That copy is no longer readable.','red');return}
    if(this.busy&&this.busy()){toast('Finish or pause your session first.','amber');return}
    if(!confirm('Replace your current progress with this copy? Your current progress is saved as a recovery copy first.'))return;
    const cur=this.state;if(!this.dsBlocked)this.dsStash('beforerestore');
    this.state=Object.assign(DEFAULT_STATE(),p,{apiKey:cur.apiKey,provider:cur.provider,model:cur.model,baseUrl:cur.baseUrl,provs:cur.provs,cached:null,sync:cur.sync,autoBackup:cur.autoBackup,backupEnc:cur.backupEnc,keyVault:cur.keyVault},this.dvKeep(cur));
    this.dsUnblock();this.dsLastRot=Date.now();this.save();this.updateAll();this.dsRenderRecovery();toast('Restored.','g');
  },
  /* ask the browser not to evict our storage; once per session, only after the user has real progress */
  dsPersist(){
    if(this.dsPersistAsked||!(this.state.xp>0))return;this.dsPersistAsked=true;
    try{if(navigator.storage&&navigator.storage.persisted)navigator.storage.persisted().then(ok=>{if(!ok&&navigator.storage.persist)navigator.storage.persist().catch(()=>{})}).catch(()=>{})}catch(e){}
  },
  /* ---- optional API key vault: keys reach disk only as an AES-GCM envelope derived from a passphrase ---- */
  keyLocked:false,vaultPass:'',dsKeysJson:'',dsSealing:false,dsLockWarned:false,
  dsStripKey(k){return(!k||k===NO_KEY)?(k||''):''},
  dsSerialize(){
    const s=this.state;if(!(s.keyVault||this.nkActive()))return JSON.stringify(s);
    const c={...s,apiKey:this.dsStripKey(s.apiKey)};
    c.provs=Object.fromEntries(Object.entries(s.provs||{}).map(([k,v])=>[k,{...v,key:this.dsStripKey(v&&v.key)}]));
    return JSON.stringify(c);
  },
  dsPayload(){const s=this.state,o={apiKey:(s.apiKey&&s.apiKey!==NO_KEY)?s.apiKey:'',provs:{}};for(const [k,v] of Object.entries(s.provs||{}))if(v&&v.key&&v.key!==NO_KEY)o.provs[k]=v.key;return o},
  dsAfterLoad(){if(this.state.keyVault){this.keyLocked=true;this.vaultPass='';const s=this.state;s.apiKey=this.dsStripKey(s.apiKey);for(const v of Object.values(s.provs||{}))if(v)v.key=this.dsStripKey(v.key)}},
  /* a real key typed while the vault is locked is never written (dsSerialize strips it), so say so once */
  dsKeyWarn(){
    if(!this.keyLocked||this.dsLockWarned)return;
    const s=this.state,real=k=>!!k&&k!==NO_KEY;
    if(real(s.apiKey)||Object.values(s.provs||{}).some(v=>v&&real(v.key))){this.dsLockWarned=true;try{toast('Your API key vault is locked, so a key typed now will not be kept. Unlock it first (Settings), then enter the key.','amber')}catch(e){}}
  },
  async dsReseal(){
    if(this.dsSealing||!this.state.keyVault||!this.vaultPass)return;
    const kj=JSON.stringify(this.dsPayload());if(kj===this.dsKeysJson)return;
    this.dsSealing=true;
    try{this.state.keyVault=await encryptJSON(JSON.parse(kj),this.vaultPass);this.dsKeysJson=kj;this.dsWrite()}
    catch(e){try{toast('Could not update the protected key: '+e.message,'red')}catch(x){}}
    finally{this.dsSealing=false}
  },
  /* copies made before protection was switched on may hold the plain key: strip it from each, drop unreadable ones */
  dsScrubCopies(){
    for(const k of ['prev','presync','beforerestore','newer']){
      const raw=this.dsGet(DS_KEY+'.'+k);if(!raw)continue;
      const p=this.dsParse(raw);if(!p){try{localStorage.removeItem(DS_KEY+'.'+k)}catch(e){}continue}
      p.apiKey=this.dsStripKey(p.apiKey);for(const v of Object.values(p.provs||{}))if(v)v.key=this.dsStripKey(v.key);
      this.dsSet(DS_KEY+'.'+k,JSON.stringify(p));
    }
    try{localStorage.removeItem(DS_KEY+'.corrupt')}catch(e){}
  },
  async dsLockKey(){
    const a=$('dsl-1'),b=$('dsl-2');if(!a||!b)return;
    if(this.state.keyVault){toast('Your key is already protected.','amber');return}
    if(a.value.length<8){toast('Use a passphrase of at least 8 characters.','amber');return}
    if(a.value!==b.value){toast('The two passphrases do not match.','amber');return}
    const pl=this.dsPayload();if(!pl.apiKey&&!Object.keys(pl.provs).length){toast('Save an API key first, then lock it.','amber');return}
    try{
      const env=await encryptJSON(pl,a.value);
      this.state.keyVault=env;this.vaultPass=a.value;this.dsKeysJson=JSON.stringify(pl);this.keyLocked=false;
      this.dsScrubCopies();this.save();this.dsRenderKeyLock();toast('API key protected. It is stored encrypted; you will unlock it with this passphrase.','g');
    }catch(e){toast('Could not protect the key: '+e.message,'red')}
  },
  async dsUnlock(id){
    const el=$(id);const pass=el?el.value:'';if(!pass){toast('Enter the key passphrase.','amber');return}
    try{
      const pl=await decryptEnvelope(this.state.keyVault,pass),s=this.state;
      s.apiKey=pl.apiKey||s.apiKey;for(const [k,v] of Object.entries(pl.provs||{})){if(!s.provs)s.provs={};s.provs[k]=Object.assign({},s.provs[k],{key:v})}
      if(!s.apiKey&&s.provs[s.provider])s.apiKey=s.provs[s.provider].key||'';
      this.vaultPass=pass;this.dsKeysJson=JSON.stringify(this.dsPayload());this.keyLocked=false;
      this.dsRenderKeyLock();try{this.fillSettings()}catch(e){}this.renderDash();toast('API key unlocked for this session.','g');
    }catch(e){toast('Wrong passphrase, or the protected key is damaged.','red')}
  },
  dsRemoveLock(){
    if(!this.state.keyVault)return;
    if(this.keyLocked){toast('Unlock the key first.','amber');return}
    if(!confirm('Remove the passphrase protection? Your API key will be stored unencrypted on this device again.'))return;
    delete this.state.keyVault;this.vaultPass='';this.dsKeysJson='';this.save();this.dsRenderKeyLock();toast('Protection removed.','g');
  },
  dsRenderKeyLock(){
    const el=document.getElementById('ds-keylock');if(!el)return;
    const st=this.state;
    if(this.nkActive()){el.innerHTML='<label class="mt">API key storage</label><p class="tiny dim">In the Android app your key is stored in the Android Keystore (encrypted, hardware-backed where the phone supports it) and is never written to the app\'s normal storage. No passphrase needed.</p>';return}
    if(!st.keyVault)el.innerHTML=`<label class="mt">Protect my API key (optional)</label><p class="tiny dim">By default the key is stored unencrypted in this browser. A passphrase stores it encrypted instead; you enter it once per session to use AI. If you forget it, just enter the key again.</p><div class="row"><input type="password" id="dsl-1" class="grow" placeholder="Passphrase (8+ characters)" autocomplete="new-password" aria-label="Passphrase"><input type="password" id="dsl-2" class="grow" placeholder="Repeat passphrase" autocomplete="new-password" aria-label="Repeat passphrase"></div><div class="row mt"><button class="btn sm" data-click="app.dsLockKey()">Protect key</button></div>`;
    else if(this.keyLocked)el.innerHTML=`<label class="mt">API key is locked</label><div class="row"><input type="password" id="dsu-set" class="grow" placeholder="Key passphrase" autocomplete="current-password" aria-label="Key passphrase"><button class="btn sm" data-click="app.dsUnlock('dsu-set')">Unlock</button></div>`;
    else el.innerHTML=`<label class="mt">API key is protected</label><p class="tiny dim">Stored encrypted. It is unlocked for this session.</p><div class="row"><button class="btn sm" data-click="app.dsRemoveLock()">Remove protection</button></div>`;
  },
  /* wipe every copy, including the rolling and damaged ones (they can hold the API key) */
  dsWipeAll(){['','.prev','.corrupt','.newer','.presync','.beforerestore'].forEach(s=>{try{localStorage.removeItem(DS_KEY+s)}catch(e){}})}
});
