'use strict';
/* app methods: 12-app-sync (added onto the app object defined in 10-app.js) */
Object.assign(app,{
  /* ---------- backup, sync and offline ---------- */
  snapshot(){
    const d={...this.state};delete d.apiKey;delete d.keyVault;delete d.cached;delete d.sync;delete d.autoBackup;delete d.backupEnc;delete d.appLock;delete d.privacy;delete d.remindOn;delete d.remindAt;delete d.haptics;
    d.provs=Object.fromEntries(Object.entries(d.provs||{}).map(([k,v])=>[k,{model:v.model,base:v.base}]));
    return d;
  },
  snapHash(snap){const t=canon(snap);return hash(t)+':'+t.length},
  passphrase(){
    const el=$('sync-pass');if(el&&el.value)return el.value;
    try{return sessionStorage.getItem('certTerminalPass'+CT_PROF.sfx)||''}catch(e){return ''}
  },
  rememberPass(){
    try{if($('sync-remember').checked&&$('sync-pass').value)sessionStorage.setItem('certTerminalPass'+CT_PROF.sfx,$('sync-pass').value);else sessionStorage.removeItem('certTerminalPass'+CT_PROF.sfx);localStorage.removeItem('certTerminalPass')}catch(e){}
    this.renderBackup();
  },
  summ(p){return `XP ${p.xp}, streak ${p.streak||0}, ${p.completed||0} sessions, last active ${p.lastActive||'never'}`},
  busy(){return this.session&&this.session.active},
  applySnapshot(p){
    if(!p||typeof p.v!=='number'||typeof p.xp!=='number'||p.v<3)throw new Error('This is not a CERT//TERMINAL save.');
    const cur=this.state;
    this.state=Object.assign(DEFAULT_STATE(),p,{apiKey:cur.apiKey,provider:cur.provider,model:cur.model,baseUrl:cur.baseUrl,provs:cur.provs,cached:null,sync:cur.sync,autoBackup:cur.autoBackup,backupEnc:cur.backupEnc,keyVault:cur.keyVault},this.dvKeep(cur));this.dsUnblock();
    this.state.ptr=Object.assign({Mixed:0,'Security+':0,CCNA:0},p.ptr);
    this.rebuildPacks();this.save();this.updateAll();
  },
  async backupEnvelope(){
    const snap=this.snapshot(),pass=this.passphrase();
    return pass?await encryptJSON(snap,pass):{format:'cert-terminal-backup',v:1,enc:'none',at:new Date().toISOString(),data:snap};
  },
  async backupNow(){
    try{
      const env=await this.backupEnvelope();
      this.dlText(`cert-terminal-backup-${localDate()}.ctbak`,JSON.stringify(env));this.markBackup();this.save();
      toast(env.enc==='none'?'Backup saved (not encrypted: set a passphrase to encrypt). API keys are never included.':'Encrypted backup saved. Keep your passphrase safe.','g');
    }catch(e){toast('Backup failed: '+e.message,'red')}
  },
  restoreFile(e){
    const f=e.target.files[0];e.target.value='';if(!f)return;
    if(f.size>30e6){toast('That file is too large to be a backup.','red');return}
    const r=new FileReader();
    r.onload=async ev=>{
      try{
        const text=String(ev.target.result||'');let pass=this.passphrase();
        try{JSON.parse(text)}catch(x){throw new Error('The file is not valid JSON.')}
        if(JSON.parse(text).enc==='aes-gcm-pbkdf2'&&!pass)pass=prompt('This backup is encrypted. Enter its passphrase:')||'';
        await this.restoreText(text,pass);
      }catch(x){toast('Could not restore: '+x.message,'red')}
    };
    r.readAsText(f);
  },
  async restoreText(text,pass,silent){
    if(this.busy())throw new Error('Finish or pause your current session first.');
    const p=await openBackupText(text,pass);
    if(!silent&&!confirm(`Replace the progress on this device with this backup?\n\nBackup: ${this.summ(p)}\nThis device: ${this.summ(this.state)}\n\nYour API keys stay as they are.`))return false;
    this.dsStash('beforerestore');this.applySnapshot(p);toast('Backup restored.','g');this.showView('dash');return true;
  },
  /* automatic backup to a user-chosen file (File System Access API: Chrome/Edge) */
  async linkBackupFile(){
    if(!window.showSaveFilePicker){toast('This browser cannot keep a backup file linked (use Chrome or Edge). Use "Back up now" instead.','amber');return}
    try{
      const h=await window.showSaveFilePicker({suggestedName:'cert-terminal-backup.ctbak',types:[{description:'CERT//TERMINAL backup',accept:{'application/json':['.ctbak','.json']}}]});
      this.fileHandle=h;this.backupPerm=true;try{await idbSet('backupHandle'+CT_PROF.sfx,h)}catch(e){}
      this.state.autoBackup=true;this.state.backupEnc=!!this.passphrase();this.save();
      await this.writeBackupFile(true);
    }catch(e){if(e&&e.name!=='AbortError')toast('Could not link the file: '+e.message,'red')}
    this.renderBackup();
  },
  async unlinkBackupFile(){this.fileHandle=null;this.state.autoBackup=false;this.state.backupEnc=false;try{await idbDel('backupHandle'+CT_PROF.sfx)}catch(e){}this.save();this.renderBackup()},
  async loadBackupHandle(){
    if(!this.state.autoBackup||this.fileHandle)return;
    try{this.fileHandle=(await idbGet('backupHandle'+CT_PROF.sfx))||null}catch(e){this.fileHandle=null}
    if(!this.fileHandle){this.state.autoBackup=false;this.save()}else await this.checkBackupPerm(false);
    this.renderBackup();
  },
  async checkBackupPerm(ask){
    const h=this.fileHandle;if(!h)return false;
    if(!h.queryPermission){this.backupPerm=true;return true}
    let p=await h.queryPermission({mode:'readwrite'});
    if(p!=='granted'&&ask)p=await h.requestPermission({mode:'readwrite'});
    this.backupPerm=p==='granted';return this.backupPerm;
  },
  async resumeBackup(){if(await this.checkBackupPerm(true))await this.writeBackupFile(true);this.renderBackup()},
  scheduleBackup(){clearTimeout(this.bkT);this.bkT=setTimeout(()=>this.writeBackupFile(false),4000)},
  async writeBackupFile(manual){
    const h=this.fileHandle;if(!h||this.bkBusy)return;
    try{
      if(this.state.backupEnc&&!this.passphrase()){this.bkErr='Enter your passphrase to continue the encrypted auto-backup.';return}
      if(!(await this.checkBackupPerm(!!manual))){this.bkErr='Permission needed: press Resume.';return}
      this.bkBusy=true;
      const env=await this.backupEnvelope(),w=await h.createWritable();
      await w.write(JSON.stringify(env));await w.close();
      this.bkAt=new Date();this.bkErr='';this.markBackup();
    }catch(e){this.bkErr=e.message}
    finally{this.bkBusy=false;this.renderBackup()}
  },
  /* cloud sync through the user's own Worker (end-to-end encrypted) */
  syncCfg(){
    const p=(this.state.provs||{}).proxy||{},base=String(p.base||'').replace(/\/+$/,'');
    return base&&p.key&&p.key!==NO_KEY?{url:base+'/sync',code:p.key}:null;
  },
  async syncReq(method,body){
    const c=this.syncCfg(),ctl=new AbortController(),to=setTimeout(()=>ctl.abort(),30000);
    try{
      const r=await fetch(c.url,{method,headers:{Authorization:'Bearer '+c.code,'Content-Type':'application/json'},body:body?JSON.stringify(body):undefined,signal:ctl.signal});
      let j=null;try{j=await r.json()}catch(e){}
      return{status:r.status,json:j};
    }catch(e){throw new Error(e&&e.name==='AbortError'?'Sync timed out.':'Could not reach your sync server. Check the proxy URL and your connection.')}
    finally{clearTimeout(to)}
  },
  markSynced(rev,hash){const sy=this.state.sync||(this.state.sync={rev:0,hash:'',at:'',auto:false});sy.rev=rev;sy.hash=hash;sy.at=new Date().toISOString();this.save()},
  async syncPush(snap,lh,expect,pass){
    const blob=await encryptJSON(snap,pass),r=await this.syncReq('PUT',{expectRev:expect,blob});
    if(r.status===409)throw new Error('The cloud copy changed while syncing. Run Sync again.');
    if(r.status!==200||!r.json)throw new Error(syncHttpErr(r));
    this.markSynced(r.json.rev,lh);
  },
  async syncNow(auto){
    if(this.syncBusy)return;
    const say=(m,k)=>{this.syncMsg=m;if(!auto||k==='red')toast(m,k||'g');this.renderBackup()};
    const cfg=this.syncCfg(),pass=this.passphrase();
    if(!cfg){if(!auto)say('Set up the "My own proxy" provider first (Base URL and access code).','amber');return}
    if(!pass){if(!auto)say('Enter your sync passphrase first. It encrypts your data before it leaves this device.','amber');return}
    this.syncBusy=true;
    try{
      const snap=this.snapshot(),lh=this.snapHash(snap),sy=this.state.sync||(this.state.sync={rev:0,hash:'',at:'',auto:false});
      const pristine=!sy.hash&&!this.state.xp&&!this.state.completed&&!(this.state.log||[]).length;
      const dirty=lh!==sy.hash&&!pristine;
      const g=await this.syncReq('GET');
      if(g.status===404){await this.syncPush(snap,lh,0,pass);say('Uploaded. Your progress is now in the cloud (encrypted).');return}
      if(g.status!==200||!g.json)throw new Error(syncHttpErr(g));
      const rem=g.json;
      if(rem.rev===sy.rev){
        if(!dirty){sy.at=new Date().toISOString();this.save();say('Already in sync.');return}
        await decryptEnvelope(rem.blob,pass); // a wrong passphrase must never overwrite a cloud copy other devices can read
        await this.syncPush(snap,lh,rem.rev,pass);say('Synced: uploaded your latest progress.');return;
      }
      const rp=await decryptEnvelope(rem.blob,pass);
      const pull=()=>{
        if(this.busy())throw new Error('Finish or pause your session, then sync again.');
        this.dsStash('presync');this.applySnapshot(rp);this.markSynced(rem.rev,this.snapHash(this.snapshot()));
      };
      if(!dirty){pull();say('Synced: downloaded newer progress from the cloud.');return}
      if(auto){say('Conflict: this device and the cloud both changed. Open Settings → Sync now to choose.','amber');return}
      const useCloud=confirm(`Both this device and the cloud have changes.\n\nCloud: ${this.summ(rp)}\nThis device: ${this.summ(snap)}\n\nOK = replace this device with the cloud copy (a recovery copy of this device is kept).\nCancel = keep this device and overwrite the cloud.`);
      if(useCloud){pull();say('Replaced this device with the cloud copy.')}
      else{await this.syncPush(snap,lh,rem.rev,pass);say('Kept this device and overwrote the cloud copy.')}
    }catch(e){say('Sync failed: '+e.message,'red')}
    finally{this.syncBusy=false}
  },
  setAutoSync(){const sy=this.state.sync||(this.state.sync={rev:0,hash:'',at:'',auto:false});sy.auto=$('sync-auto').checked;this.save();if(sy.auto&&!this.passphrase())toast('Tick "Remember on this device" so auto-sync can use your passphrase.','amber')},
  renderBackup(){
    const f=$('bk-file-status'),s=$('bk-sync-status');if(!f||!s)return;
    const st=this.state,linked=!!this.fileHandle;
    f.textContent=linked?(this.bkErr?'⚠ '+this.bkErr:this.bkAt?'✓ Auto-backup on. Last written '+this.bkAt.toLocaleTimeString()+(st.backupEnc?' (encrypted).':' (not encrypted).'):'Auto-backup is linked.'):(st.autoBackup?'Linked file found; press Resume to allow access.':'No file linked.');
    $('bk-resume').classList.toggle('h',!linked||this.backupPerm!==false);
    $('bk-unlink').classList.toggle('h',!linked);
    const cfg=this.syncCfg(),sy=st.sync||{};
    s.textContent=(this.syncMsg?this.syncMsg+' ':'')+(cfg?(sy.at?'Last sync: '+new Date(sy.at).toLocaleString()+'.':'Not synced yet.'):'Needs the "My own proxy" provider (Base URL and access code).');
    const a=$('sync-auto');if(a)a.checked=!!sy.auto;
  },
});
