'use strict';
/* 27-exam-skills: mistake log (cause tags), exam-technique pacing drill + strategy card, last-48-hours pack.
   State: state.mlog = [{id,c,d,cp,t}] (additive, capped at 400). Offline, no AI. Not active in exam mode. */
Object.assign(app,{
  /* ---------- mistake log ---------- */
  MLOG_CAUSES:{gap:'Did not know it',misread:'Misread the question',trap:'Fell for a trap option',guess:'Guessed'},
  mlogPrompt(st,credit){
    const S=this.session;
    if(credit>=1||this.state.mlogPrompt===false||!S||!S.active||S.mode==='exam'||st.drill||st.incident||st.type!=='mcq')return;
    const fb=document.getElementById('mcq-fb');if(!fb)return;
    S.mlogStep=S.step;
    const btns=Object.entries(this.MLOG_CAUSES).map(([k,v])=>`<button class="btn sm" data-click="app.mlogTag('${k}')">${esc(v)}</button>`).join('');
    fb.insertAdjacentHTML('beforeend',`<div id="mlog-row" class="mt small"><span class="dim">Why did you miss it?</span><div class="row" style="gap:6px;flex-wrap:wrap;margin-top:6px">${btns}</div></div>`);
  },
  mlogTag(cause){
    const S=this.session;if(!S||!S.active||S.mlogStep!==S.step||!this.MLOG_CAUSES[cause])return;
    const st=this.cur(),s=this.state;if(!st||st.type!=='mcq')return;
    if(!Array.isArray(s.mlog))s.mlog=[];
    s.mlog.push({id:bankId(st.question),c:cause,d:String(st.domain||'').slice(0,30),cp:String(SHORT2CERT[st.domain]||'').slice(0,30),t:localDate()});
    if(s.mlog.length>400)s.mlog.splice(0,s.mlog.length-400);
    S.mlogStep=-1;this.save&&this.save();
    const r=document.getElementById('mlog-row');if(r)r.innerHTML='<span class="g">Logged: '+esc(this.MLOG_CAUSES[cause])+'.</span>';
  },
  mlogSummary(cert){
    const L=(Array.isArray(this.state.mlog)?this.state.mlog:[]).filter(e=>!cert||e.cp===cert).slice(-60);
    if(L.length<5)return'';
    const n={gap:0,misread:0,trap:0,guess:0};L.forEach(e=>{if(n[e.c]!==undefined)n[e.c]++});
    const top=Object.keys(n).sort((a,b)=>n[b]-n[a])[0];
    const tip={gap:'Mostly knowledge gaps: use "Drill weakest objectives" and the ramp hints.',misread:'Mostly misreads: slow down on the last line of each question. Try the technique drill.',trap:'Mostly traps: compare all four options before choosing. Try the technique drill.',guess:'Mostly guesses: review the objective first, then retry; a lucky guess is not mastery.'}[top];
    return`<div class="tiny dim mt">Your last ${L.length} logged misses: ${Object.entries(n).map(([k,v])=>esc(this.MLOG_CAUSES[k])+' '+v).join(' · ')}. ${tip}</div>`;
  },
  /* ---------- exam technique ---------- */
  paceBudget(cert){const e=EXAM_SPEC[cert];return e&&e.n&&e.min?Math.max(20,Math.round(e.min*60/e.n)):75},
  skillsPanel(f){
    const b=this.paceBudget(f.cert),e=EXAM_SPEC[f.cert];
    const fmt=e?`${e.n} questions in ${e.min} minutes`:'check the vendor page for the format';
    return`<details class="row-disc"><summary><b>Exam technique</b><span class="sum-r">pacing, traps, tools</span></summary><div class="disc-body">
      <div class="small" style="padding:6px 0"><p>Format used in this app: ${esc(fmt)}. That is about <b>${b} seconds per question</b>.</p>
      <ul><li>Read the last line first (what is actually asked), then the scenario. Watch <b class="kw">NOT</b>, <b class="kw">EXCEPT</b>, <b class="kw">BEST</b>, <b class="kw">FIRST</b>.</li>
      <li>Rule out two options, then choose. Change an answer only if you can name the reason.</li>
      <li>If a question passes twice its time budget, flag it and move on. Never leave a blank.</li>
      <li>Performance tasks take longer: many exams show them first. If your exam lets you flag and return, do them after the quick questions.</li></ul>
      <p class="tiny dim">General guidance only. Rules differ by vendor and can change (for example whether you can go back to earlier questions), so read the vendor's current exam page before test day.</p>
      <button class="btn cyan" data-click="app.startPace('${esc(f.id)}')">Pacing drill: 10 questions at ${b}s each</button></div></div></details>`;
  },
  startPace(fid){
    const f=(this.content.files||[]).find(x=>x.id===fid);if(!f)return;
    const {out}=this.pickSmart(fid,10);
    if(!out.length){toast('No questions loaded for this exam yet.','amber');return}
    if(!this.guardNew())return;
    const b=this.paceBudget(f.cert);
    this.startRun({mode:'weak',steps:shuffle(out).map(m=>({...mkMcqStep(m),timeLimit:b})),label:`Pacing drill · ${b}s per question`});
  },
  /* ---------- last 48 hours ---------- */
  cramOpen(fid){
    const f=(this.content.files||[]).find(x=>x.id===fid);if(!f)return;
    const qs=this.state.qs||{},mine=this.contentQs(fid);
    const groups=this.weakGroups(fid).filter(g=>g.n>0||g.lv<3).slice(0,5);
    const rank=m=>{const r=qs[bankId(m.q)];return !r?2:r.l===0?0:1+(r.c/Math.max(1,r.n))};
    const keys=[];const seenQ=new Set();
    groups.forEach(g=>[...g.qs].sort((a,b)=>rank(a)-rank(b)).filter(m=>rank(m)<2).slice(0,3).forEach(m=>{if(!seenQ.has(m.q)){seenQ.add(m.q);keys.push({g,m})}}));
    const missed=mine.filter(m=>{const r=qs[bankId(m.q)];return r&&r.l===0&&!seenQ.has(m.q)}).slice(0,8);
    const date=this.examDateFor(f.cert),dl=date?Math.round((new Date(date+'T00:00:00')-new Date(localDate()+'T00:00:00'))/864e5):null;
    const L='ABCD',fact=m=>`<li class="mt"><b>${esc(String(m.q).slice(0,160))}</b><br><span class="g">${esc(m.o[m.a])}</span><br><span class="tiny dim">${esc(String(m.why||'').slice(0,240))}</span></li>`;
    const dom=(f.exams[this.examFor(f)]||{}).domains||[];
    const rows=dom.map(d=>{const dl2=mine.filter(m=>m.d===d.short);let n=0,c=0;dl2.forEach(m=>{const r=qs[bankId(m.q)];if(r&&r.n){n+=r.n;c+=r.c}});return`<tr><td>${esc(d.title||d.short)}</td><td>${esc(String(d.weight||''))}%</td><td>${n?Math.round(100*c/n)+'%':'--'}</td></tr>`}).join('');
    const html=`<div class="box" id="cram-box"><div class="row" style="gap:8px"><h2 class="grow" style="margin:0">Last 48 hours · ${esc(f.cert)}</h2><button class="btn sm" data-click="app.cramPrint()">Print</button><button class="btn sm" data-click="app.cramClose()">Close</button></div>
      <p class="small dim">${dl===null?'Set an exam date on the Progress tab to see the countdown.':dl<0?'Your exam date has passed.':dl+' day'+(dl===1?'':'s')+' to go.'} Built from your own results. It has not been checked by an expert.</p><p class="small"><b>${esc(this.gateLine(f.cert))}</b></p>
      <h3>Plan</h3><ul class="small"><li><b>Two days out:</b> work the weak objectives below, then one short drill. Stop at a sensible hour.</li><li><b>Day before:</b> read this page and your missed questions once. No new topics. Prepare ID, route and confirmation. Sleep.</li><li><b>Exam day:</b> eat, arrive early, use the first minute to breathe and note your pacing (${this.paceBudget(f.cert)}s per question).</li></ul>
      <h3>Weakest objectives</h3><p class="small">${groups.length?groups.map(g=>esc(g.ob?g.ob+' ('+g.d+')':g.d)).join(' · '):'Answer more questions to find them.'}</p>
      <h3>Key facts to re-read</h3><ul class="small" style="padding-left:18px">${keys.map(x=>fact(x.m)).join('')||'<li>Answer some questions first.</li>'}</ul>
      ${missed.length?`<h3>Other misses</h3><ul class="small" style="padding-left:18px">${missed.map(fact).join('')}</ul>`:''}
      ${rows?`<h3>Your accuracy by domain</h3><div class="tbl-wrap"><table><thead><tr><th>Domain</th><th>Weight</th><th>Accuracy</th></tr></thead><tbody>${rows}</tbody></table></div>`:''}</div>`;
    this.cramClose();
    const d=document.createElement('div');d.id='cram';d.className='modal';d.innerHTML=html;document.body.appendChild(d);
  },
  cramClose(){const d=document.getElementById('cram');if(d)d.remove()},
  cramPrint(){window.print()}
});
