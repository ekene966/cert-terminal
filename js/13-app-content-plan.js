'use strict';
/* app methods: 13-app-content-plan (added onto the app object defined in 10-app.js) */
Object.assign(app,{
  /* ---------- content files, exam version, coverage ---------- */
  examFor(f){return f.cert==='Security+'&&f.exams[secCode()]?secCode():Object.keys(f.exams)[0]},
  buildIdx(){this.objIdx=new Map();MCQ_BANK.forEach(m=>{if(m.ob||m.cp)this.objIdx.set(bankId(m.q),m)})},
  recQ(question,credit){
    const id=bankId(question);
    if(!this.objIdx||!this.objIdx.has(id)){if(this.aiIdx&&this.aiIdx.has(id))this.recAi(id,credit);return}
    const s=this.state;if(!s.qs)s.qs={};
    const r=s.qs[id]||(s.qs[id]={n:0,c:0});r.n++;r.c+=credit;r.t=localDate();r.l=credit>=1?1:0;r.s=credit>=1?(r.s||0)+1:0;try{this.snap(id,credit);this.afterAnswer(id)}catch(e){}
  },
  /* v14: content files load per cert. Manifest v1 = ["file.json"] (all load); v2 = [{file,cert,core,title,q}].
     Needed = myCerts + active track (Mixed = Security+ and CCNA); with nothing chosen, the "core" files load. */
  neededCerts(){
    const s=this.state,set=new Set([...(s.myCerts||[]),...(this.extraCerts||[])]);
    if(s.track==='Mixed'){set.add('Security+');set.add('CCNA')}else if(s.track)set.add(s.track);
    return set;
  },
  parseManifest(m){
    const ok=x=>typeof x==='string'&&/^[a-z0-9][a-z0-9._-]*\.json$/i.test(x);
    return(Array.isArray(m&&m.files)?m.files:[]).slice(0,60).map(e=>typeof e==='string'?{file:e}:e&&typeof e==='object'?{file:e.file,cert:typeof e.cert==='string'?e.cert.slice(0,30):'',core:!!e.core,title:String(e.title||'').slice(0,80),q:+e.q||0}:null).filter(e=>e&&ok(e.file));
  },
  wantFile(e){
    if(!e.cert)return true;                                   /* v1 entry: unknown cert, always load */
    const need=this.neededCerts(),own=[...need].some(c=>TRACK_META[c]&&TRACK_META[c].exam);
    return need.has(e.cert)||(!own&&e.core);
  },
  async loadContent(){
    const C=this.content={files:[],avail:[],msg:'',errs:[],loaded:false};
    if(!/^https?:$/.test(location.protocol)){C.msg='Opened as a file, so the hosted question files could not be loaded. Host the app (see DEPLOY.md) or import packs in Settings.';this.afterContent();return}
    try{
      const mr=await fetch('content/manifest.json',{cache:'no-cache'});if(!mr.ok)throw new Error('manifest '+mr.status);
      C.avail=this.parseManifest(await mr.json());C.loaded=true;
    }catch(e){C.msg='Question files not loaded ('+e.message+'). Built-in questions and your imported packs still work.'}
    await this.ensureContent();
  },
  async ensureContent(extra){
    if(extra&&extra.length){this.extraCerts=[...new Set([...(this.extraCerts||[]),...extra])]}
    const C=this.content;if(!C||!C.loaded){return}
    const have=new Set(C.files.map(f=>f.file));let added=0;
    for(const e of C.avail){
      if(have.has(e.file)||!this.wantFile(e))continue;
      C.errs=C.errs.filter(x=>!x.startsWith(e.file+':'));   /* a retry replaces the old error instead of stacking */
      try{
        const r=await fetch('content/'+e.file,{cache:'no-cache'});if(!r.ok)throw new Error('HTTP '+r.status);
        const j=await r.json();
        if(!j||j.format!=='cert-terminal-content'||!TRACK_META[j.cert]||!Array.isArray(j.questions)||!j.exams||typeof j.exams!=='object')throw new Error('not a content file');
        C.files.push({file:e.file,id:String(j.id||e.file).replace(/[^\w-]/g,'').slice(0,30)||e.file,cert:j.cert,rev:String(j.rev||'').slice(0,30),review:String(j.review||'').slice(0,160),checked:String(j.checked||'').slice(0,10),exams:j.exams,questions:j.questions});added++;
      }catch(err){C.errs.push(e.file+': '+err.message+(navigator.onLine===false?' (you are offline; it downloads when you are back online)':''))}
    }
    this.rebuildContent();this.afterContent();
  },
  afterContent(){
    try{if(!$('v-dash').classList.contains('h'))this.renderDash();if(!$('v-cov').classList.contains('h'))this.renderCov()}catch(e){}
  },
  rebuildContent(){
    const C=this.content;if(!C)return;
    for(let i=MCQ_BANK.length-1;i>=0;i--)if(MCQ_BANK[i].cp)MCQ_BANK.splice(i,1);
    C.errs=C.errs.filter(x=>!x.startsWith('~'));
    for(const f of C.files){
      const code=this.examFor(f),qs=f.questions.filter(q=>q&&typeof q==='object'&&(!Array.isArray(q.exams)||q.exams.includes(code)));
      let p;try{p=packParse(JSON.stringify({name:f.id,track:f.cert,questions:qs}),f.id,[],6000)}catch(e){C.errs.push('~'+f.id+': '+e.message);f.nq=0;continue}
      p.mcq.forEach(m=>MCQ_BANK.push({...m,cp:f.id}));
      f.nq=p.mcq.length;f.rej=p.errors.length;p.errors.slice(0,5).forEach(x=>C.errs.push('~'+f.id+' #'+x.row+': '+x.msg));
    }
    this.buildIdx();
  },

  /* ---------- v12: targeted practice and study plan ---------- */
  contentQs(fid){const hid=hiddenSet();return MCQ_BANK.filter(m=>m.cp&&(!fid||m.cp===fid)&&!hid.has(bankId(m.q)))},
  missedIds(fid){const qs=this.state.qs||{};return this.contentQs(fid).filter(m=>{const r=qs[bankId(m.q)];return r&&r.l===0})},
  weakGroups(fid){
    const f=(this.content.files||[]).find(x=>x.id===fid);if(!f)return[];
    const ex=f.exams[this.examFor(f)]||{},wt={};(ex.domains||[]).forEach(d=>{wt[d.short]=+d.weight||10});
    const qs=this.state.qs||{},g=new Map();
    this.contentQs(fid).forEach(m=>{const k=m.d+'|'+(m.ob||''),o=g.get(k)||{k,d:m.d,ob:m.ob||'',qs:[],n:0,c:0};const r=qs[bankId(m.q)];if(r&&r.n){o.n+=r.n;o.c+=r.c}o.qs.push(m);g.set(k,o)});
    return[...g.values()].map(o=>{const lv=o.ob?this.objLevel(fid,o.ob).lv:0;return{...o,lv,score:(1-(o.c+1)/(o.n+2))*(1+(wt[o.d]||10)/50)*(lv===3?.3:1)}}).sort((a,b)=>b.score-a.score);
  },
  pickWeak(fid,n){
    const qs=this.state.qs||{},groups=this.weakGroups(fid).slice(0,4);
    const rank=m=>{const r=qs[bankId(m.q)];return !r?1:r.l===0?0:2+(r.c/Math.max(1,r.n))};
    const lists=groups.map(g=>[...g.qs].sort((a,b)=>rank(a)-rank(b)||Math.random()-.5));
    const out=[];for(let i=0;out.length<n&&lists.some(l=>l.length);i++){const l=lists[i%lists.length];if(l.length)out.push(l.shift())}
    return{out,groups};
  },
  startWeak(fid,n=10){
    const {out,groups}=this.pickSmart(fid,n);
    if(!out.length){toast('No questions loaded for this exam yet.','amber');return}
    if(!this.guardNew())return;
    const names=groups.slice(0,3).map(g=>g.ob||g.d).join(', ');
    this.startRun({mode:'weak',steps:shuffle(out).map(mkMcqStep),label:`${n===5?'5-minute session':'Weakest objectives'} · ${names}`});
  },
  startMisses(fid){
    const qs=this.state.qs||{},list=this.missedIds(fid).sort((a,b)=>String(qs[bankId(b.q)].t).localeCompare(String(qs[bankId(a.q)].t))).slice(0,15);
    if(!list.length){toast('No missed questions to retry. Nice.','g');return}
    if(!this.guardNew())return;
    this.startRun({mode:'misses',steps:shuffle(list).map(mkMcqStep),label:`Retry my misses · ${list.length} questions`});
  },
  examDateFor(cert){const s=this.state;return(s.examDates&&s.examDates[cert])||s.examDate||''},
  setExamDate(cert,v){const s=this.state;if(!s.examDates)s.examDates={};if(/^\d{4}-\d{2}-\d{2}$/.test(v))s.examDates[cert]=v;else delete s.examDates[cert];this.save();this.renderCov();try{this.renderDash()}catch(e){}},
  planNums(f){
    const s=this.state,mine=this.contentQs(f.id),qs=s.qs||{},today=localDate();
    const unseen=mine.filter(m=>!(qs[bankId(m.q)]||{}).n).length,answeredToday=mine.filter(m=>(qs[bankId(m.q)]||{}).t===today).length;
    const d=this.examDateFor(f.cert),dl=d?dayNum(d)-dayNum(today):null;
    return{unseen,answeredToday,dl,date:d,perDay:dl!==null&&dl>0?Math.ceil(unseen/dl):null,total:mine.length};
  },
  certReadiness(f){
    const ex=f.exams[this.examFor(f)]||{},qs=this.state.qs||{},mine=this.contentQs(f.id);let tot=0,wsum=0,answers=0,seen=0;
    (ex.domains||[]).forEach(d=>{
      const dl=mine.filter(m=>m.d===d.short);if(!dl.length)return;
      let n=0,c=0,sn=0;dl.forEach(m=>{const r=qs[bankId(m.q)];if(r&&r.n){sn++;n+=r.n;c+=r.c}});
      const acc=(c+1)/(n+2),cov=sn/dl.length;answers+=n;seen+=sn;
      tot+=(+d.weight||0)*acc*(0.5+0.5*cov);wsum+=+d.weight||0;
    });
    return{pct:wsum&&answers>=20?Math.round(100*tot/wsum):null,answers,seen};
  },
  planLine(f){
    const n=this.planNums(f),rd=this.certReadiness(f);
    let t=rd.pct===null?`Readiness: answer about 20 questions first (${rd.answers} so far). `:`Readiness ${rd.pct}% (a rough guide from ${rd.answers} answers, weighted by exam domains and how much you have covered; not a pass prediction). `;
    if(!n.date)return t+`${n.unseen} not seen yet. Set an exam date to get a daily target.`;
    if(n.dl<0)return t+`That exam date has passed. Update it below.`;
    if(n.dl===0)return t+`Exam day. A light review beats cramming.`;
    const mocks=[21,7].filter(x=>n.dl>x).map(x=>`${addDays(localDate(),n.dl-x)} (T-${x})`);
    t+=`${n.dl} days to go. `;
    t+=n.unseen?`${n.unseen} unseen → about ${n.perDay} new a day to see them all once (${n.answeredToday} answered today). `:`You have seen every question; spend the time on weak objectives and misses. `;
    t+=mocks.length?`Suggested full-length mocks: ${mocks.join(', ')}.`:`Take a full-length mock this week if you have not.`;
    return t;
  },
  covPractice(f){
    const s=this.state,rel=s.track==='Mixed'?['Security+','CCNA'].includes(f.cert):s.track===f.cert;
    if(!rel)return'';
    const miss=this.missedIds(f.id).length,wk=this.weakGroups(f.id).slice(0,3).map(g=>`${esc(g.ob||g.d)}`).join(', ');
    let g=null;try{g=this.gateEval(f.cert)}catch(e){}
    const aiLine=(()=>{const a=this.aiStats(f.id);return a.cached?`<div class="tiny dim mt">AI practice so far: ${a.cached} saved · ${a.answered} answered${a.acc!==null?' · '+a.acc+'%':''} (kept separate from your built-in stats; AI questions are not expert-reviewed).</div>`:''})();
    return`<div class="cc-actions"><button class="btn cyan" data-click="app.startWeak('${esc(f.id)}')">Drill weakest objectives (10)</button><button class="btn amber" data-click="app.startMisses('${esc(f.id)}')" ${miss?'':'disabled'}>Retry my misses (${miss})</button>${this.scnBtn(f.id)}${s.apiKey?`<button class="btn" data-click="app.startAi('${esc(f.id)}')">AI practice: weakest objective</button>`:''}</div>
      <details class="row-disc" open><summary><span>Study plan</span><span class="sum-r">${esc(this.examDateFor(f.cert)||'')}</span></summary><div class="disc-body"><div class="small">${esc(this.planLine(f))}</div>
        <label class="row-field">Exam date <input type="date" style="width:auto" value="${esc(this.examDateFor(f.cert))}" data-change="app.setExamDate('${esc(f.cert)}',this.value)"></label>
        <div class="small mt">${(()=>{const c=this.levelSummary(f);return'Levels: '+LEVEL_NAMES.map((n,i)=>`<span class="lvl lv${i}">${c[i]} ${n}</span>`).join(' ')})()}</div>
        <div class="tiny dim mt">Weakest right now: ${wk||'--'} (never-seen objectives count as uncertain, and bigger exam domains weigh more).</div>${aiLine}${this.mlogSummary(f.cert)}${this.confSummary(f.cert)}</div></details>
      <details class="row-disc gate-wrap"><summary><span>Readiness gate</span>${g?`<span class="tag ${g.verdict==='READY'?'g':g.verdict==='ALMOST'?'a':'r'}">${g.verdict}</span>`:''}<span class="sum-r">${g?g.met+' of '+g.total+' checks':''}</span></summary><div class="disc-body">${this.gatePanel(f)}</div></details>
      ${this.skillsPanel(f)}
      <button class="practice-choice cram-row" data-click="app.cramOpen('${esc(f.id)}')"><span class="choice-icon">${ic('timer')}</span><span><b>Last-48-hours pack</b><small>A printable plan for the final two days</small></span><span class="choice-arrow">→</span></button>`;
  },

  dashPlan(f){const n=this.planNums(f);if(!n.date||n.dl<0)return'';return`${n.dl}d left`+(n.perDay?` · ${n.answeredToday} answered today, target ${n.perDay} new`:'')},
  dashPractice(){
    const files=(this.content&&this.content.files||[]).filter(f=>f.nq&&(this.state.track==='Mixed'?['Security+','CCNA'].includes(f.cert):this.state.track===f.cert));
    if(!files.length)return'';
    const rows=files.map(f=>{const miss=this.missedIds(f.id).length;return`<div class="row" style="gap:8px;margin:4px 0"><span class="tag c">${esc(f.cert)}</span><span class="tiny dim">${esc(this.dashPlan(f))}</span><button class="btn cyan" data-click="app.startWeak('${esc(f.id)}')">Drill weakest objectives</button><button class="btn amber" data-click="app.startMisses('${esc(f.id)}')" ${miss?'':'disabled'}>Retry misses (${miss})</button></div>`}).join('');
    return`<div class="box mb"><div class="tiny dim upper">Targeted practice</div>${rows}<div class="tiny dim mt">Plan and per-objective detail are on the Progress tab.</div></div>`;
  },
  covNotebook(){
    const qs=this.state.qs||{},miss=this.missedIds().sort((a,b)=>String(qs[bankId(b.q)].t).localeCompare(String(qs[bankId(a.q)].t)));
    if(!miss.length)return`<div class="box mb"><h2>Mistakes notebook</h2><p class="small dim">Nothing here yet. Questions you miss will be listed with the answer and why, until you get them right.</p></div>`;
    const L='ABCD';
    const items=miss.slice(0,40).map(m=>`<details class="mt"><summary class="small"><span class="tiny dim">${esc(m.ob||m.d)}</span> ${esc(m.q)}</summary><div class="small mt"><b class="g">${L[m.a]}. ${esc(m.o[m.a])}</b><div class="dim">${esc(m.why)}</div>${m.rf?`<div class="tiny"><a href="${esc(m.rf)}" target="_blank" rel="noopener noreferrer">official reference</a></div>`:''}</div></details>`).join('');
    return`<div class="box mb"><div class="row" style="justify-content:space-between;gap:8px"><h2>Mistakes notebook <span class="tiny dim">(${miss.length})</span></h2><button class="btn" data-click="app.exportAnki()">Export for Anki</button></div>${items}${miss.length>40?`<div class="tiny dim mt">Showing the 40 most recent.</div>`:''}</div>`;
  },
  exportAnki(){
    const miss=this.missedIds();if(!miss.length){toast('No missed questions to export.','amber');return}
    const L='ABCD',c=x=>String(x).replace(/[\t\r\n]+/g,' ').trim();
    const rows=miss.map(m=>[c(m.q+'  '+m.o.map((o,i)=>L[i]+') '+o).join('  ')),c(L[m.a]+') '+m.o[m.a]+' — '+m.why),c(m.cp+' '+(m.ob||m.d))].join('\t'));
    this.dlText('cert-terminal-misses-'+localDate()+'.tsv',rows.join('\n'),'text/tab-separated-values');
    toast('Exported '+miss.length+' cards. In Anki: File > Import, fields separated by tab.','g');
  },

  snap(id,credit){
    const s=this.state,t=localDate(),m=this.objIdx&&this.objIdx.get(id);if(!s.hist)s.hist={};
    const e=s.hist[t]||(s.hist[t]={n:0,c:0,rd:{}});e.n++;e.c+=credit;
    const f=m&&(this.content.files||[]).find(x=>x.id===m.cp);
    if(f){const r=this.certReadiness(f);if(r.pct!==null)e.rd[f.cert]=r.pct}
    const ks=Object.keys(s.hist).sort();if(ks.length>120)ks.slice(0,ks.length-120).forEach(k=>delete s.hist[k]);
  },
  covChart(){
    const s=this.state,H=s.hist||{},today=localDate(),days=Array.from({length:30},(_,i)=>addDays(today,i-29));
    const act=days.filter(d=>H[d]);
    if(act.length<2)return`<div class="box mb"><h2>Progress</h2><p class="small dim">A chart of questions per day and readiness appears after two days of practice.</p></div>`;
    const W=600,Hh=170,pl=28,pr=8,pt=10,pb=22,iw=W-pl-pr,ih=Hh-pt-pb,bw=iw/30;
    const mx=Math.max(10,...days.map(d=>H[d]?H[d].n:0)),x=i=>pl+i*bw+bw/2,y=v=>pt+ih*(1-v/100);
    const bars=days.map((d,i)=>{const n=H[d]?H[d].n:0;if(!n)return'';const bh=ih*n/mx;return`<rect x="${(pl+i*bw+2).toFixed(1)}" y="${(pt+ih-bh).toFixed(1)}" width="${(bw-4).toFixed(1)}" height="${bh.toFixed(1)}" fill="#8a8a8a" opacity=".45"><title>${d}: ${n} answered, ${Math.round(100*H[d].c/n)}% correct</title></rect>`}).join('');
    const certs=[...new Set(act.flatMap(d=>Object.keys(H[d].rd||{})))],cols=['#00ff41','#00ffff','#ffb000','#c084fc','#ff3b5c'];
    const lines=certs.map((c,k)=>{let last=null;const pts=[];days.forEach((d,i)=>{const v=H[d]&&H[d].rd&&H[d].rd[c];if(v!==undefined){pts.push(`${x(i).toFixed(1)},${y(v).toFixed(1)}`);last=v}});
      return pts.length?`<polyline fill="none" stroke="${cols[k%5]}" stroke-width="2" points="${pts.join(' ')}"/>${pts.slice(-1).map(q=>`<circle cx="${q.split(',')[0]}" cy="${q.split(',')[1]}" r="3" fill="${cols[k%5]}"/>`).join('')}`:''}).join('');
    const grid=[0,50,100].map(v=>`<line x1="${pl}" x2="${W-pr}" y1="${y(v)}" y2="${y(v)}" stroke="#333"/><text x="2" y="${y(v)+4}" fill="#8a8a8a" font-size="10">${v}</text>`).join('');
    const legend=certs.map((c,k)=>`<span class="tiny" style="color:${cols[k%5]}">━ ${esc(c)}</span>`).join(' ');
    return`<div class="box mb"><h2>Progress <span class="tiny dim">· last 30 days</span></h2><svg class="chart" viewBox="0 0 ${W} ${Hh}" style="width:100%;height:auto" role="img" aria-label="Questions answered per day (bars) and readiness per cert (lines)">${grid}${bars}${lines}<text x="${pl}" y="${Hh-6}" fill="#8a8a8a" font-size="10">${days[0].slice(5)}</text><text x="${W-pr-30}" y="${Hh-6}" fill="#8a8a8a" font-size="10">${today.slice(5)}</text></svg><div class="tiny dim">Bars: questions answered per day (hover for accuracy). Lines: readiness %, a rough guide.</div><div class="row" style="gap:10px">${legend}</div></div>`;
  },
  downloadFlagReport(){
    const f=this.state.flagged;if(!f.length){toast('Nothing reported yet.','amber');return}
    this.dlText('cert-terminal-reports-'+localDate()+'.json',JSON.stringify({app:'CERT//TERMINAL v12',reports:f},null,2));
  },

  dashHeroOpen(){try{return this.dashHero()}catch(e){return''}},
  quickBtn(){
    const f=this.quickFile();if(!f)return'';
    return`<button class="btn block mt" data-click="app.startQuick()">${ic('timer')} 5-minute session · ${esc(f.cert)}</button>`;
  },
  quickFile(){
    const s=this.state,fs=(this.content&&this.content.files||[]).filter(f=>f.nq&&(s.track==='Mixed'?['Security+','CCNA'].includes(f.cert):s.track===f.cert));
    if(!fs.length)return null;
    return fs.slice().sort((a,b)=>this.missedIds(b.id).length-this.missedIds(a.id).length)[0];
  },
  startQuick(){const f=this.quickFile();if(f)this.startWeak(f.id,5)},
  setSecVer(v){
    if(!SEC_VERS[v])return;const s=this.state;s.secVer=v;applySecVer(v);this.rebuildContent();this.save();
    toast('Security+ set to '+v+' ('+SEC_VERS[v].code+'). Exam weights updated.','g');
  },
  renderCov(){
    const el=$('v-cov');if(!el)return;const s=this.state,C=this.content||{files:[],msg:'',errs:[]},qs=s.qs||{};
    let h=`<div class="intro"><h2>Exam coverage</h2><p class="small dim">For each official exam objective: how many questions the app has, how many you have seen, and your accuracy on them. Questions are AI-written and checked by AI; they are not expert-reviewed. Use ⚑ Report on anything wrong.</p></div>`;
    if(C.msg)h+=`<div class="box amber mb small">${esc(C.msg)}</div>`;
    if(!C.files.length&&!C.msg)h+=`<div class="box amber mb small">No question files loaded yet.</div>`;
    for(const f of C.files){
      const code=this.examFor(f),ex=f.exams[code]||{},mine=MCQ_BANK.filter(m=>m.cp===f.id);
      const stat=list=>{let seen=0,n=0,c=0;list.forEach(m=>{const r=qs[bankId(m.q)];if(r&&r.n){seen++;n+=r.n;c+=r.c}});return{total:list.length,seen,acc:n?Math.round(100*c/n):null}};
      const all=stat(mine),pct=a=>a===null?'--':a+'%';
      const rel=s.track==='Mixed'?['Security+','CCNA'].includes(f.cert):s.track===f.cert;let g=null;try{if(rel)g=this.gateEval(f.cert)}catch(e){}
      const gp=g?Math.round(100*g.met/g.total):null,vt=g?(g.verdict==='READY'?'g':g.verdict==='ALMOST'?'a':'r'):'',vc=g?(g.verdict==='READY'?'tint':g.verdict==='ALMOST'?'amber':'red'):'';
      h+=`<section class="box cert-card mb"><div class="cc-head">${g?`<span class="ring" role="img" aria-label="${gp}% of readiness checks met" style="--p:${gp};--c:var(--${vc})"><b>${gp}%</b></span>`:''}<div class="cc-title"><h2>${esc(f.cert)}</h2><div class="tiny dim">${esc(ex.label||code)}${g?` <span class="tag ${vt}">${g.verdict}</span>`:''}</div></div></div>`;
      h+=`<div class="cc-stats"><div><b>${all.total}</b><span>questions</span></div><div><b>${all.seen}</b><span>seen</span></div><div><b>${pct(all.acc)}</b><span>accuracy</span></div></div>`;
      h+=this.covPractice(f);
      h+=`<details class="row-disc"><summary><b>Objective-by-objective detail</b><span class="sum-r">${(ex.domains||[]).length} domains</span></summary><div class="disc-body">`;
      (ex.domains||[]).forEach(d=>{
        const dl=mine.filter(m=>m.d===d.short),ds=stat(dl);
        h+=`<div class="mt"><div class="row" style="justify-content:space-between;gap:8px"><b>${esc(d.id)} ${esc(d.title)} <span class="tiny dim">· ${+d.weight||0}% of exam</span></b><span class="tiny">${ds.total} q · ${ds.seen} seen · ${pct(ds.acc)}</span></div>`;
        (d.objectives||[]).forEach(o=>{
          const ol=dl.filter(m=>m.ob===o.id),os=stat(ol),gap=!os.total;
          const lvl=gap?'':this.lvChip(this.objLevel(f.id,o.id).lv),aib=(s.apiKey&&!gap)?` <button class="btn sm" title="Write 5 new AI practice questions on this objective" data-click="app.startAi('${esc(f.id)}','${esc(o.id)}')">AI +5</button>`:'';
          h+=`<div class="row small" style="gap:8px;padding:2px 0;align-items:flex-start"><span class="tiny dim" style="min-width:30px">${esc(o.id)}</span><span class="grow ${gap?'dim':''}">${esc(o.title)}</span>${lvl}<span class="tiny ${gap?'a':''}" style="white-space:nowrap">${gap?'no questions yet':`${os.total} q · ${os.seen} seen · ${pct(os.acc)}`}</span>${aib}</div>`;
        });
        if(!(d.objectives||[]).length)h+=`<div class="tiny dim">Objective list for this exam version is not loaded; domain totals only.</div>`;
        h+=`</div>`;
      });
      h+=`</div></details>`;
      h+=`<details class="row-disc"><summary>Source and version</summary><div class="disc-body tiny dim">objectives checked ${esc(ex.checked||f.checked||'?')}${f.rev?' · pack '+esc(f.rev):''}${ex.status?'<br>'+esc(ex.status)+(ex.source?` · <a href="${esc(ex.source)}" target="_blank" rel="noopener noreferrer">official page</a>`:''):''}${f.review?`<div class="a" style="margin-top:6px">${esc(f.review)}</div>`:''}</div></details></section>`;
    }
    h+=this.covChart();h+=this.covNotebook();
    const errs=(C.errs||[]).map(x=>x.replace(/^~/,''));
    if(errs.length)h+=`<div class="box amber mb tiny">Skipped: ${errs.slice(0,6).map(esc).join(' · ')}</div>`;
    el.innerHTML=h;
  },

  async renderOffline(){
    const el=$('off-status');if(!el)return;
    const rows=[],https=/^https?:$/.test(location.protocol),sw='serviceWorker' in navigator;
    rows.push(!https?'⚠ Opened as a file: installing and offline use need the app hosted (see DEPLOY.md).':!sw?'⚠ This browser has no service worker support.':navigator.serviceWorker.controller?'✓ The app opens offline (service worker active).':'… Registering the service worker; reload once.');
    const oc=await this.offContent();let retry=false;
    if(oc){retry=oc.missing.length>0;rows.push(retry?`⚠ Study content is NOT fully stored for offline use: ${oc.have} of ${oc.total} question files saved. Offline, the missing certs have no questions.`:`✓ All ${oc.total} question files are stored: study works offline.`)}
    else if(https&&sw)rows.push('… Could not check offline study content (no connection to the file list yet).');
    const py=await pyCacheInfo();
    rows.push(py.ok?`✓ Python runtime stored (${py.mb} MB): Python tickets work offline.`:'○ Python runtime not stored yet.');
    try{if(navigator.storage&&navigator.storage.persisted)rows.push((await navigator.storage.persisted())?'✓ Storage is persistent.':'○ The browser may clear storage when space is low.')}catch(e){}
    el.innerHTML=rows.map(r=>`<div class="small">${esc(r)}</div>`).join('')+(retry?'<button class="btn sm mt" data-click="app.offRetry()">Retry downloading study content</button>':'');
    const b=$('btn-install');if(b)b.classList.toggle('h',!(this.pwa&&this.pwa.prompt));
  },
  /* which manifest question files are in the offline cache: separate from "the app shell is installed" */
  async offContent(){
    try{
      if(typeof caches==='undefined'||!/^https?:$/.test(location.protocol))return null;
      const mr=await fetch('./content/manifest.json');if(!mr.ok)return null;
      const fs=this.parseManifest(await mr.json()).map(e=>e.file),miss=[];
      if(!fs.length)return null; // an empty or unreadable manifest is "unknown", never "all stored"
      for(const f of fs)if(!(await caches.match('./content/'+f)))miss.push(f);
      return{total:fs.length,have:fs.length-miss.length,missing:miss};
    }catch(e){return null}
  },
  async offRetry(){
    const oc=await this.offContent();if(!oc||!oc.missing.length){this.renderOffline();return}
    toast(`Downloading ${oc.missing.length} study file${oc.missing.length>1?'s':''}…`,'c');
    // the service worker caches each successful response; without one (first visit) the user is told to reload
    const r=await Promise.allSettled(oc.missing.map(f=>fetch('./content/'+f,{cache:'reload'}).then(x=>{if(!x.ok)throw new Error(x.status)})));
    const bad=r.filter(x=>x.status==='rejected').length;
    toast(bad?`${bad} file${bad>1?'s':''} still failed. Check your connection and retry.`:(navigator.serviceWorker&&navigator.serviceWorker.controller?'Study content saved for offline use.':'Downloaded. Reload once so the offline copy is kept.'),bad?'amber':'g');
    this.renderOffline();
  },
  async installApp(){const p=this.pwa&&this.pwa.prompt;if(!p)return;p.prompt();try{await p.userChoice}catch(e){}this.pwa.prompt=null;this.renderOffline()},
  async downloadPython(){
    if(!PyRunner.supported()){toast('This browser cannot run the Python sandbox.','red');return}
    if(typeof caches==='undefined'){toast('Offline storage needs the app opened from https:// or localhost.','amber');return}
    const b=$('btn-py');b.disabled=true;b.textContent='Downloading…';
    try{await PyRunner.start();toast('Python runtime stored for offline use.','g')}catch(e){toast('Download failed: '+e.message,'red')}
    b.disabled=false;b.textContent='Download Python for offline use';this.renderOffline();
  },
  async persistStorage(){try{const ok=await navigator.storage.persist();toast(ok?'Your data will be kept.':'The browser declined. Installing the app usually helps.',ok?'g':'amber')}catch(e){toast('Not supported in this browser.','amber')}this.renderOffline()},

});
