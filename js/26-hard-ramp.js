'use strict';
/* 26-hard-ramp: "learning ramp" for questions you keep missing (MCQ and PBQ).
   Offline, no AI. Never active in exam mode. Settings flag: state.ramp === false turns it off.
   Stats: MCQ use state.qs (already recorded); PBQ use new state.pqs {n,c,l,t} (additive, old data loads). */
Object.assign(app,{
  rampOn(){const S=this.session;return this.state.ramp!==false&&!!S&&S.active&&S.mode!=='exam'},
  /* 0 normal, 1 tricky, 2 stubborn */
  rampLevel(id,store){
    const r=(this.state[store]||{})[id];if(!r||r.n<2)return 0;
    const acc=r.c/r.n;
    if(r.n>=3&&acc<.34)return 2;
    if(acc<.5||(r.l===0&&acc<.75))return 1;
    return 0;
  },
  rampFactor(){const S=this.session,r=S&&S.ramp;return r&&r.step===S.step?Math.max(.25,1-(r.kind==='pbq'?.15:.25)*r.hints):1},
  rampBanner(lvl,r,extra){
    const miss=r.n-Math.round(r.c);
    return `<div class="box amber mb" id="ramp-box"><b class="a">LEARNING RAMP · level ${lvl}</b> <span class="tiny dim">${lvl===2?'stubborn':'tricky'} · missed ${miss} of ${r.n} tries</span><p class="small" style="margin:6px 0">${lvl===2?'Slow down. Use the hints in order and say why before you commit. A miss queues easier building blocks.':'This one has tripped you before. Hints are optional and cost some credit.'}</p>${extra}<div id="ramp-out" class="small mt"></div></div>`;
  },
  /* ---- MCQ ---- */
  rampMcq(st){
    const S=this.session;S.ramp=null;
    if(!this.rampOn()||st.drill||st.incident||st.timeLimit||st.rampExtra)return;
    const id=bankId(st.question),lvl=this.rampLevel(id,'qs');if(!lvl)return;
    const r=this.state.qs[id];S.ramp={kind:'mcq',step:S.step,lvl,hints:0,id};
    const box=document.getElementById('mcq-opts');if(!box)return;
    box.insertAdjacentHTML('beforebegin',this.rampBanner(lvl,r,`<button class="btn sm amber" id="ramp-btn" data-click="app.rampHint()">Hint: rule out a wrong answer (−25% credit)</button>`));
  },
  rampHint(){
    const S=this.session,r=S&&S.ramp;if(!S||!S.active||!r||r.step!==S.step)return;
    if(r.kind==='pbq')return this.rampPbqHint();
    if(S.answered||r.hints>=r.lvl)return;
    const st=this.cur(),btns=[...document.querySelectorAll('#mcq-opts .opt')];
    const pool=btns.map((b,i)=>i).filter(i=>i!==st.correctIndex&&!btns[i].disabled);
    if(!pool.length)return;
    const i=pool[Math.floor(Math.random()*pool.length)];btns[i].disabled=true;btns[i].style.opacity='.35';
    r.hints++;
    const o=document.getElementById('ramp-out');if(o)o.textContent='Option ['+(i+1)+'] is ruled out. Credit now '+Math.round(this.rampFactor()*100)+'% at most.';
    const b=document.getElementById('ramp-btn');if(b&&r.hints>=r.lvl)b.classList.add('h');
  },
  /* after an answer: a miss (or a hinted answer) on a hard item queues easier same-domain questions */
  rampAfter(st,credit){
    const S=this.session,r=S.ramp;if(!r||r.step!==S.step||r.kind!=='mcq'||credit>=1)return;
    const hid=hiddenSet(),have=new Set(S.steps.map(x=>x.question));
    const pool=MCQ_BANK.filter(m=>m.d===st.domain&&m.q!==st.question&&!have.has(m.q)&&!hid.has(bankId(m.q))&&this.rampLevel(bankId(m.q),'qs')===0);
    const take=shuffle(pool).slice(0,r.lvl===2?3:2).map(m=>({...mkMcqStep(m),rampExtra:true}));
    if(!take.length)return;
    S.steps.splice(S.step+1,0,...take);
    const fb=document.getElementById('mcq-fb');
    if(fb)fb.insertAdjacentHTML('beforeend',`<p class="small a">Build-up: ${take.length} easier ${esc(st.domain)} question${take.length>1?'s':''} come next, then this topic returns in your review queue.</p>`);
    const p=document.getElementById('sess-progress');if(p)p.textContent='[ '+(S.step+1)+'/'+S.steps.length+' ]';
  },
  /* ---- PBQ ---- */
  rampPbq(q){
    const S=this.session;
    if(!S.ramp||S.ramp.kind!=='pbq'||S.ramp.step!==S.step)S.ramp=null;
    if(!this.rampOn())return;
    const id=bankId(q.title);
    if(!S.ramp){
      const lvl=q.rampRetry?1:this.rampLevel(id,'pqs');if(!lvl)return;
      S.ramp={kind:'pbq',step:S.step,lvl,hints:0,id};
    }
    const r=(this.state.pqs||{})[S.ramp.id]||{n:0,c:0};
    const el=document.getElementById('pbq-fb');if(!el||document.getElementById('ramp-box'))return;
    const btn=S.checked?'':`<button class="btn sm amber" id="ramp-btn" data-click="app.rampHint()">Hint: check my progress (−15% credit)</button>`;
    el.insertAdjacentHTML('beforebegin',this.rampBanner(S.ramp.lvl,r.n?r:{n:1,c:0},btn));
    const o=document.getElementById('ramp-out');if(o&&S.ramp.msg)o.innerHTML=S.ramp.msg;
  },
  rampPbqHint(){
    const S=this.session,r=S.ramp;if(!r||S.checked||r.hints>=r.lvl+1)return;
    const q=this.cur(),res=pbqScore(q,S.pst.v);r.hints++;
    const right=res.rows.filter(x=>x.ok).length;
    r.msg=r.hints===1?`${right} of ${res.rows.length} rows are right so far. Credit now ${Math.round(this.rampFactor()*100)}% at most.`
      :'Rows still wrong: '+(res.rows.filter(x=>!x.ok).map(x=>esc(x.label)).join('; ')||'none')+`. Credit now ${Math.round(this.rampFactor()*100)}% at most.`;
    const o=document.getElementById('ramp-out');if(o)o.innerHTML=r.msg;
    const b=document.getElementById('ramp-btn');if(b){if(r.hints>=r.lvl+1)b.classList.add('h');else b.textContent='Hint: show which rows are wrong (−15% credit)'}
  },
  /* called by pbqCheck: record stats, apply hint penalty, queue one retry later in the session */
  rampPbqDone(q,res,pre){
    const S=this.session;if(S.mode==='exam')return;
    const r=S.ramp&&S.ramp.kind==='pbq'&&S.ramp.step===S.step?S.ramp:null,f=r?this.rampFactor():1;
    if(f<1){S.correct=pre.correct+(S.correct-pre.correct)*f;S.xp=pre.xp+Math.round((S.xp-pre.xp)*f)}
    const credit=res.score*f,s=this.state;if(!s.pqs)s.pqs={};
    const id=bankId(q.title),x=s.pqs[id]||(s.pqs[id]={n:0,c:0});
    x.n++;x.c+=credit;x.t=localDate();x.l=credit>=1?1:0;
    if(credit<1&&!q.rampRetry&&S.mode!=='exam'&&(r||this.rampLevel(id,'pqs')>0)){
      S.steps.splice(Math.min(S.step+3,S.steps.length),0,{...q,rampRetry:true});
      const p=document.getElementById('sess-progress');if(p)p.textContent='[ '+(S.step+1)+'/'+S.steps.length+' ]';
      S.rampNote='This task comes back later in this session for a second try.';
    }
    this.save&&this.save();
  }
});
