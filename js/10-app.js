'use strict';
/* ============ APP ============ */
const DEFAULT_STATE=()=>({v:3,seenWelcome:false,xp:0,streak:0,bestStreak:0,lastActive:null,freezes:1,ui:{fs:'m',theme:'auto',fx:'on'},ios:{},lastBackup:null,bkSnooze:null,track:'Mixed',ptr:{Mixed:0,'Security+':0,CCNA:0},done:{},domains:{},sr:{},ach:{},log:[],completed:0,bossBeaten:0,labsPerfect:0,subnetCorrect:0,graduated:0,drillXp:{date:'',xp:0},lessons:{},seen:[],cached:null,examDate:addDays(localDate(),90),examDates:{},hist:{},myCerts:[],lv:{},aiq:[],aqs:{},notes:[],verify:true,flagged:[],hidden:[],qbank:{},exams:[],packs:[],packQ:{mcq:[],pbq:[]},secVer:'V8',qs:{},sync:{rev:0,hash:'',at:'',auto:false},autoBackup:false,backupEnc:false,apiKey:'',model:'gemini-3-flash-preview',provider:'gemini',baseUrl:'',provs:{},difficulty:'Normal',adaptive:true,sound:true});
const DRILL_CAP=200;
const app={
  state:DEFAULT_STATE(),session:{active:false},chat:[],genToken:0,timer:null,timerLeft:0,
  /* ---------- boot / state ---------- */
  init(){
    this.loadState();this.dsAfterLoad();this.natBoot();this.pfInit();this.applyUi();this.rebuildAiIdx();applySecVer(this.state.secVer);this.rebuildPacks();this.migrateModels();this.streakCheck();this.loadContent();
    $('sys-date').textContent=localDate();
    this.updateAll();this.showView('dash');
    if(!this.state.seenWelcome)this.openSetup();
    $('chips').innerHTML=['Explain subnetting with an analogy','Difference between IDS and IPS','How does STP pick a root bridge?','Give me a mnemonic for the OSI layers'].map(t=>`<button class="btn sm cyan" data-click="app.tutorSend(this.textContent)">${esc(t)}</button>`).join('');
    document.addEventListener('keydown',e=>this.globalKey(e));
    {let x0=null,y0=0;const sa=()=>$('step-area');
     document.addEventListener('touchstart',e=>{if(!sa()||!sa().contains(e.target)||e.touches.length!==1){x0=null;return}x0=e.touches[0].clientX;y0=e.touches[0].clientY},{passive:true});
     document.addEventListener('touchend',e=>{if(x0===null)return;const t=e.changedTouches[0],dx=t.clientX-x0,dy=Math.abs(t.clientY-y0);x0=null;
       const S=this.session;if(!S.active||S.mode==='exam'||dx>-90||dy>50)return;const b=['mcq-next'].map($).find(b=>b&&!b.classList.contains('h'));if(b)b.click()},{passive:true})}
    pwaInit(this);this.loadBackupHandle();
    if(this.state.sync&&this.state.sync.auto&&navigator.onLine!==false)setTimeout(()=>this.syncNow(true),2000);
    document.addEventListener('click',()=>document.querySelectorAll('.res.open').forEach(x=>x.classList.remove('open')));
  },
  dismissWelcome(){$('welcome').classList.add('h');this.state.seenWelcome=true;this.save()},
  openSetup(){
    const s=this.state,all=EXAM_TRACKS(),sel=s.myCerts.length?s.myCerts:(s.track&&all.includes(s.track)?[s.track]:[]);
    const dt=this.examDateFor(sel[0]||'Security+')||addDays(localDate(),90);
    $('welcome-box').innerHTML=`<h2>Set up</h2>
      <p>Two steps: <b>1.</b> pick the certification(s) you are studying, <b>2.</b> set your exam date. Everything else is optional and you can change it later in Settings.</p>
      <div class="row mt" style="gap:6px;flex-wrap:wrap"><span class="tiny dim">Quick picks</span><button class="btn sm" data-click="app.suPreset('Security+')">Security+</button><button class="btn sm" data-click="app.suPreset('CCNA')">CCNA</button><button class="btn sm" data-click="app.suPreset('AWS CCP')">AWS Cloud Practitioner</button><button class="btn sm" data-click="app.suPreset('Security+,CCNA')">Security+ &amp; CCNA</button></div>
      <input id="su-q" class="mt" placeholder="Search certs, e.g. AZ-104, Linux, SAA" data-input="app.suFilter()" aria-label="Search certifications">
      <div class="mt" id="su-list">${[...new Set(all.map(k=>TRACK_META[k].vendor||'Other'))].sort((a,b)=>{const o=['CompTIA','Cisco','AWS','Microsoft','ISC2'],i=o.indexOf(a),j=o.indexOf(b);return (i<0?99:i)-(j<0?99:j)}).map(v=>{const ks=all.filter(k=>(TRACK_META[k].vendor||'Other')===v),n=ks.filter(k=>sel.includes(k)).length;return`<details class="su-v" ${n?'open':''}><summary class="small"><b>${esc(v)}</b> <span class="tiny dim">${ks.length} exams</span> <span class="tiny g su-n">${n?n+' selected':''}</span></summary>`+ks.map(k=>`<label class="su-l" style="display:block;color:var(--text);padding:6px 0"><input type="checkbox" class="su-cert" value="${esc(k)}" ${sel.includes(k)?'checked':''} data-change="app.suCount()"> ${esc(TRACK_META[k].full)}</label>`).join('')+`</details>`}).join('')}</div>
      <label for="su-date" class="mt">Exam date (you can change it per cert later)</label><input type="date" id="su-date" value="${esc(dt)}">
      <div class="right mt"><button class="btn" data-click="app.dismissWelcome()">Skip</button> <button class="btn lg cyan" data-click="app.finishSetup()">Start</button></div>
      <details class="mt small dim"><summary>What else is in here</summary>
        <p>Daily session and review queue (spaced repetition), mock exams, hands-on labs, drills, an incident simulator, interview and helpdesk practice, a study library, and an AI tutor. All are under <b>More practice</b> on the dashboard.</p>
        <p>AI features (tutor, generated questions, graded writing) are optional. Add a key in Settings later if you want them; the thousands of built-in questions work without one.</p></details>`;
    $('welcome').classList.remove('h');try{const q=$('su-q');if(q)q.focus()}catch(e){}
  },
  finishSetup(){
    const s=this.state,picked=[...document.querySelectorAll('.su-cert:checked')].map(x=>x.value),d=$('su-date').value;
    if(!picked.length){toast('Pick at least one certification, or press Skip.','amber');return}
    s.myCerts=picked;if(!s.examDates)s.examDates={};if(/^\d{4}-\d{2}-\d{2}$/.test(d)){picked.forEach(c=>{s.examDates[c]=d});s.examDate=d}
    s.track=picked.length>1&&picked.every(c=>c==='Security+'||c==='CCNA')?'Mixed':picked[0];
    this.dismissWelcome();this.renderDash();this.ensureContent();toast('Set up. Press Start on your Today card.','g');
  },
  loadState(){
    try{
      const raw=localStorage.getItem(DS_KEY);if(!raw)return;
      const p=JSON.parse(raw),d=DEFAULT_STATE();this.dsCheckNewer(p);
      if(p.v<3){ // migrate v2
        d.xp=p.xp||0;d.streak=p.streak||0;d.bestStreak=p.streak||0;d.lastActive=p.lastActive||null;d.freezes=p.freezeTokens??1;d.apiKey=p.apiKey||'';d.model=p.model||d.model;d.difficulty=p.difficulty||'Normal';d.track=p.track||'Mixed';d.seenWelcome=!!p.hasSeenWelcome;
        for(const k in (p.domains||{}))d.domains[DOMAIN_RENAME[k]||k]=p.domains[k];
        this.state=d;return;
      }
      this.state=Object.assign(d,this.dsValidate(p));if(!this.state.hist||typeof this.state.hist!=='object')this.state.hist={};if(!Array.isArray(this.state.myCerts))this.state.myCerts=[];if(!this.state.lv||typeof this.state.lv!=='object')this.state.lv={};if(!Array.isArray(this.state.aiq))this.state.aiq=[];if(!this.state.aqs||typeof this.state.aqs!=='object')this.state.aqs={};if(!this.state.examDates||typeof this.state.examDates!=='object')this.state.examDates={};this.state.ptr=Object.assign({Mixed:0,'Security+':0,CCNA:0},p.ptr);
    }catch(e){this.dsLoadFailed(e)}
  },
  save(){this.dsWrite();this.updateHeader();if(this.state.autoBackup&&this.fileHandle)this.scheduleBackup()},
  streakCheck(){
    const s=this.state,t=localDate();
    if(s.lastActive&&s.streak>0){
      const gap=dayNum(t)-dayNum(s.lastActive);
      if(gap>1){const missed=gap-1;
        if(s.freezes>=missed){s.freezes-=missed;s.lastActive=addDays(t,-1);toast(`❄ Streak freeze used ×${missed}. Streak protected.`,'c')}
        else{s.streak=0;toast('Streak lost. Start a new one today.','red')}
        this.save();}
    }
  },
  rankInfo(){let i=0;RANKS.forEach((r,k)=>{if(this.state.xp>=r.t)i=k});const cur=RANKS[i],nx=RANKS[i+1];return{name:cur.n,next:nx,pct:nx?Math.round(100*(this.state.xp-cur.t)/(nx.t-cur.t)):100}},
  updateHeader(){const s=this.state;$('h-streak').textContent=s.streak;$('h-xp').textContent=s.xp;$('h-rank').textContent=this.rankInfo().name},
  updateAll(){this.updateHeader();this.renderDash();this.rmPlanSoon()},

  /* ---------- navigation ---------- */
  showView(id){
    if(this.session.active&&id!=='session'&&id!=='results'){
      if(!confirm(this.session.mode==='exam'?'Leave the exam? Your answers will be lost.':'Pause this session? You can resume it from the dashboard.'))return;
      this.pauseSession(true);
    }
    if(id!=='session')this.genToken++;
    ['dash','cov','library','tutor','settings','session','results'].forEach(v=>$('v-'+v).classList.toggle('h',v!==id));
    document.querySelectorAll('#nav button').forEach(b=>b.classList.toggle('on',b.dataset.v===id));
    if(id==='dash')this.renderDash();
    if(id==='cov')this.renderCov();
    if(id==='library')this.renderLibrary();
    if(id==='settings')this.fillSettings();
    window.scrollTo(0,0);this.uiView(id);this.a11yAfterView(id);
  },

  /* ---------- syllabus helpers ---------- */
  nextUnit(){
    const s=this.state,units=unitsFor(s.track);let u=units[(s.ptr[s.track]||0)%units.length];
    if(s.adaptive&&s.completed%3===2&&!(TRACK_META[s.track]||{}).ordered){const wk=this.weakest();if(wk){const c=units.filter(x=>x.domain===wk.domain).sort((a,b)=>(s.done[a.id]||0)-(s.done[b.id]||0));if(c.length)u={...c[0],focus:true}}}
    return u;
  },
  trackDomains(){return DOMAINS.filter(d=>this.state.track==='Mixed'?(d.cert==='Security+'||d.cert==='CCNA'):d.cert===this.state.track)},
  weakest(){
    let w=null;this.trackDomains().forEach(d=>{const st=this.state.domains[d.short];if(st&&st.total>=5){const p=st.correct/st.total;if(p<.75&&(!w||p<w.p))w={domain:d.short,p}}});return w;
  },
  readiness(){
    let num=0,den=0;this.trackDomains().forEach(d=>{const st=this.state.domains[d.short]||{correct:0,total:0};num+=d.w*(st.correct/Math.max(st.total,8));den+=d.w});
    return den?Math.round(100*num/den):0;
  },
  dueItems(){const t=localDate();return Object.values(this.state.sr).filter(i=>i.due<=t).sort((a,b)=>a.due<b.due?-1:1)},

  /* ---------- dashboard ---------- */
  renderDash(){
    const s=this.state,today=localDate(),unit=this.nextUnit(),bonus=s.lastActive===today;
    const due=this.dueItems().length,queued=Object.keys(s.sr).length,bossReady=Math.floor(s.completed/7)>s.bossBeaten,rk=this.rankInfo(),rd=this.readiness(),wk=this.weakest();
    const cert=unit.cert,exam=s.track==='Mixed'||!!TRACK_META[s.track].exam;
    let cd='';if(s.examDate){const dl=dayNum(s.examDate)-dayNum(today);if(dl>=0){const rem=unitsFor(s.track).filter(u=>!s.done[u.id]).length;cd=`${dl}d to target · ~${Math.ceil(rem/Math.max(dl/7,1))} sessions/wk to cover the syllabus`}}
    const tOpt=k=>`<option value="${esc(k)}" ${s.track===k?'selected':''}>${esc(k==='Mixed'?'Mixed: Security+ & CCNA':TRACK_META[k].label)}</option>`,allT=['Mixed',...Object.keys(TRACK_META)],mine=s.myCerts||[];
    const trackSelect=`<select style="width:auto" aria-label="Track" data-change="app.setTrack(this.value)">${mine.length?`${mine.map(tOpt).join('')}<optgroup label="Other tracks">${allT.filter(k=>!mine.includes(k)).map(tOpt).join('')}</optgroup>`:allT.map(tOpt).join('')}</select> <a href="#" class="tiny" style="color:var(--cyan)" data-click="event.preventDefault();app.openSetup()">${mine.length?'change my certs':'set up my certs'}</a>`;
    const arcade=DRILLS.map(d=>`<button class="hub" data-click="app.startDrill('${d.id}')"><b>${esc(d.name)}</b><span>${esc(d.desc)}</span></button>`).join('');
    const heat=this.trackDomains().map(d=>{const st=s.domains[d.short]||{correct:0,total:0},p=st.total?Math.round(100*st.correct/st.total):null;
      return`<div class="heat ${p===null?'':p>=80?'ok':p>=50?'mid':'low'}" title="${esc(d.title)}"><div class="tiny">${esc(d.short)}</div><b>${p===null?'--':p+'%'}</b><div class="tiny dim">${st.total} Qs · ${d.w}% of exam</div></div>`}).join('');
    const certs=s.track==='Mixed'?['Security+','CCNA']:[s.track];
    const prog=certs.map(c=>{const u=unitsFor(c),n=u.filter(x=>s.done[x.id]).length,p=Math.round(100*n/u.length);return`<div class="mb"><div class="row small"><span class="c">${esc(c)}</span><span class="grow"></span><span>${n}/${u.length} subtopics</span></div><div class="bar c"><i style="width:${p}%"></i></div></div>`}).join('');
    const act=Array.from({length:14},(_,i)=>{const d=addDays(today,i-13),n=s.log.filter(l=>l.d===d).length;return`<i class="${n>1?'l2':n?'l1':''}" title="${d}: ${n} session(s)"></i>`}).join('');
    const ach=ACH.map(a=>`<div class="badge ${s.ach[a.id]?'on':''}"><b>${s.ach[a.id]?'🏆 ':'🔒 '}${esc(a.n)}</b>${esc(a.d)}</div>`).join('');
    $('v-dash').innerHTML=`
    ${this.dsBanner()}${this.backupNote()}
    <section class="today mb">
      <div class="eyebrow">${bonus&&!s.cached?'Done for today':'Up next'}</div>
      <div class="row mt" style="margin-top:8px"><span class="tag c">${esc(cert)}</span>${unit.focus?'<span class="tag a">weak-spot focus</span>':''}${bonus?'<span class="tag p">bonus · ½ XP</span>':''}</div>
      ${bonus&&!s.cached?`<div class="t-title">Today's session is complete</div><div class="t-sub">Streak ${s.streak} · Up next: ${esc(unit.sub)}. Come back tomorrow, or do a bonus session for half XP.</div>`:`<div class="t-title">${esc(unit.sub)}</div><div class="t-sub">${esc(unit.domainTitle)}</div>`}
      <div class="t-actions">
        ${s.cached?`<button class="btn lg block cyan" data-click="app.resume()">▶ Resume session (${s.cached.step+1}/${s.cached.steps.length}) · ${esc(s.cached.label)}</button>`:`<button class="btn lg block ${bonus?'':'cyan'}" data-click="app.startDaily()">${bonus?'Bonus session (½ XP)':"Start today's session"}</button>`}
        ${this.quickBtn().replace(' mt"','"')}
      </div>
      <div class="t-more"><span>Track</span>${trackSelect}${s.cached?'<a href="#" class="dim" data-click="event.preventDefault();app.discard()">discard saved session</a>':''}</div>
    </section>
    <div class="stats mb">
      <div class="stat"><div class="k">Streak</div><div class="v a">${ic('flame')}${s.streak}</div><div class="s" title="${s.freezes} streak freeze${s.freezes===1?'':'s'} available">Best ${s.bestStreak}</div></div>
      <div class="stat"><div class="k">Level</div><div class="v g">${s.xp}<span class="u">XP</span></div><div class="bar"><i style="width:${rk.pct}%"></i></div><div class="s" title="${rk.next?`${rk.next.t-s.xp} XP to ${esc(rk.next.n)}`:'Max rank'}">${esc(rk.name)}</div></div>
      <div class="stat"><div class="k">${exam?'Readiness':'Mastery'}</div><div class="v"><span class="ring" style="--p:${Math.max(0,Math.min(100,rd))}"><b>${rd}%</b></span></div><div class="s" title="${wk?`weakest: ${esc(wk.domain)} (${Math.round(wk.p*100)}%)`:''}">${cd?esc(cd.split(' · ')[0]):(exam?'of the exam':'accuracy')}</div></div>
    </div>
    ${this.dashHeroOpen()}
    <section class="dash-practice mb">
      <div class="section-heading"><div><div class="eyebrow">Choose one next step</div><h2>Practice</h2></div></div>
      <div class="practice-choices">
        <button class="practice-choice ${due?'hot':''}" data-click="app.startReview()"><span class="choice-icon">${ic('refresh')}</span><span><b>Review queue</b><small>${queued?`${due} due now`:'Nothing due yet'}</small></span><span class="choice-arrow">→</span></button>
        <button class="practice-choice" data-click="app.startQuick()"><span class="choice-icon">${ic('bolt')}</span><span><b>5-minute focus</b><small>Work on weak spots</small></span><span class="choice-arrow">→</span></button>
        <button class="practice-choice" data-click="app.examSetup()"><span class="choice-icon">${ic('check')}</span><span><b>Exam simulator</b><small>${(s.exams||[]).filter(x=>x.track===s.track).length?'Timed practice exam':'Try a timed mock'}</small></span><span class="choice-arrow">→</span></button>
      </div>
      <details class="practice-more"><summary>Explore other practice modes</summary><div class="practice-groups">
        <div><div class="eyebrow">Hands-on</div><div class="practice-choices">
          <button class="practice-choice" data-click="app.startIncident()"><span class="choice-icon">${ic('alert')}</span><span><b>Incident Response</b><small>Make decisions in a live scenario</small></span><span class="choice-arrow">→</span></button>
          <button class="practice-choice" data-click="app.startPbqLab()"><span class="choice-icon">${ic('puzzle')}</span><span><b>PBQ Lab</b><small>Matching, ordering and firewall tasks</small></span><span class="choice-arrow">→</span></button>
          <button class="practice-choice" data-click="app.startHelpdesk()"><span class="choice-icon">${ic('headset')}</span><span><b>Helpdesk Simulator</b><small>Resolve realistic support tickets</small></span><span class="choice-arrow">→</span></button>
          <button class="practice-choice" data-click="app.startInterview()"><span class="choice-icon">${ic('mic')}</span><span><b>Interview Simulator</b><small>Practice open questions</small></span><span class="choice-arrow">→</span></button>
        </div></div>
        <div><div class="eyebrow">Quick drills</div><div class="practice-choices">
          <button class="practice-choice" data-click="app.startSubnet()"><span class="choice-icon">${ic('network')}</span><span><b>Subnet Gym</b><small>Unlimited offline drills</small></span><span class="choice-arrow">→</span></button>
          <button class="practice-choice" data-click="app.startPorts()"><span class="choice-icon">${ic('port')}</span><span><b>Port Drill</b><small>10 rapid-fire questions</small></span><span class="choice-arrow">→</span></button>
          <button class="practice-choice ${bossReady?'hot':'lock'}" data-click="app.startBoss()"><span class="choice-icon">${ic('trophy')}</span><span><b>${bossReady?'Boss Battle':'Boss Battle locked'}</b><small>${bossReady?'10 timed questions':'Unlocks every 7th session'}</small></span><span class="choice-arrow">→</span></button>
          <button class="practice-choice" data-click="app.showView('library')"><span class="choice-icon">${ic('book')}</span><span><b>Study Library</b><small>Reference guides and saved notes</small></span><span class="choice-arrow">→</span></button>
        </div></div>
        <div class="mt"><div class="eyebrow">Drill arcade</div><div class="grid g2">${arcade}</div><div class="tiny dim mt">Arcade drills do not change mastery stats.</div></div>
      </div></details>
    </section>
    ${this.iosPanel()}
    <details class="more-sec"><summary>Progress &amp; more</summary><div class="inner">
      ${this.dashPractice()}
      <div class="box"><h2>Skill mastery</h2><div class="grid g6">${heat}</div></div>
      <div class="grid g2">
        <div class="box"><h2>Syllabus progress</h2>${prog}</div>
        <div class="box"><h2>Last 14 days</h2><div class="act">${act}</div><div class="tiny dim mt">Dark = rest day · green = sessions completed</div></div>
      </div>
      <div class="box"><h2>Achievements</h2><div class="grid g4" style="gap:10px">${ach}</div></div>
    </div></details>`;
  },
  setTrack(v){this.state.track=v;this.save();this.renderDash();this.ensureContent()},
  discard(){if(confirm('Discard the saved session?')){this.state.cached=null;this.save();this.renderDash()}},

  /* ---------- settings ---------- */
  fillSettings(){const s=this.state;this.pfRender();this.dsRenderRecovery();this.dsRenderKeyLock();this.dxRender();this.natRender();this.provFill();try{$('cfg-secver').value=s.secVer||'V8'}catch(e){}this.renderPacks();this.fillUi();try{localStorage.removeItem('certTerminalPass');const p=sessionStorage.getItem('certTerminalPass');if(p&&!$('sync-pass').value){$('sync-pass').value=p;$('sync-remember').checked=true}}catch(e){}this.renderBackup();this.renderOffline();$('cfg-diff').value=s.difficulty;$('cfg-adapt').checked=s.adaptive;$('cfg-sound').checked=s.sound;$('cfg-ramp').checked=s.ramp!==false;$('cfg-conf').checked=s.conf!==false;$('cfg-mlog').checked=s.mlogPrompt!==false;$('cfg-exam').value=s.examDate||'';$('cfg-verify').checked=s.verify!==false;this.renderFlags();$('cfg-test').textContent=''},
  saveSettings(){const s=this.state;this.readProvider();s.difficulty=$('cfg-diff').value;s.adaptive=$('cfg-adapt').checked;s.sound=$('cfg-sound').checked;s.ramp=$('cfg-ramp').checked;s.conf=$('cfg-conf').checked;s.mlogPrompt=$('cfg-mlog').checked;s.examDate=$('cfg-exam').value;s.verify=$('cfg-verify').checked;this.save();toast('Configuration saved.')},
  clearKey(){
    const s=this.state,P=PROVIDERS[s.provider];$('cfg-key').value='';s.apiKey=P.noKey?NO_KEY:'';
    if(s.provs[s.provider])s.provs[s.provider].key=s.apiKey;
    this.save();toast('API key removed from this browser.','amber');
  },
  readProvider(){
    const s=this.state,P=PROVIDERS[s.provider]||PROVIDERS.gemini,key=$('cfg-key').value.trim();
    s.apiKey=key||(P.noKey?NO_KEY:'');
    s.model=$('cfg-model').value.trim()||P.models[0]||'';
    s.baseUrl=P.editBase?$('cfg-base').value.trim():'';
    s.provs[s.provider]={key:s.apiKey,model:s.model,base:s.baseUrl};
  },
  provChange(){
    const s=this.state;this.readProvider();
    s.provider=$('cfg-prov').value;const P=PROVIDERS[s.provider],p=s.provs[s.provider]||{};
    s.apiKey=p.key||(P.noKey?NO_KEY:'');s.model=p.model||P.models[0]||'';s.baseUrl=p.base||(P.editBase?P.base:'');
    this.save();this.provFill();
  },
  provFill(){
    const s=this.state,P=PROVIDERS[s.provider]||PROVIDERS.gemini,sel=$('cfg-prov');
    if(!sel.options.length)sel.innerHTML=Object.entries(PROVIDERS).map(([k,v])=>`<option value="${k}">${esc(v.label)}</option>`).join('');
    sel.value=s.provider;
    $('cfg-key').value=s.apiKey===NO_KEY?'':s.apiKey;$('cfg-key').placeholder=P.noKey?'(not needed)':(P.ph||'API key');$('cfg-key').disabled=!!P.noKey;
    $('cfg-key-label').textContent=P.isProxy?'Access code':P.noKey?'API key (not needed)':P.label+' API key';
    $('cfg-model').value=s.model||'';$('cfg-model').placeholder=P.models[0]||'model name';
    $('models').innerHTML=((this.modelList&&this.modelList[s.provider])||P.models).map(m=>`<option value="${esc(m)}">`).join('');
    $('cfg-base-wrap').classList.toggle('h',!P.editBase);$('cfg-base').value=P.editBase?(s.baseUrl||P.base||''):'';
    $('cfg-base').placeholder=P.isProxy?'https://your-proxy.workers.dev/v1':'https://…/v1';
    $('cfg-key-note').textContent=P.noKey?'This runs on your own computer, so no key is sent anywhere.':P.isProxy?'The real provider key lives only on your proxy server. This access code can be revoked without touching the real key.':((this.nkActive&&this.nkActive())?'Stored in the Android Keystore and sent only to '+P.label+'. It is never written to the app\'s normal storage. Still use a restricted key with a spending cap.':s.keyVault?'Stored encrypted on this device (passphrase protected) and sent only to '+P.label+'. It is held in memory while unlocked. Still use a restricted key with a spending cap.':'Stored in plain text in this browser\'s localStorage and sent only to '+P.label+'. Anything that can run script on this page (extensions, XSS) can read it. Protect it with a passphrase below, use a restricted key with a spending cap, never save it on a shared computer, or use the proxy option.');
    const small=/mini|nano|small|lite|haiku|flash|\b[1-9]b\b|\b1[0-4]b\b|llama3|phi|gemma/i.test(s.model||'');
    $('cfg-prov-note').textContent=(P.local?'Local models are free and private, but small ones write weaker questions and grade less reliably: keep the fact-check on. ':'')+(small&&!P.local?'Smaller or faster models are cheaper but make more mistakes; keep the fact-check on. ':'')+'Model names change often: if you get "model not found", check the provider\'s current list'+(P.keyUrl?' ('+P.keyUrl+')':'')+'.';
    $('cfg-test').textContent='';
  },
  toggleKey(){const i=$('cfg-key');i.type=i.type==='password'?'text':'password'},
  async loadModels(){
    this.readProvider();
    const s=this.state,P=PROVIDERS[s.provider],o=$('cfg-test'),base=String(s.baseUrl||P.base||'').replace(/\/+$/,'');
    if(!s.apiKey){o.className='tiny mt r';o.textContent='Enter the API key first.';return}
    if(!base){o.className='tiny mt r';o.textContent='Enter the base URL first.';return}
    o.className='tiny mt a';o.textContent='Loading the model list…';
    try{
      const ids=await listModels(P,s,base);
      if(!ids.length)throw new Error('The provider returned no models.');
      this.modelList=this.modelList||{};this.modelList[s.provider]=ids;this.provFill();
      const has=ids.includes(s.model);o.className='tiny mt '+(has?'g':'a');
      o.textContent=`${ids.length} models available (see the Model box suggestions).`+(has?'':` Your current model "${s.model}" is not in the list: pick one.`);
    }catch(e){o.className='tiny mt r';o.textContent=e.message}
  },
  migrateModels(){
    const s=this.state;let n=0;
    for(const [id,p] of Object.entries(s.provs||{})){const k=RETIRED_MODELS[id+':'+p.model];if(k){toast(`${PROVIDERS[id].label} retired "${p.model}". Switched to "${k}".`,'amber');p.model=k;if(s.provider===id)s.model=k;n++}}
    const k2=RETIRED_MODELS[s.provider+':'+s.model];if(k2){toast(`${(PROVIDERS[s.provider]||{}).label} retired "${s.model}". Switched to "${k2}".`,'amber');s.model=k2;if(s.provs&&s.provs[s.provider])s.provs[s.provider].model=k2;n++}
    if(n)this.save();return n;
  },
  async testKey(){
    this.saveSettings();const o=$('cfg-test');o.className='tiny mt a';o.textContent='Testing…';
    try{const r=await gemini({prompt:'Reply with the single word OK.',temperature:0,timeoutMs:20000});o.className='tiny mt g';o.textContent='Connected: '+r.trim().slice(0,40)}
    catch(e){o.className='tiny mt r';o.textContent=e.message}
  },
  exportData(){this.markBackup();this.save();const d={...this.state};delete d.apiKey;delete d.keyVault;delete d.cached;delete d.sync;delete d.autoBackup;delete d.backupEnc;delete d.appLock;delete d.privacy;delete d.remindOn;delete d.remindAt;delete d.haptics;d.provs=Object.fromEntries(Object.entries(d.provs||{}).map(([k,v])=>[k,{model:v.model,base:v.base}]));this.dlText(`cert_terminal_save_${localDate()}.json`,JSON.stringify(d,null,2))},
  importData(e){
    const f=e.target.files[0];if(!f)return;const r=new FileReader();
    r.onload=ev=>{try{const p=this.dsValidate(JSON.parse(ev.target.result));this.dsStash('beforerestore');this.state=Object.assign(DEFAULT_STATE(),p,{apiKey:this.state.apiKey,provider:this.state.provider,model:this.state.model,baseUrl:this.state.baseUrl,provs:this.state.provs,cached:null,sync:this.state.sync,autoBackup:this.state.autoBackup,backupEnc:this.state.backupEnc,keyVault:this.state.keyVault},this.dvKeep(this.state));this.dsUnblock();this.state.ptr=Object.assign({Mixed:0,'Security+':0,CCNA:0},p.ptr);this.rebuildPacks();this.save();toast('Progress imported.'+(this.dsDropped&&this.dsDropped.aiq?' '+this.dsDropped.aiq+' unusable AI question(s) were skipped.':''));this.showView('dash')}catch(x){toast(x instanceof SyntaxError?'That file is not valid JSON.':(x&&x.message)||'Invalid or unsupported save file.','red')}e.target.value=''};
    r.readAsText(f);
  },
  resetData(){if(confirm('DANGER: wipe ALL local data'+(CT_PROF.reg.list.length>1?' of this profile':'')+' including your API key?')){this.dsWipeAll();location.reload()}},

  /* ---------- spaced repetition ---------- */
  srAdd(kind,data,domain){
    const s=this.state,id=hash(kind==='flash'?data.front:data.question),t=localDate();
    if(!s.sr[id])s.sr[id]={id,kind,data,domain,box:0,due:addDays(t,1),miss:1};else{s.sr[id].box=0;s.sr[id].due=addDays(t,1);s.sr[id].miss++}
  },
  srResult(id,ok){
    const s=this.state,it=s.sr[id];if(!it)return;
    if(ok){it.box++;if(it.box>=SR_INT.length){delete s.sr[id];s.graduated++;this.session.graduated=(this.session.graduated||0)+1}else it.due=addDays(localDate(),SR_INT[it.box])}
    else{it.box=0;it.due=addDays(localDate(),1);it.miss++}
  },

  /* ---------- run lifecycle ---------- */
  cur(){return this.session.steps[this.session.step]},
  startRun(c){
    this.clearTimer();
    this.session={active:true,mode:c.mode,steps:c.steps,step:c.step||0,correct:c.correct||0,graded:c.graded||0,xp:c.xp||0,missed:c.missed||[],label:c.label,meta:c.meta||{},debrief:c.debrief||'',domainStats:c.domainStats||{},graduated:0,answered:false};
    this.showView('session');
    $('sess-loading').classList.add('h');$('sess-body').classList.remove('h');
    this.renderStep();
  },
  showLoading(text){this.showView('session');$('sess-progress').textContent='[ -- ]';$('sess-label').textContent='';$('sess-xp').textContent='+0 XP';$('sess-loading-text').textContent=text;$('sess-loading').classList.remove('h');$('sess-body').classList.add('h')},
  cacheable(){return['daily','review','boss','incident'].includes(this.session.mode)},
  cache(){
    const S=this.session;if(!this.cacheable())return;
    this.state.cached={mode:S.mode,steps:S.steps,step:S.step,correct:S.correct,graded:S.graded,xp:S.xp,missed:S.missed,label:S.label,meta:S.meta,debrief:S.debrief,domainStats:S.domainStats};this.save();
  },
  pauseSession(silent){
    const S=this.session;if(!S.active)return;
    if(S.mode==='exam'&&!silent&&!confirm('Leave the exam? Your answers will be lost.'))return;
    this.clearTimer();
    if(this.cacheable())this.cache();
    S.active=false;if(!silent)this.showView('dash');
  },
  resume(){const c=this.state.cached;if(!c)return;this.startRun({...c});toast('Session resumed.','c')},
  advance(){const S=this.session;S.step++;if(S.step>=S.steps.length)return this.finish();this.cache();this.renderStep()},
  recordRunDomain(domain,credit){
    if(!domain)return;
    const d=this.session.domainStats[domain]||(this.session.domainStats[domain]={correct:0,total:0});
    d.total++;d.correct+=credit;
  },
  clearTimer(){if(this.timer){clearInterval(this.timer);this.timer=null}},

  /* ---------- starting modes ---------- */
  guardNew(){if(this.state.cached&&!confirm('Starting a new session discards your saved one. Continue?'))return false;this.state.cached=null;return true},
  async startDaily(){
    if(!this.guardNew())return;
    try{await this.ensureContent()}catch(e){}
    const s=this.state,unit=this.nextUnit(),bonus=s.lastActive===localDate(),tok=++this.genToken;
    this.showLoading(s.apiKey?'Generating dynamic curriculum payload…':'Loading offline curriculum…');
    let steps=null,source='offline',checked=null;
    if(s.apiKey){
      try{
        const d=await withRetry(()=>this.genDaily(unit));if(tok!==this.genToken)return;steps=normalizeDaily(d,unit);source='ai';
        if(s.verify!==false){
          $('sess-loading-text').textContent='Fact-checking generated questions…';
          try{const v=await this.verifySteps(steps,unit);if(tok!==this.genToken)return;steps=v.steps;checked={replaced:v.replaced,unsure:v.unsure}}
          catch(e){if(tok!==this.genToken)return;toast('Fact-check unavailable ('+e.message+'). AI content is unchecked.','amber')}
        }
      }
      catch(e){if(tok!==this.genToken)return;toast('AI generation failed: '+e.message+' Using the offline bank.','amber')}
    }
    if(!steps)steps=offlineDaily(unit,s.seen);
    if(tok!==this.genToken)return;
    this.startRun({mode:'daily',steps,label:`${unit.cert} · ${unit.sub}`,meta:{unit,bonus,source}});
    if(checked)toast(checked.replaced?`🔍 Fact-check replaced ${checked.replaced} item${checked.replaced>1?'s':''} that failed review.`:checked.unsure?`🔍 Fact-check passed, ${checked.unsure} item${checked.unsure>1?'s':''} flagged as uncertain.`:'🔍 Fact-check passed.',checked.replaced||checked.unsure?'amber':'c');
  },
  genDaily(unit){
    const wk=this.weakest(),hard=this.state.difficulty==='Hard',m=TRACK_META[unit.cert];
    const head=`You are an expert instructor for: ${m.full}. You are building a 15-20 minute micro-lesson.
Domain: ${unit.domainTitle}
Subtopic: ${unit.sub}
Difficulty: ${hard?'HARD: exam-level, plausible distractors, multi-step reasoning':'NORMAL: clear and practical'}
${wk?`The learner is weakest in: ${wk.domain}. Make the scenarios practical.`:''}`;
    let body,schema;
    if(m.kind==='code'){
      schema=SESSION_SCHEMA_W;
      const lang=({'AU-CLI':'bash (and CMD where the ticket is about Windows)','AU-PS':'powershell','AU-Py':'python'})[unit.domain]||'bash',lvl=(DOMAINS.find(z=>z.short===unit.domain)||{}).lvl||1;
      body=`This is a progressive automation track and the learner is at LEVEL ${lvl} of 3 (1 = CLI fundamentals, 2 = PowerShell administration, 3 = Python for networking). Use only skills from level ${lvl} and earlier; never require anything from later levels.
Return JSON with:
- flashcards: exactly 2 concept flashcards (front: command, cmdlet or concept; back: accurate explanation with a short example under 50 words; searchTerms: 2-5 words to look it up).
- mcqs: exactly 3 realistic helpdesk-style scenario questions with 4 options each, one correct. wrongExplanations has 4 entries aligned to the options order with "" at the correct index. Include small code snippets in the question when useful. searchTerms: 2-5 words.
- writing: one simulated helpdesk ticket solved by a short script in ${lang}. Fields: ticket (the user's complaint with system context, 1-3 sentences, prefixed with a fake ticket number), language (bash, cmd, powershell or python), prompt (the exact task for the technician, with inputs and expected output), instructions (one sentence, e.g. the expected length), modelAnswer (a correct, safe, idiomatic script), rubric (what a good solution must include). If the language is python, ALSO return entryPoint (the name of a pure function the learner must define; state its exact signature and behavior, including tie-breaking and ordering, in the prompt; no input(), files, network or randomness; the return value must be JSON-serializable with exactly one correct result for each test) and testCases (5 to 7 items; each has args = a JSON array string of the function arguments and expected = a JSON string of the return value). modelAnswer must define that function and pass every test case. If the language is python, ALSO return entryPoint (the name of a pure function the learner must define; state its exact signature and behavior, including tie-breaking and ordering, in the prompt; no input(), files, network or randomness; the return value must be JSON-serializable with exactly one correct result for each test) and testCases (5 to 7 items; each has args = a JSON array string of the function arguments and expected = a JSON string of the return value). modelAnswer must define that function and pass every test case. Never ask for destructive actions.`;
    }else if(m.concept){
      schema=SESSION_SCHEMA_W;
      body=`This is a manager-level security certification track (think like a risk advisor, not a hands-on technician).
Return JSON with:
- flashcards: exactly 2 concept flashcards (front: term or principle; back: precise explanation under 50 words; searchTerms: 2-5 words).
- mcqs: exactly 3 scenario questions in the CISSP style ("what is the BEST next step", "which control is MOST appropriate"), 4 plausible options each, one best answer. wrongExplanations has 4 entries aligned to the options with "" at the correct index. searchTerms: 2-5 words.
- writing: one short scenario the learner answers in 3-5 sentences (justify a control, explain a concept to an executive, or choose a risk treatment). Fields: prompt, instructions, modelAnswer, rubric (what a strong answer includes).`;
    }else if(m.kind==='write'){
      const eng=m.language==='English';schema=SESSION_SCHEMA_W;
      body=`This is a language-for-work track. ${eng?'The learner is a non-native English speaker working in IT (B1-C1).':`The learner is an English speaker learning ${m.language} for IT workplaces (A2-B1).`}
Return JSON with:
- flashcards: exactly 2. front: ${eng?'an English phrasal verb, idiom or workplace phrase':'an English term or workplace situation'}; back: ${eng?'a clear meaning plus one example sentence':`the ${m.language} phrase, a brief usage note and one example sentence (with the English translation)`}, under 50 words; speak: the ${m.language} sentence a native speaker would say (the example sentence); searchTerms: 2-5 words to look it up.
- mcqs: exactly 3 realistic workplace scenario questions testing ${m.language} vocabulary, grammar, register or tone. 4 options, one correct; options in ${m.language} where sensible; explanations in English. wrongExplanations has 4 entries aligned to the options order, with "" at the correct index. searchTerms: the English term or concept.
- writing: one short task the learner types (a translation of an IT workplace sentence, or a 2-3 sentence message). Fields: prompt, instructions (1 sentence), modelAnswer (in ${m.language}), rubric (what to check; accept natural alternatives).`;
    }else{
      schema=SESSION_SCHEMA;
      const envText=m.labHint||'environment is "cisco" (Cisco IOS) or "linux". For networking topics prefer cisco; for non-networking topics use a Linux security command (grep, chmod, ss, openssl, iptables...).';
      body=`Return JSON with:
- flashcards: exactly 2 concept flashcards (front: a term or short question; back: accurate answer under 45 words; searchTerms: 2-5 words to look the concept up).
- mcqs: exactly 3 realistic workplace scenario questions, 4 options each, one correct. correctExplanation explains the right answer. wrongExplanations has 4 entries aligned to the options order (use an empty string at the correct index) explaining why each wrong option is wrong. searchTerms: 2-5 words naming the concept tested.
- lab: one CLI simulation with 1-4 steps; ${envText} Each step has the exact command, optional alternates (valid equivalents or abbreviations) and a hint that does not give the command away. For cisco set startMode ("user", "priv" or "config") and hostname; include mode-changing steps (enable, configure terminal) only if startMode requires them. Never use placeholders like <name>; use concrete values.`;
    }
    return gemini({prompt:head+'\n'+body+LEARN_NOTE,schema,temperature:hard?.9:.7});
  },
  startReview(){
    const items=this.dueItems();let pool=items;
    if(!Object.keys(this.state.sr).length){toast('Nothing in the review queue yet. Missed questions and flashcards land here.','amber');return}
    if(!pool.length){pool=Object.values(this.state.sr).sort((a,b)=>a.due<b.due?-1:1);toast('Nothing due yet. Doing an early review of the soonest items.','c')}
    if(!this.guardNew())return;
    const steps=pool.slice(0,8).map(i=>i.kind==='flash'?{type:'flash',front:i.data.front,back:i.data.back,say:i.data.say||'',domain:i.domain,srId:i.id,lang:(TRACK_META[SHORT2CERT[i.domain]]||{}).lang}:{...i.data,type:'mcq',srId:i.id,domain:i.domain,lang:(TRACK_META[SHORT2CERT[i.domain]]||{}).lang});
    this.startRun({mode:'review',steps,label:'Spaced repetition review'});
  },
  async startBoss(){
    const s=this.state;
    if(Math.floor(s.completed/7)<=s.bossBeaten){toast(`Boss Battle unlocks after every 7th completed daily session (${s.completed%7}/7).`,'amber');return}
    if(!this.guardNew())return;
    const tok=++this.genToken,doms=this.trackDomains().map(d=>d.short);let qs=null;
    this.showLoading(s.apiKey?'Summoning the boss…':'Loading boss questions…');
    if(s.apiKey){
      try{
        const d=await withRetry(()=>gemini({prompt:`Create 10 exam-level scenario-based multiple choice questions mixing these domains: ${doms.join(', ')}. For ${s.track==='Mixed'?'both CompTIA Security+ ${secCode()} and Cisco CCNA 200-301':CERT_FULL[s.track]}. Each: 4 options, one correct, correctExplanation, wrongExplanations aligned to options (empty string at correct index), and domain set to exactly one of the listed domain names.`,schema:{type:'OBJECT',properties:{mcqs:S_ARR(MCQ_SCHEMA,10,10)},required:['mcqs']}}));
        if(tok!==this.genToken)return;
        qs=d.mcqs.slice(0,10).map(q=>{const m=cleanMCQ(q,doms.includes(q.domain)?q.domain:pick(doms));return m});
      }catch(e){if(tok!==this.genToken)return;toast('AI boss generation failed: '+e.message+' Using the offline bank.','amber')}
    }
    if(!qs){
      const hid=hiddenSet(),vis=MCQ_BANK.filter(m=>!m.ax&&!hid.has(bankId(m.q))),inTrack=vis.filter(m=>doms.includes(m.d)),rest=s.track==='Mixed'?vis.filter(m=>!doms.includes(m.d)&&(SHORT2CERT[m.d]==='Security+'||SHORT2CERT[m.d]==='CCNA')):[];
      qs=[...shuffle(inTrack),...shuffle(rest)].slice(0,10).map(m=>shuffleMCQ({type:'mcq',question:m.q,options:m.o,correctIndex:m.a,correctExplanation:m.why,wrongExplanations:m.w,domain:m.d}));
    }
    if(tok!==this.genToken)return;
    this.startRun({mode:'boss',steps:qs.map(q=>({...q,timeLimit:25,lang:(TRACK_META[s.track]||{}).lang})),label:'⚔ Boss Battle · 25s per question'});
  },
  startDrill(id){
    const d=DRILLS.find(x=>x.id===id);if(!d||!this.guardNew())return;
    const seen=new Set(),steps=[];let tries=0;
    while(steps.length<d.n&&tries++<100){const q=d.gen(),k=q.question||q.prompt;if(seen.has(k))continue;seen.add(k);steps.push(q)}
    this.startRun({mode:id,steps,label:`${d.name} · ${steps.length} questions`});
  },
  startSubnet(){this.startDrill('subnet')},
  startPorts(){this.startDrill('ports')},
  async startIncident(){
    if(!this.guardNew())return;
    const s=this.state,tok=++this.genToken;let inc=null;
    this.showLoading(s.apiKey?'Generating a new incident…':'Loading incident scenario…');
    if(s.apiKey){
      try{
        const theme=pick(INCIDENT_THEMES);
        inc=await withRetry(()=>gemini({prompt:`Write an interactive incident-response scenario for Security+ ${secCode()} learners. Theme: ${theme}. Provide a title, an intro (2-3 sentences with a timestamp), and exactly 5 decision points following the incident lifecycle (detection/analysis, containment, eradication, recovery, lessons learned). Each decision has a time label, a situation, 4 options (text + a one-sentence realistic consequence for choosing it), best (0-based index of the best option), and a one-sentence lesson. Finish with a debrief of 2 sentences. Make wrong options plausible, not silly.`,temperature:.9,schema:{type:'OBJECT',properties:{title:S_STR,intro:S_STR,decisions:S_ARR({type:'OBJECT',properties:{time:S_STR,situation:S_STR,options:S_ARR({type:'OBJECT',properties:{text:S_STR,consequence:S_STR},required:['text','consequence']},4,4),best:{type:'INTEGER'},lesson:S_STR},required:['situation','options','best']},5,5),debrief:S_STR},required:['title','intro','decisions']}}));
        if(tok!==this.genToken)return;incidentToSteps(inc);
      }catch(e){if(tok!==this.genToken)return;inc=null;toast('AI scenario failed: '+e.message+' Using the built-in scenario.','amber')}
    }
    if(!inc)inc=INCIDENT_OFFLINE;
    if(tok!==this.genToken)return;
    this.startRun({mode:'incident',steps:incidentToSteps(inc),label:`Incident · ${inc.title}`,debrief:inc.debrief||''});
  },

  /* ---------- step rendering ---------- */
  renderStep(){
    const S=this.session,st=this.cur();S.answered=false;this.clearTimer();
    $('sess-progress').textContent=`[ ${S.step+1} / ${S.steps.length} ]`;{const pb=$('sess-pbar');if(pb)pb.style.width=Math.round(100*S.step/S.steps.length)+'%'}$('sess-label').textContent=S.label||'';this.xpBadge();
    this['render_'+st.type](st);window.scrollTo(0,0);
  },
  xpBadge(){const x=this.session.xp;$('sess-xp').textContent=`${x>=0?'+':''}${x} XP`},
  render_flash(st){
    $('step-area').innerHTML=`<div class="center small c upper">Concept review</div>
    <div class="flash" id="fc" tabindex="0" role="button" data-click="app.flip()">
      <div class="flash-in"><div class="face front box"><div><div class="tiny c upper">Term</div><h3>${esc(st.front)}</h3><div class="tiny dim" style="margin-top:28px">Click or press Space to flip</div></div></div>
      <div class="face back box cyan"><div style="padding:16px"><div class="tiny g upper">Answer</div><p>${esc(st.back)}</p></div></div></div></div>
    <div id="fc-act" class="center mt h"><div class="row" style="justify-content:center"><button class="btn" data-click="app.rateFlash(true)">✓ Got it [G]</button> <button class="btn amber" data-click="app.rateFlash(false)">✗ Review again [M]</button></div><div class="mt">${this.extraBtns(st)}</div></div>`;
    setTimeout(()=>{const f=$('fc');f&&f.focus()},50);
  },
  flip(){const f=$('fc');if(!f)return;f.classList.toggle('flipped');if(f.classList.contains('flipped'))$('fc-act').classList.remove('h')},
  rateFlash(ok){
    const S=this.session,st=this.cur();if(!S.active||S.answered||!$('fc')||!$('fc').classList.contains('flipped'))return;
    S.answered=true;S.graded++;
    if(ok){S.correct++;this.recordRunDomain(st.domain,1);S.xp+=10;sfx.ok()}else{this.recordRunDomain(st.domain,0);sfx.bad();S.missed.push({t:st.front,kw:kwFor(st),d:st.domain})}
    if(st.srId)this.srResult(st.srId,ok);else if(!ok&&!st.drill)this.srAdd('flash',{front:st.front,back:st.back,say:st.say||''},st.domain);
    this.xpBadge();const stepNo=S.step;setTimeout(()=>{if(this.session===S&&S.active&&S.step===stepNo)this.advance()},250);
  },
  render_mcq(st){
    if(isMulti(st))return this.mxRender(st);
    const S=this.session,opts=st.options.map((o,i)=>`<button class="btn opt" data-click="app.answerMCQ(${i})"><span class="dim">[${i+1}]</span> ${esc(o)}</button>`).join('');
    $('step-area').innerHTML=`<div style="max-width:760px;margin:0 auto">
      ${st.story?`<div class="box dim mb small"><span class="tag a">briefing</span><p class="mb" style="margin-bottom:0">${esc(st.story)}</p></div>`:''}
      ${st.timeLimit?`<div class="bar a mb"><i id="tbar" style="width:100%"></i></div>`:''}
      <div class="box mb"><span class="tiny a upper">${st.incident?'Decision '+esc(st.time?'· '+st.time:''):'Scenario'}</span><div class="qtext" style="font-size:16px;margin:6px 0 0">${qHtml(st.question)}</div></div>
      <div id="mcq-opts">${opts}</div><div id="mcq-fb" class="box mt h"></div>
      <div class="right mt sticky-next"><button id="mcq-next" class="btn h" data-click="app.advance()">${S.step===S.steps.length-1?'Finish »':'Next »'}</button></div></div>`;
    this.rampMcq(st);this.confPrompt(st);
    if(st.timeLimit){
      this.timerLeft=st.timeLimit;const t0=Date.now();
      this.timer=setInterval(()=>{this.timerLeft=Math.max(0,st.timeLimit-(Date.now()-t0)/1000);const b=$('tbar');if(b)b.style.width=(100*this.timerLeft/st.timeLimit)+'%';if(this.timerLeft<=0){this.clearTimer();this.answerMCQ(-1)}},100);
    }
  },
  answerMCQ(idx){
    const S=this.session,st=this.cur();if(!S.active||S.answered||st.type!=='mcq')return;
    this.undoSnap();S.answered=true;const rem=this.timerLeft;this.clearTimer();
    const timeout=idx<0,credit=timeout?0:this.rampFactor()*(st.credits?st.credits[idx]:(idx===st.correctIndex?1:0)),full=credit>=1;
    S.graded++;S.correct+=credit;this.recordRunDomain(st.domain,credit);this.recQ(st.question,credit);
    let gain=Math.round(50*credit);if(full&&st.timeLimit&&rem>0)gain+=Math.round(20*rem/st.timeLimit);if(!credit&&this.state.difficulty==='Hard')gain-=10;
    S.xp+=gain;
    const btns=[...document.querySelectorAll('#mcq-opts .opt')];btns.forEach(b=>b.disabled=true);
    if(!timeout)btns[idx].classList.add(credit>0?'right':'wrong');btns[st.correctIndex].classList.add('right');
    if(!st.drill){const d=this.state.domains[st.domain]||(this.state.domains[st.domain]={correct:0,total:0});d.total++;d.correct+=credit}
    if(st.srId)this.srResult(st.srId,full);else if(!full&&!st.drill&&!st.incident)this.srAdd('mcq',{question:st.question,options:st.options,correctIndex:st.correctIndex,correctExplanation:st.correctExplanation,wrongExplanations:st.wrongExplanations},st.domain);
    if(!full)S.missed.push({t:st.question.slice(0,90),kw:kwFor(st),d:st.domain});
    full?sfx.ok():sfx.bad();
    const lab=st.incident?(full?'OPTIMAL RESPONSE':credit>0?'ACCEPTABLE':timeout?'TOO SLOW':'RISKY CHOICE'):(full?'ACCESS GRANTED':credit>0?'PARTIAL':timeout?'TIME OUT':'ACCESS DENIED');
    const fb=$('mcq-fb');fb.classList.remove('h');fb.className='box mt '+(full?'':credit>0?'amber':'red');
    let h=`<b class="${full?'g':credit>0?'a':'r'}">${lab}</b>`;
    if(full)h+=`<p>${esc(st.correctExplanation)}</p>`;
    else{const w=!timeout&&st.wrongExplanations[idx];h+=(w?`<p class="a">${st.incident?'What happened':'Why this is wrong'}: ${esc(w)}</p>`:'')+`<p class="g">${st.incident?'Best move':'Correct logic'}: ${esc(st.correctExplanation)}</p>`}
    h+=`<div class="mt row">${this.extraBtns(st)}<button class="btn sm cyan" data-click="app.explainMore(${idx})">Ask AI to explain deeper</button></div><div id="explain" class="small mt"></div>`;
    fb.innerHTML=h;this.rampAfter(st,credit);this.mlogPrompt(st,credit);this.confAfter(st,credit);$('mcq-next').classList.remove('h');this.xpBadge();this.undoShow();
  },
  async explainMore(idx){
    const st=this.cur(),box=$('explain');
    if(!this.state.apiKey){box.innerHTML='<span class="a">Add an AI provider key in Settings to use this.</span>';return}
    box.innerHTML='<span class="c pulse">Thinking…</span>';
    try{
      const t=await gemini({system:'You are a concise Security+/CCNA tutor. Answer in under 150 words.',prompt:`Question: ${st.question}\nOptions: ${st.options.map((o,i)=>`${i+1}) ${o}`).join(' | ')}\nCorrect: ${st.options[st.correctIndex]}\nThe learner chose: ${idx>=0?st.options[idx]:'(ran out of time)'}\nExplain the underlying concept, why the right answer is right, and give one memory trick.`,temperature:.5,timeoutMs:30000});
      if(this.cur()===st)box.innerHTML=md(t);
    }catch(e){box.innerHTML=`<span class="r">${esc(e.message)}</span>`}
  },
  render_type(st){
    $('step-area').innerHTML=`<div style="max-width:640px;margin:0 auto"><div class="box mb"><span class="tiny a upper">Drill</span><p style="font-size:17px;margin:6px 0 0">${esc(st.prompt)}</p></div>
      <div class="row"><input id="ty-in" class="grow" autocomplete="off" spellcheck="false" placeholder="${esc(st.placeholder||'answer')}" data-keydown="app.answerType()" data-key="Enter"><button class="btn" data-click="app.answerType()">Submit</button></div>
      <div id="ty-fb" class="box mt h"></div><div class="right mt"><button id="ty-next" class="btn h" data-click="app.advance()">${this.session.step===this.session.steps.length-1?'Finish »':'Next »'}</button></div></div>`;
    setTimeout(()=>{const i=$('ty-in');i&&i.focus()},50);
  },
  answerType(){
    const S=this.session,st=this.cur(),inp=$('ty-in');if(!S.active||S.answered||!inp||!inp.value.trim())return;
    S.answered=true;const norm=x=>String(x).toLowerCase().replace(/\s+/g,'').replace(/^\//,''),ok=st.accept.some(a=>norm(a)===norm(inp.value));
    inp.disabled=true;S.graded++;
    if(ok){S.correct++;this.recordRunDomain(st.domain,1);S.xp+=15;sfx.ok();if(st.kind==='subnet')this.state.subnetCorrect++}else{this.recordRunDomain(st.domain,0);sfx.bad();S.missed.push({t:st.prompt,kw:kwFor(st),d:st.domain})}
    const fb=$('ty-fb');fb.classList.remove('h');fb.className='box mt '+(ok?'':'red');
    fb.innerHTML=`<b class="${ok?'g':'r'}">${ok?'CORRECT':'INCORRECT'}</b>${ok?'':`<p class="a">Answer: ${esc(st.accept[0])}</p>`}<p class="small">${esc(st.explain)}</p><div class="mt">${this.extraBtns(st)}</div>`;
    $('ty-next').classList.remove('h');this.xpBadge();
  },

};
