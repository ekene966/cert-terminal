'use strict';
/* 30-ui-refresh: setup-screen helpers (search, quick picks, per-vendor counts) and the Dash readiness hero.
   Pure presentation: no data formats change. */
Object.assign(app,{
  suCount(){
    document.querySelectorAll('#su-list details.su-v').forEach(d=>{
      const n=d.querySelectorAll('.su-cert:checked').length,el=d.querySelector('.su-n');
      if(el)el.textContent=n?n+' selected':'';
    });
  },
  suFilter(){
    const q=String(($('su-q')||{}).value||'').trim().toLowerCase();
    document.querySelectorAll('#su-list details.su-v').forEach(d=>{
      let any=false;
      d.querySelectorAll('.su-l').forEach(l=>{const hit=!q||l.textContent.toLowerCase().includes(q)||String((l.querySelector('input')||{}).value||'').toLowerCase().includes(q);l.style.display=hit?'block':'none';if(hit)any=true});
      d.style.display=any?'':'none';
      if(q)d.open=any;
    });
  },
  suPreset(list){
    const want=String(list).split(',').map(x=>x.trim());
    document.querySelectorAll('.su-cert').forEach(c=>{c.checked=want.includes(c.value)});
    const q=$('su-q');if(q){q.value='';this.suFilter()}
    document.querySelectorAll('#su-list details.su-v').forEach(d=>{d.open=!!d.querySelector('.su-cert:checked')});
    this.suCount();
  },
  /* Dash hero: readiness gate verdict, days left and the one best next action */
  dashHero(){
    const st=this.state,cert=st.track==='Mixed'?'Security+':st.track;
    const f=(this.content&&this.content.files||[]).find(x=>x.cert===cert&&x.nq);if(!f)return'';
    const g=this.gateEval(cert),n=this.planNums(f),col=g.verdict==='READY'?'ok':g.verdict==='ALMOST'?'':'bad';
    const days=n.date&&n.dl>=0?`${n.dl} day${n.dl===1?'':'s'} to exam`:'No exam date set';
    const miss=this.missedIds(f.id).length,fail=g.checks.findIndex(c=>c.ok===false);
    let act;
    if(g.verdict==='READY')act=['Open the Last-48-hours pack',`app.cramOpen('${esc(f.id)}')`,'Evidence looks consistent. Review, rest, then sit the exam.'];
    else if(fail===2)act=['Drill my weakest objectives',`app.startWeak('${esc(f.id)}')`,'A domain is under 70% in your mocks.'];
    else if(fail===3)act=['Add my official sample score',"app.showView('cov')",'Take the vendor\'s free sample test, then enter your score on the Progress tab.'];
    else if(fail===5)act=[miss?`Retry my misses (${miss})`:'Drill my weakest objectives',miss?`app.startMisses('${esc(f.id)}')`:`app.startWeak('${esc(f.id)}')`,'Your "Sure" answers are not holding up.'];
    else act=['Take a full-length mock',"app.examSetup()",'Real question count, timer on. This is what the gate measures.'];
    const pct=Math.round(100*g.met/g.total);
    return`<div class="mb"><div class="box gate-card"><div class="gc-top"><span class="ring" style="--p:${pct};--c:var(--${g.verdict==='READY'?'tint':g.verdict==='ALMOST'?'amber':'red'})"><b>${pct}%</b></span><div class="gc-title"><div class="herogate"><b>${esc(cert)}</b><span class="tag ${g.verdict==='READY'?'g':g.verdict==='ALMOST'?'a':'r'}">${g.verdict}</span></div><div class="tiny dim">${esc(days)} · ${g.met} of ${g.total} checks</div></div></div>
      <p class="small dim" style="margin:12px 0">${esc(act[2])}</p>
      <button class="btn block cyan" data-click="${act[1]}">${esc(act[0])}</button></div></div>`;
  }
});
