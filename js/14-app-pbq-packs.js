'use strict';
/* app methods: 14-app-pbq-packs (added onto the app object defined in 10-app.js) */
Object.assign(app,{
  /* ---------- performance-based questions ---------- */
  pbqCtx(){
    const S=this.session;
    if(S.mode==='exam'){const e=S.exam,i=e.i,q=S.steps[i];if(!(e.ans[i]&&typeof e.ans[i]==='object'))e.ans[i]=pbqInit(q);return{st:e.ans[i],q,locked:false,re:()=>this.renderExam()}}
    return{st:S.pst,q:this.cur(),locked:!!S.checked,re:()=>this.render_pbq(this.cur())};
  },
  pbqTouch(fn){
    const S=this.session;if(!S.active)return;const c=this.pbqCtx();if(c.locked)return;
    const sel=()=>[...$('step-area').querySelectorAll('select,button,input')],idx=sel().indexOf(document.activeElement);
    fn(c.st,c.q);c.st.t=true;c.re();
    if(idx>=0){const n=sel()[idx];if(n&&n.focus)n.focus()}
  },
  pbqPick(i,val){this.pbqTouch(st=>{st.v[i]=+val})},
  pbqMove(i,d){this.pbqTouch(st=>{const j=i+d;if(j<0||j>=st.v.length)return;[st.v[i],st.v[j]]=[st.v[j],st.v[i]]})},
  pbqAddRule(){this.pbqTouch((st,q)=>{if(st.v.length<q.maxRules)st.v.push({act:'allow',src:'any',dst:'any',proto:'any',port:'any'})})},
  pbqDelRule(i){this.pbqTouch(st=>{st.v.splice(i,1)})},
  pbqRule(i,f,val){this.pbqTouch(st=>{if(st.v[i])st.v[i][f]=val})},
  pbqField(f,val){const S=this.session;if(!S.active)return;const c=this.pbqCtx();if(c.locked)return;c.st.v[f]=val;c.st.t=true},
  render_pbq(q){
    const S=this.session;
    if(S.pstStep!==S.step||!S.pst){S.pst=pbqInit(q);S.pstStep=S.step;S.checked=false}
    const locked=S.checked;
    $('step-area').innerHTML=`<div style="max-width:760px;margin:0 auto"><div class="box mb"><span class="tiny a upper">${esc(q.domain)} · performance task</span><h3 style="margin:6px 0">${esc(q.title)}</h3><p class="small">${esc(q.scenario)}</p></div>${pbqBody(q,S.pst,locked)}<div id="pbq-fb"></div><div class="row mt">${locked?'<button class="btn lg" data-click="app.advance()">'+(S.step>=S.steps.length-1?'Finish':'Next')+'</button>':'<button class="btn lg cyan" data-click="app.pbqCheck()">Check answer</button>'}</div></div>`;
    this.rampPbq(q);
    if(locked)this.pbqShowFb(q);
  },
  pbqCheck(){
    const S=this.session;if(!S.active||S.checked)return;const q=this.cur(),res=pbqScore(q,S.pst.v),pre={correct:S.correct,xp:S.xp};
    S.checked=true;S.graded++;S.correct+=res.score;S.xp+=Math.round(res.score*10);
    if(res.score<1)S.missed.push({t:q.title,kw:q.title,d:q.domain});
    this.rampPbqDone(q,res,pre);
    this.xpBadge();if(res.score>=1)sfx.ok();else sfx.bad();
    this.render_pbq(q);
  },
  pbqShowFb(q){
    const res=pbqScore(q,this.session.pst.v),full=res.score>=1;
    $('pbq-fb').innerHTML=`<div class="box ${full?'':'amber'} mt"><b class="${full?'g':'a'}">${full?'Correct':'Score: '+Math.round(res.score*100)+'%'}</b>${pbqRowsHTML(res)}${q.why?`<p class="small dim">${esc(q.why)}</p>`:''}</div>`;
  },
  startPbqLab(){
    if(!this.guardNew())return;
    const s=this.state,tracks=s.track==='Mixed'?['Security+','CCNA']:[s.track],hid=hiddenSet();let es=[];
    for(const t of tracks){
      const pool=pbqPoolFor(t,pbqAllExtra()).filter(e=>!hid.has(bankId(e.title)));
      es.push(...shuffle(pool).slice(0,tracks.length>1?3:6));
      if(t==='CCNA')es.push(genSubnet(),genSubnet());
    }
    if(!es.length){toast('No performance questions for this track yet. Pick a certification track (Security+, CCNA, AWS, Linux+, CISSP).','amber');return}
    this.startRun({mode:'pbq',steps:shuffle(es).slice(0,8).map(mkPbq),label:'PBQ Lab'});
  },

  /* ---------- question packs ---------- */
  rebuildPacks(){
    const s=this.state;if(!s.packQ)s.packQ={mcq:[],pbq:[]};if(!s.packs)s.packs=[];
    for(let i=MCQ_BANK.length-1;i>=0;i--)if(MCQ_BANK[i].pack)MCQ_BANK.splice(i,1);
    (s.packQ.mcq||[]).forEach(m=>MCQ_BANK.push(m));
    applySecVer(s.secVer);if(this.content)this.rebuildContent();else this.buildIdx();
  },
  renderPacks(){
    const el=$('pack-list');if(!el)return;const s=this.state,ps=s.packs||[];
    el.innerHTML=ps.length?ps.map(p=>`<div class="row" style="gap:8px"><span class="grow">${esc(p.name)} <span class="tiny dim">· ${p.n} questions${p.p?' + '+p.p+' performance':''} · ${esc(p.added)}${p.reviewed?' · marked reviewed by author':' · not marked reviewed'}</span></span><button class="btn sm red" data-click="app.removePack('${esc(p.id)}')">Remove</button></div>`).join(''):'<span class="tiny dim">No packs installed.</span>';
  },
  importPack(e){
    const f=e.target.files[0];e.target.value='';if(!f)return;
    if(f.size>3e6){toast('Pack file is too large (max 3 MB).','red');return}
    const r=new FileReader();
    r.onload=ev=>{try{this.installPack(String(ev.target.result||''),f.name)}catch(x){toast('Could not read the pack: '+x.message,'red')}};
    r.readAsText(f);
  },
  installPack(text,fname,silent){
    const s=this.state,p=packParse(text,fname,[]);
    if(!p.mcq.length&&!p.pbq.length){const why=p.errors.slice(0,3).map(x=>`#${x.row}: ${x.msg}`).join('\n');if(!silent)alert('No valid questions found.'+(why?'\n\n'+why:''));return null}
    if(!silent){
      const rej=p.errors.length?`\n\n${p.errors.length} rejected:\n`+p.errors.slice(0,5).map(x=>`#${x.row}: ${x.msg}`).join('\n')+(p.errors.length>5?'\n…':''):'';
      if(!confirm(`Import "${p.name}"?\n${p.mcq.length} multiple-choice and ${p.pbq.length} performance questions.${p.reviewed?'':'\nThe author did not mark this pack as reviewed; use ⚑ Report on anything wrong.'}${rej}`))return null;
    }
    return this.commitPack(p);
  },
  commitPack(p){
    const s=this.state;if(!s.packQ)s.packQ={mcq:[],pbq:[]};if(!s.packs)s.packs=[];
    const id='p'+Date.now().toString(36)+Math.floor(Math.random()*1e4).toString(36);
    const add={mcq:p.mcq.map(m=>({...m,pack:id})),pbq:p.pbq.map(x=>({...x,pack:id,src:'pack'}))};
    const size=JSON.stringify(s).length+JSON.stringify(add).length;
    if(size>4.2e6){toast('Not enough browser storage left for this pack. Remove another pack or export your progress first.','red');return null}
    s.packQ.mcq.push(...add.mcq);s.packQ.pbq.push(...add.pbq);
    s.packs.push({id,name:p.name,n:p.mcq.length,p:p.pbq.length,added:localDate(),reviewed:!!p.reviewed});
    this.rebuildPacks();this.save();this.renderPacks();
    toast(`Imported ${p.mcq.length+p.pbq.length} questions from "${p.name}"${p.errors.length?` (${p.errors.length} rejected)`:''}.`,'g');
    return id;
  },
  removePack(id){
    const s=this.state,p=(s.packs||[]).find(x=>x.id===id);if(!p||!confirm(`Remove "${p.name}" and its questions?`))return;
    s.packs=s.packs.filter(x=>x.id!==id);s.packQ.mcq=s.packQ.mcq.filter(m=>m.pack!==id);s.packQ.pbq=s.packQ.pbq.filter(m=>m.pack!==id);
    this.rebuildPacks();this.save();this.renderPacks();toast('Pack removed.','amber');
  },
  dlText(name,text,type){if(this.isNative&&this.isNative()){this.nativeSave(name,text,type);return}const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type:type||'application/json'}));a.download=name;document.body.appendChild(a);a.click();a.remove()},
  downloadExamplePack(){this.dlText('example-pack.json',JSON.stringify(packExample(),null,2))},
  exportCachePack(){
    const s=this.state,qs=[];
    for(const [track,list] of Object.entries(s.qbank||{}))for(const q of list){
      const d=DOMAINS.find(x=>x.short===q.domain&&x.cert===track);if(!d)continue;
      qs.push({type:'mcq',track,domain:d.short,question:q.question,options:q.options,correctIndex:q.correctIndex,explanation:q.correctExplanation,wrong:q.wrongExplanations||[]});
    }
    if(!qs.length){toast('No cached AI questions yet. Take an exam with an API key first.','amber');return}
    this.dlText('cert-terminal-cache-pack.json',JSON.stringify({format:'cert-terminal-pack',version:1,name:'My AI question cache (needs human review)',reviewed:false,questions:qs},null,2));
    toast(`Exported ${qs.length} questions. Review them before sharing.`,'g');
  },

});
