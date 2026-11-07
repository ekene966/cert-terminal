'use strict';
/* 29-readiness-gate: a go / almost / not-yet verdict per cert from evidence, not from a single percentage.
   Inputs: full-length timed mocks in the Exam Simulator (state.exams, existing), the user's score on the vendor's
   OFFICIAL sample/practice test (state.sample = {cert:{pct,date}}, new, additive), the confidence calibration (state.clog),
   and an adjustable mock target (state.gateTarget, default 80).
   The bars are this app's own heuristics, not vendor passing scores (real exams use scaled scoring). */
Object.assign(app,{
  GATE:{domFloor:70,domMin:3,sample:75,minMocks:3,freshDays:14,sampleDays:45},
  gateTarget(){const t=+this.state.gateTarget;return t>=60&&t<=95?Math.round(t):80},
  gateDays(d){return /^\d{4}-\d{2}-\d{2}$/.test(d||'')?Math.round((new Date(localDate()+'T00:00:00')-new Date(d+'T00:00:00'))/864e5):9999},
  /* real format, timer on (e.timed, recorded since v14-57; older attempts lack it and do not qualify) and finished inside the time limit (+10%) */
  gateMocks(cert){
    const sp=EXAM_SPEC[cert];if(!sp)return[];
    return(this.state.exams||[]).filter(e=>e.track===cert&&e.timed===true&&e.n>=Math.floor(sp.n*.9)&&e.secs<=sp.min*60*1.1);
  },
  gateEval(cert){
    const G=this.GATE,T=this.gateTarget(),M=this.gateMocks(cert),last=M.slice(-G.minMocks),checks=[];
    checks.push({ok:M.length>=G.minMocks,txt:`Full-length timed mocks: ${M.length} of ${G.minMocks} needed`,fix:'Take a full-length mock in the Exam Simulator (real question count, timer on).'});
    const scoresOk=last.length>=G.minMocks&&last.every(e=>e.pct>=T);
    checks.push({ok:scoresOk,txt:`Last ${G.minMocks} mocks: ${last.length?last.map(e=>e.pct+'%').join(', '):'none yet'} (need ${T}% or more on each)`,fix:'Drill your weakest objectives, then retake a full mock.'});
    const agg={};last.forEach(e=>Object.entries(e.by||{}).forEach(([d,v])=>{const a=agg[d]||(agg[d]=[0,0]);a[0]+=+v[0]||0;a[1]+=+v[1]||0}));
    const exp=DOMAINS.filter(d=>d.cert===cert).map(d=>d.short),n=d=>(agg[d]||[0,0])[1],pc=d=>agg[d][0]/agg[d][1]*100;
    const thin=exp.filter(d=>n(d)<G.domMin),low=exp.filter(d=>n(d)>=G.domMin&&pc(d)<G.domFloor);
    checks.push({ok:exp.length>0&&!thin.length&&!low.length,txt:`Every domain at ${G.domFloor}% or more`+(!last.length?' (no timed mock data yet)':(thin.length?`. Not enough evidence (under ${G.domMin} questions): ${thin.join(', ')}`:'')+(low.length?'. Below: '+low.join(', '):'')),fix:low.length?'Drill: '+low.join(', ')+'.':'Take full-length timed mocks so every domain has at least '+G.domMin+' questions.'});
    const sm=(this.state.sample||{})[cert],smOk=!!sm&&sm.pct>=G.sample&&this.gateDays(sm.date)<=G.sampleDays;
    checks.push({ok:smOk,txt:sm?`Official sample test: ${sm.pct}% on ${sm.date} (need ${G.sample}% or more within ${G.sampleDays} days)`:`Official sample test: no score entered (need ${G.sample}% or more)`,fix:'Take the vendor\'s own free sample or practice test and enter your score below. This is the check against our AI-written questions.'});
    const age=M.length?this.gateDays(M[M.length-1].d):9999;
    checks.push({ok:age<=G.freshDays,txt:M.length?`Latest full mock: ${age} day${age===1?'':'s'} ago (within ${G.freshDays})`:`Latest full mock: none`,fix:'Retake a full mock so the evidence is recent.'});
    const cs=this.confStats(cert),sure=cs.o.sure,over=sure.n>=8&&sure.c/sure.n<.8;
    const calib={ok:over?false:(sure.n>=8?true:null),txt:over?`Confidence: your "Sure" answers are right only ${Math.round(100*sure.c/sure.n)}% (need 80% or more)`:sure.n>=8?'Confidence: your "Sure" answers hold up':'Confidence: not enough rated answers yet (not blocking)',fix:'Re-check answers you feel certain about; review your confident errors in Retry my misses.'};
    const need=checks.filter(c=>c.ok).length;
    const verdict=need===5&&calib.ok!==false?'READY':need>=3?'ALMOST':'NOT YET';
    return{verdict,met:need,total:5,checks:[...checks,calib],T};
  },
  gateSetSample(cert,v){
    const s=this.state;if(!s.sample)s.sample={};
    const t=String(v??'').trim();
    if(t==='')delete s.sample[cert];
    else{const n=Math.round(parseFloat(t));if(!(n>=0&&n<=100)){toast('Enter a score from 0 to 100.','amber');return}s.sample[cert]={pct:n,date:localDate()}}
    this.save();this.renderCov();
  },
  gateSetTarget(v){const n=Math.round(parseFloat(v));if(!(n>=60&&n<=95)){toast('Target must be between 60 and 95.','amber');return}this.state.gateTarget=n;this.save();this.renderCov()},
  gateLine(cert){const g=this.gateEval(cert);return`Readiness gate: ${g.verdict} (${g.met} of ${g.total} checks)`},
  gatePanel(f){
    const g=this.gateEval(f.cert),col=g.verdict==='READY'?'g':g.verdict==='ALMOST'?'a':'r',sm=(this.state.sample||{})[f.cert];
    const rows=g.checks.map(c=>`<li class="${c.ok===true?'g':c.ok===false?'r':'dim'}">${c.ok===true?'✓':c.ok===false?'✗':'·'} ${esc(c.txt)}${c.ok===false?`<br><span class="tiny dim">${esc(c.fix)}</span>`:''}</li>`).join('');
    return`<div class="box mt"><div class="row" style="gap:8px"><b>Readiness gate</b><span class="tag ${col}">${g.verdict}</span><span class="tiny dim">${g.met} of ${g.total} checks</span></div>
      <div class="herogate"><div class="gbar ${g.verdict==='READY'?'ok':g.verdict==='ALMOST'?'':'bad'}"><i style="width:${Math.round(100*g.met/g.total)}%"></i></div></div>
      <ul class="small" style="list-style:none;padding-left:0">${rows}</ul>
      <div class="row small" style="gap:10px;flex-wrap:wrap"><label class="tiny dim">Official sample test score % <input type="number" min="0" max="100" style="width:80px" value="${sm?esc(String(sm.pct)):''}" data-change="app.gateSetSample('${esc(f.cert)}',this.value)"></label>
      <label class="tiny dim">Mock target % <input type="number" min="60" max="95" style="width:80px" value="${g.T}" data-change="app.gateSetTarget(this.value)"></label></div>
      <p class="tiny dim">These bars are this app's own rules, not the vendor's passing score (real exams use scaled scoring and some are adaptive). The questions here are AI-written, so the official sample test is the key outside check. READY means the evidence is consistent, not a guarantee.</p></div>`;
  }
});
