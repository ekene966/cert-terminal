'use strict';
/* 38-profiles: sign-in overlay and the Profile card in Settings (registry and storage keys come from js/00-profile.js).
   Switching reloads the page so no state from one profile can leak into another. */
const PF_MIN_PIN=4,PF_ITER=150000;
const pfHex=u=>[...u].map(b=>b.toString(16).padStart(2,'0')).join('');
const pfBytes=h=>new Uint8Array((h.match(/../g)||[]).map(x=>parseInt(x,16)));
async function pfHash(pin,saltHex){
  const k=await crypto.subtle.importKey('raw',new TextEncoder().encode(pin),'PBKDF2',false,['deriveBits']);
  return pfHex(new Uint8Array(await crypto.subtle.deriveBits({name:'PBKDF2',salt:pfBytes(saltHex),iterations:PF_ITER,hash:'SHA-256'},k,256)));
}
Object.assign(app,{
  pfReg(){return CT_PROF.reg},
  pfCur(){return CT_PROF.cur},
  pfById(id){return CT_PROF.reg.list.find(p=>p.id===id)},
  pfCanPin(){return !!(window.crypto&&crypto.subtle)},
  pfInit(){this.pfSigninRender();this.pfRender();this.pfJoinBoot()},
  /* ---- sign-in overlay ---- */
  pfSigninRender(){
    const box=$('signin-list');if(!box)return;this.pfPending=null;
    box.innerHTML=CT_PROF.reg.list.map(p=>`<button class="btn lg block" data-click="app.pfPick('${p.id}')"><b>${esc(p.name)}</b>${p.pin?' <span class="tiny dim">PIN</span>':''}${p.id===CT_PROF.cur.id?' <span class="tiny dim">last used</span>':''}</button>`).join('');
    const pin=$('signin-pin-row');if(pin)pin.classList.add('h');const m=$('signin-msg');if(m)m.textContent='';
  },
  pfPick(id){
    const p=this.pfById(id);if(!p)return;
    if(p.pin&&sessionStorage.getItem('ctOk')!==id){
      this.pfPending=id;$('signin-pin-row').classList.remove('h');$('signin-who').textContent=`PIN for ${p.name}`;const i=$('signin-pin');i.value='';i.focus();$('signin-msg').textContent='';return;
    }
    this.pfEnter(id);
  },
  async pfPinSubmit(){
    const id=this.pfPending,p=id&&this.pfById(id),m=$('signin-msg');if(!p||!p.pin)return;
    if(Date.now()<(this.pfWait||0)){m.textContent='Too many tries. Wait a few seconds.';return}
    let good=false;try{good=(await pfHash($('signin-pin').value,p.pin.s))===p.pin.h}catch(e){}
    if(good){this.pfFails=0;try{sessionStorage.setItem('ctOk',id)}catch(e){}this.pfEnter(id);return}
    this.pfFails=(this.pfFails||0)+1;if(this.pfFails>=5){this.pfWait=Date.now()+30000;this.pfFails=0}
    m.textContent='That PIN is not right.';$('signin-pin').value='';
  },
  pfEnter(id){
    try{sessionStorage.setItem('ctPicked','1')}catch(e){}
    if(id!==CT_PROF.reg.active){CT_PROF.reg.active=id;CT_PROF.save();location.reload();return}
    document.documentElement.removeAttribute('data-signin');
  },
  pfSignOut(){try{sessionStorage.removeItem('ctPicked');sessionStorage.removeItem('ctOk')}catch(e){}location.reload()},
  /* ---- Settings card ---- */
  pfRender(){
    const b=$('pf-body');if(!b)return;
    const cur=CT_PROF.cur,list=CT_PROF.reg.list,can=this.pfCanPin(),multi=list.length>1;
    b.innerHTML=`<p class="small dim">Each profile keeps its own progress, settings, API key and backups on this device. Use one per person.</p>
      <label class="row-field">Profile name <input id="pf-name" value="${esc(cur.name)}" maxlength="24" data-change="app.pfRename(this.value)"></label>
      <div class="mt"><b class="small">Profiles on this device</b>${list.map(p=>`<div class="row small mt"><span class="grow">${esc(p.name)}${p.id===cur.id?' <span class="tag">in use</span>':''}${p.pin?' <span class="tiny dim">PIN</span>':''}</span>${p.id===cur.id?'':`<button class="btn sm" data-click="app.pfSwitch('${p.id}')">Switch</button><button class="btn sm red" data-click="app.pfDelete('${p.id}')" aria-label="Delete profile ${esc(p.name)}">Delete</button>`}</div>`).join('')}</div>
      <div class="row mt"><input id="pf-new" placeholder="New profile name" maxlength="24" aria-label="New profile name"><button class="btn cyan" data-click="app.pfAdd()">Add profile</button></div>
      <div class="mt"><b class="small">PIN for this profile</b>${can?`<p class="tiny dim">A PIN keeps other people on a shared device out of your profile. It does not encrypt your data, so it is not protection against someone with access to the device's files.</p>
        <div class="row"><input id="pf-pin1" type="password" autocomplete="new-password" placeholder="New PIN (${PF_MIN_PIN}+ characters)" aria-label="New PIN"><input id="pf-pin2" type="password" autocomplete="new-password" placeholder="Repeat PIN" aria-label="Repeat PIN"></div>
        <div class="row mt"><button class="btn" data-click="app.pfSetPin()">${cur.pin?'Change PIN':'Set PIN'}</button>${cur.pin?'<button class="btn" data-click="app.pfClearPin()">Remove PIN</button>':''}</div>`:'<p class="tiny dim">PINs need a secure (https) connection and are not available here.</p>'}</div>
      <details class="row-disc mt"><summary>Restore from cloud (new device)</summary><div class="disc-body"><p class="tiny dim">Use the proxy URL, access code and passphrase you set up for Cloud sync on your other device. Nothing is changed until the server confirms a copy exists and your passphrase opens it.</p>
        <label class="row-field">Proxy URL <input id="pf-rs-url" type="url" placeholder="https://…" autocomplete="off" spellcheck="false"></label>
        <label class="row-field">Access code <input id="pf-rs-code" type="password" autocomplete="off"></label>
        <label class="row-field">Sync passphrase <input id="pf-rs-pass" type="password" autocomplete="off"></label>
        <label class="row-field">Profile name <input id="pf-rs-name" value="Synced" maxlength="24"></label>
        <div class="row mt"><button class="btn cyan" data-click="app.pfRestore()" id="pf-rs-btn">Restore my progress</button></div><p id="pf-rs-msg" class="small" role="status"></p></div></details>
      <div class="row mt">${multi||cur.pin?'<button class="btn" data-click="app.pfSignOut()">Sign out</button>':''}<button class="btn" data-click="app.exportData()">Export this profile</button>${multi?`<button class="btn red" data-click="app.pfDelete('${cur.id}')">Delete this profile</button>`:''}</div>`;
  },
  pfRename(v){const n=String(v||'').trim().slice(0,24);if(!n){toast('A profile needs a name.','amber');this.pfRender();return}CT_PROF.cur.name=n;CT_PROF.save();this.pfRender();toast('Renamed.','g')},
  pfAdd(){
    const n=String($('pf-new').value||'').trim().slice(0,24);if(!n){toast('Type a name for the new profile.','amber');return}
    if(CT_PROF.reg.list.length>=8){toast('Up to 8 profiles per device.','amber');return}
    if(CT_PROF.reg.list.some(p=>p.name.toLowerCase()===n.toLowerCase())){toast('That name is already used.','amber');return}
    let id;do{id=Math.random().toString(36).slice(2,8)}while(!/^[a-z0-9]{3,12}$/.test(id)||this.pfById(id)||id==='p1');
    CT_PROF.reg.list.push({id,name:n,created:Date.now()});if(!CT_PROF.save()){CT_PROF.reg.list.pop();toast('Could not save the profile (storage full or blocked).','red');return}
    this.pfRender();toast(`Added ${n}. Tap Switch to use it.`,'g');
  },
  pfSwitch(id){const p=this.pfById(id);if(!p)return;this.save();CT_PROF.reg.active=id;CT_PROF.save();try{sessionStorage.setItem('ctPicked','1');if(p.pin)sessionStorage.removeItem('ctOk')}catch(e){}location.reload()},
  async pfSetPin(){
    const a=$('pf-pin1').value,b=$('pf-pin2').value;
    if(a.length<PF_MIN_PIN){toast(`Use at least ${PF_MIN_PIN} characters.`,'amber');return}
    if(a!==b){toast('The two PINs do not match.','amber');return}
    try{const s=pfHex(crypto.getRandomValues(new Uint8Array(16)));CT_PROF.cur.pin={s,h:await pfHash(a,s)};CT_PROF.save();try{sessionStorage.setItem('ctOk',CT_PROF.cur.id)}catch(e){}this.pfRender();toast('PIN set for this profile.','g')}
    catch(e){toast('Could not set a PIN here.','red')}
  },
  pfClearPin(){if(!confirm('Remove the PIN from this profile?'))return;delete CT_PROF.cur.pin;CT_PROF.save();this.pfRender();toast('PIN removed.','g')},
  /* wipe every stored copy of one profile; the last remaining profile cannot be deleted (use Erase all data instead) */
  pfWipeKeys(id){
    ['','.prev','.corrupt','.newer','.presync','.beforerestore'].forEach(s=>{try{localStorage.removeItem(CT_PROF.keyOf(id)+s)}catch(e){}});
    try{idbDel('backupHandle'+CT_PROF.sfxOf(id)).catch(()=>{})}catch(e){}
    try{sessionStorage.removeItem('certTerminalPass'+CT_PROF.sfxOf(id))}catch(e){}
    try{const P=this.natP&&this.isNative&&this.isNative()?this.natP('SecureStorage'):null;if(P){const r=P.internalRemoveItem({prefixedKey:'ct_keys'+CT_PROF.sfxOf(id),sync:false});if(r&&r.catch)r.catch(()=>{})}}catch(e){}
  },
  /* ---- restore from the cloud (the user's own Worker keeps one end-to-end encrypted copy per access code) ---- */
  pfRsMsg(m,bad){const e=$('pf-rs-msg');if(e){e.textContent=m;e.className='small '+(bad?'r':'g')}},
  pfPristine(){const s=this.state;return !s.xp&&!s.completed&&!(s.log||[]).length&&!(s.sync&&s.sync.hash)},
  async pfRestore(){
    const base=String($('pf-rs-url').value||'').trim().replace(/\/+$/,''),code=String($('pf-rs-code').value||'').trim(),pass=$('pf-rs-pass').value,bad=m=>this.pfRsMsg(m,true);
    if(!/^https:\/\/[^\s"'<>]{4,300}$/.test(base))return bad('Enter your proxy URL; it must start with https://');
    if(!code||code.length>200)return bad('Enter your access code.');
    if(!pass)return bad('Enter your sync passphrase.');
    const btn=$('pf-rs-btn');btn.disabled=true;this.pfRsMsg('Checking the cloud…');
    try{
      const ctl=new AbortController(),to=setTimeout(()=>ctl.abort(),30000);let r,j=null;
      try{r=await fetch(base+'/sync',{headers:{Authorization:'Bearer '+code},signal:ctl.signal});try{j=await r.json()}catch(e){}}
      catch(e){return bad(e&&e.name==='AbortError'?'The server took too long to answer.':'Could not reach that server. Check the URL and your connection.')}
      finally{clearTimeout(to)}
      if(r.status===401||r.status===403)return bad('The server did not accept that access code.');
      if(r.status===404)return bad('No cloud copy exists for that access code yet. On your other device open Settings, Cloud sync, and press Sync now first.');
      if(r.status!==200||!j||!j.blob)return bad('The server answered with an unexpected response ('+r.status+').');
      try{await decryptEnvelope(j.blob,pass)}catch(e){return bad('That passphrase does not open the cloud copy.')}
      if(this.pfPristine()){ // brand-new device: restore into this empty profile with the normal sync
        const pv=this.state.provs||{},old=pv.proxy||{};this.state.provs=Object.assign({},pv,{proxy:Object.assign({model:''},old,{base,key:code})});
        try{sessionStorage.setItem('certTerminalPass'+CT_PROF.sfx,pass)}catch(e){}const f=$('sync-pass');if(f)f.value=pass;
        this.save();await this.syncNow(false);this.pfRender();this.pfRsMsg('Restored. '+(this.syncMsg||''));return;
      }
      // this device already has progress: restore into a new profile instead (one reload; the hand-off lives in sessionStorage only)
      if(CT_PROF.reg.list.length>=8)return bad('Up to 8 profiles per device. Delete one first.');
      let name=String($('pf-rs-name').value||'').trim().slice(0,24)||'Synced',n=name,i=2;while(CT_PROF.reg.list.some(p=>p.name.toLowerCase()===n.toLowerCase()))n=(name.slice(0,20)+' '+i++);
      let id;do{id=Math.random().toString(36).slice(2,8)}while(!/^[a-z0-9]{3,12}$/.test(id)||this.pfById(id)||id==='p1');
      this.save();CT_PROF.reg.list.push({id,name:n,created:Date.now()});CT_PROF.reg.active=id;
      if(!CT_PROF.save()){CT_PROF.reg.list.pop();CT_PROF.reg.active=CT_PROF.cur.id;return bad('Could not save the new profile (storage full or blocked).')}
      try{sessionStorage.setItem('ctJoin',JSON.stringify({base,key:code}));sessionStorage.setItem('certTerminalPass'+CT_PROF.sfxOf(id),pass);sessionStorage.setItem('ctPicked','1');sessionStorage.removeItem('ctOk')}catch(e){}
      location.reload();
    }finally{btn.disabled=false}
  },
  /* runs once after the reload that follows a restore into a new profile */
  pfJoinBoot(){
    let j=null;try{j=JSON.parse(sessionStorage.getItem('ctJoin')||'null');sessionStorage.removeItem('ctJoin')}catch(e){}
    if(!j||typeof j.base!=='string'||typeof j.key!=='string'||!/^https:\/\//.test(j.base))return;
    const pv=this.state.provs||{};this.state.provs=Object.assign({},pv,{proxy:Object.assign({model:''},pv.proxy||{},{base:j.base,key:j.key})});this.save();
    setTimeout(()=>{this.syncNow(false).then(()=>{try{this.renderDash()}catch(e){}})},400);
  },
  pfDelete(id){
    const p=this.pfById(id);if(!p)return;
    if(CT_PROF.reg.list.length<2){toast('You cannot delete the only profile. Use Erase all data in Your data and backup.','amber');return}
    if(!confirm(`Delete the profile "${p.name}" and all its progress, settings and API key on this device? This cannot be undone. Export it first if you want a copy.`))return;
    this.pfWipeKeys(id);
    CT_PROF.reg.list=CT_PROF.reg.list.filter(x=>x.id!==id);
    if(id===CT_PROF.reg.active){CT_PROF.reg.active=CT_PROF.reg.list[0].id;CT_PROF.save();try{sessionStorage.removeItem('ctOk')}catch(e){}location.reload();return}
    CT_PROF.save();this.pfRender();toast('Profile deleted.','g');
  }
});
