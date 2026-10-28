'use strict';
/* 28-confidence: optional "How sure are you?" rating before answering a practice MCQ.
   state.clog = [{id,k,ok,cp,t}] (additive, capped 600). k: sure | think | guess.
   A correct "guess" is a lucky guess: it is not treated as mastered (qs[id].l = 0, streak reset).
   A wrong "sure" is a confident error: flagged, returns in "Retry my misses".
   Never active in exam mode, timed drills, incidents or drills. Calibration summary shows on Coverage. */
Object.assign(app,{
  CONF_LEVELS:{sure:'Sure',think:'Think so',guess:'Guess'},
  confOn(st){const S=this.session;return this.state.conf!==false&&!!S&&S.active&&S.mode!=='exam'&&st&&st.type==='mcq'&&!st.drill&&!st.incident&&!st.timeLimit},
  confPrompt(st){
    const S=this.session;S.conf=null;
    if(!this.confOn(st))return;
    const box=document.getElementById('mcq-opts');if(!box)return;
    const btns=Object.entries(this.CONF_LEVELS).map(([k,v])=>`<button class="btn sm" data-conf="${k}" data-click="app.confSet('${k}')">${esc(v)}</button>`).join('');
    box.insertAdjacentHTML('beforebegin',`<div id="conf-row" class="small mb"><span class="dim">How sure are you? (optional)</span><div class="row" style="gap:6px;flex-wrap:wrap;margin-top:6px">${btns}</div></div>`);
  },
  confSet(k){
    const S=this.session;if(!S||!S.active||S.answered||!this.CONF_LEVELS[k])return;
    S.conf={step:S.step,k};
    document.querySelectorAll('#conf-row [data-conf]').forEach(b=>b.classList.toggle('cyan',b.getAttribute('data-conf')===k));
  },
  confAfter(st,credit){
    const S=this.session,c=S&&S.conf;
    if(!c||c.step!==S.step||!this.confOn(st))return;
    const k=c.k,full=credit>=1,s=this.state;
    if(!Array.isArray(s.clog))s.clog=[];
    const id=bankId(st.question);
    s.clog.push({id,k,ok:full?1:0,cp:String(SHORT2CERT[st.domain]||'').slice(0,30),t:localDate()});
    if(s.clog.length>600)s.clog.splice(0,s.clog.length-600);
    let note='';
    if(full&&k==='guess'){
      const r=(s.qs||{})[id];if(r){r.l=0;r.s=0}
      note='Correct, but you marked it a guess. A lucky guess is not mastery, so it stays in your review list.';
    }else if(!full&&k==='sure'){
      note='You were sure and it was wrong. These confident errors are the most dangerous gaps because you will not double-check them on exam day. It returns in your misses.';
    }
    document.querySelectorAll('#conf-row .btn').forEach(b=>b.disabled=true);
    const fb=document.getElementById('mcq-fb');
    if(note&&fb)fb.insertAdjacentHTML('beforeend',`<p class="small ${full?'a':'r'}">${esc(note)}</p>`);
    this.save&&this.save();
  },
  confStats(cert){
    const L=(Array.isArray(this.state.clog)?this.state.clog:[]).filter(e=>!cert||e.cp===cert).slice(-120);
    const o={sure:{n:0,c:0},think:{n:0,c:0},guess:{n:0,c:0}};
    L.forEach(e=>{const x=o[e.k];if(x){x.n++;x.c+=e.ok}});
    return{n:L.length,o};
  },
  confSummary(cert){
    const {n,o}=this.confStats(cert);if(n<10)return'';
    const pct=x=>x.n?Math.round(100*x.c/x.n)+'%':'--';
    const line=Object.keys(o).map(k=>`${this.CONF_LEVELS[k]} ${pct(o[k])} right (${o[k].n})`).join(' · ');
    let tip='Your confidence matches your results so far.';
    if(o.sure.n>=8&&o.sure.c/o.sure.n<.8)tip='Overconfident: your "Sure" answers are right only '+pct(o.sure)+'. Re-check anything you feel certain about; look at your confident errors in Retry my misses.';
    else if(o.guess.n>=8&&o.guess.c/o.guess.n>=.6)tip='Your guesses are right '+pct(o.guess)+' of the time: you know more than you think. Trust your first instinct more.';
    return`<div class="tiny dim mt">Confidence check (last ${n} rated): ${esc(line)}. ${esc(tip)}</div>`;
  }
});
