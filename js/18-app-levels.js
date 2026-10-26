'use strict';
/* app methods: learning curve (objective levels, spaced review) and AI practice by objective */
const LEVEL_NAMES=['New','Learning','Practising','Strong'];
const qTokens=t=>new Set((String(t).toLowerCase().match(/[a-z0-9]+/g)||[]));
const qJacc=(a,b)=>{let i=0;a.forEach(x=>{if(b.has(x))i++});const u=a.size+b.size-i;return u?i/u:0};
const REVIEW_GAP=[0,1,3,7,14]; // days before a question is due again, by its current run of correct answers
Object.assign(app,{
  /* ---------- levels ---------- */
  objLevel(fid,ob){
    const qs=this.state.qs||{},list=this.contentQs(fid).filter(m=>(m.ob||'')===ob);
    let A=0,S=0,ok=0;
    list.forEach(m=>{const r=qs[bankId(m.q)];if(r&&r.n){A+=r.n;S++;if(r.l===1)ok++}});
    const L=S?ok/S:0,need=Math.min(5,list.length);
    let lv=0;
    if(A>=3){lv=1;if(A>=5&&L>=.6)lv=2;if(L>=.85&&S>=need&&A>=8)lv=3}
    return{lv,A,S,L,total:list.length};
  },
  levelSummary(f){
    const ex=f.exams[this.examFor(f)]||{},c=[0,0,0,0];
    (ex.domains||[]).forEach(d=>(d.objectives||[]).forEach(o=>{if(this.contentQs(f.id).some(m=>m.ob===o.id))c[this.objLevel(f.id,o.id).lv]++}));
    return c;
  },
  lvChip(lv){return`<span class="lvl lv${lv}">${LEVEL_NAMES[lv]}</span>`},
  afterAnswer(id){
    const m=this.objIdx&&this.objIdx.get(id);if(!m||!m.cp||!m.ob)return;
    const s=this.state;if(!s.lv)s.lv={};
    const key=m.cp+'|'+m.ob,now=this.objLevel(m.cp,m.ob).lv,old=s.lv[key]||0;
    s.lv[key]=now;
    if(now>old){
      const e=s.hist&&s.hist[localDate()];if(e)e.up=(e.up||0)+1;
      toast(`⬆ Level up: ${m.ob} is now ${LEVEL_NAMES[now]}`,'g');
    }else if(now<old)toast(`${m.ob} slipped back to ${LEVEL_NAMES[now]}. A short review will fix it.`,'amber');
  },
  dueQs(fid){
    const qs=this.state.qs||{},today=dayNum(localDate());
    return this.contentQs(fid).map(m=>{const r=qs[bankId(m.q)];if(!r||!r.n||!r.t)return null;
      const gap=REVIEW_GAP[Math.min(r.s||0,4)],over=today-dayNum(r.t)-gap;return over>=0?{m,over,wrong:r.l===0}:null}).filter(Boolean)
      .sort((a,b)=>(b.wrong-a.wrong)||(b.over-a.over)).map(x=>x.m);
  },
  /* the smart picker: spaced reviews that are due, then new/weak material from the weakest objectives */
  pickSmart(fid,n){
    const groups=this.weakGroups(fid),used=new Set(),out=[];
    const add=m=>{const id=bankId(m.q);if(!used.has(id)&&out.length<n){used.add(id);out.push(m)}};
    const due=this.dueQs(fid);due.slice(0,Math.ceil(n/2)).forEach(add);
    const qs=this.state.qs||{},top=groups.filter(g=>g.lv<3).slice(0,4);
    const lists=top.map(g=>[...g.qs].filter(m=>!used.has(bankId(m.q))).sort((a,b)=>{const ra=qs[bankId(a.q)],rb=qs[bankId(b.q)];return(ra?1:0)-(rb?1:0)||Math.random()-.5}));
    for(let i=0;out.length<n&&lists.some(l=>l.length);i++){const l=lists[i%lists.length];while(l.length&&used.has(bankId(l[0].q)))l.shift();if(l.length)add(l.shift())}
    if(out.length<n)due.forEach(add);
    return{out,groups:top.length?top:groups.slice(0,4),due:due.length};
  },
  /* ---------- AI practice by objective ---------- */
  rebuildAiIdx(){this.aiIdx=new Map();(this.state.aiq||[]).forEach(a=>this.aiIdx.set(bankId(a.q),a))},
  aiStats(fid){
    const s=this.state,qs=s.aqs||{};let n=0,c=0,k=0;
    (s.aiq||[]).filter(a=>!fid||a.cp===fid).forEach(a=>{k++;const r=qs[bankId(a.q)];if(r){n+=r.n;c+=r.c}});
    return{cached:k,answered:n,acc:n?Math.round(100*c/n):null};
  },
  recAi(id,credit){
    const s=this.state;if(!s.aqs)s.aqs={};
    const r=s.aqs[id]||(s.aqs[id]={n:0,c:0});r.n++;r.c+=credit;r.t=localDate();r.l=credit>=1?1:0;
  },
  diffFor(lv){return['foundational: direct recall and recognition of the core idea, with clear wording','foundational to moderate: short applied questions that check understanding, not memorised phrases','applied: realistic scenarios where the candidate must choose the best action or explanation, with plausible distractors','hard: multi-step scenarios and subtle distinctions, where several options look reasonable at first'][lv]},
  async startAi(fid,ob){
    const s=this.state,f=(this.content.files||[]).find(x=>x.id===fid);
    if(!f)return;
    if(!s.apiKey){toast('AI practice needs an API key. Add one in Settings (the built-in questions work without it).','amber');return}
    if(!ob){const g=this.weakGroups(fid).find(x=>x.ob);ob=g&&g.ob}
    const ex=f.exams[this.examFor(f)]||{};let dom=null,obj=null;
    (ex.domains||[]).forEach(d=>(d.objectives||[]).forEach(o=>{if(o.id===ob){dom=d;obj=o}}));
    if(!obj){toast('Pick an objective first.','amber');return}
    if(!this.guardNew())return;
    const lv=this.objLevel(fid,ob).lv,hid=hiddenSet(),qs=s.aqs||{},tok=++this.genToken;
    const cached=(s.aiq||[]).filter(a=>a.cp===fid&&a.ob===ob&&!hid.has(bankId(a.q))&&!(qs[bankId(a.q)]||{}).n).slice(0,5);
    let fresh=[],note='';
    if(cached.length<5){
      this.showLoading('Writing practice questions for '+ob+'…');
      const need=Math.max(3,5-cached.length);
      try{
        const meta=TRACK_META[f.cert];
        const r=await withRetry(()=>gemini({prompt:`You write original practice questions for the exam: ${meta.full} (${ex.label||''}).
Official exam objective ${obj.id}: ${obj.title}
Domain: ${dom.title}.
Write exactly ${need} multiple-choice questions that test ONLY this objective. Difficulty: ${this.diffFor(lv)}.
Each question has 4 options and exactly ONE best answer; vary the position of the correct answer; distractors must be plausible but clearly wrong to someone who knows the topic. The explanation must be accurate. Give a short reason each wrong option is wrong. Do not copy real exam questions; write original ones. Do not mention vendor trademarks other than official technology names.`,temperature:.8,timeoutMs:90000,schema:{type:'OBJECT',properties:{mcqs:S_ARR(MCQ_SCHEMA,need,need)},required:['mcqs']}}));
        if(tok!==this.genToken)return;
        const seenN=this.contentQs(fid).filter(m=>m.ob===ob).map(m=>qTokens(m.q)).concat((s.aiq||[]).filter(a=>a.cp===fid&&a.ob===ob).map(a=>qTokens(a.q)));
        let steps=[];
        for(const q of (r.mcqs||[])){
          try{const st=cleanMCQ(q,dom.short);const n=qTokens(st.question);
            if(seenN.some(x=>qJacc(n,x)>=.7))continue;st.src='ai';st.ob=ob;steps.push(st)}catch(e){}
        }
        if(s.verify!==false&&steps.length){
          $('sess-loading-text').textContent='Fact-checking the new questions…';
          try{const v=await this.verifySteps(steps,{cert:f.cert,domain:dom.short},{drop:true,noReplace:true});steps=v.steps.filter(x=>x.vf!=='bad');
            if(v.steps.length>steps.length)note=`${v.steps.length-steps.length} question(s) failed the fact-check and were dropped. `}
          catch(e){note='Fact-check unavailable, so these are unchecked. '}
        }
        if(tok!==this.genToken)return;
        fresh=steps;
        if(!s.aiq)s.aiq=[];
        fresh.forEach(st=>s.aiq.push({cp:fid,ob,d:dom.short,q:st.question,o:st.options,a:st.correctIndex,why:st.correctExplanation,w:st.wrongExplanations,vf:st.vf||'',ts:localDate()}));
        s.aiq=s.aiq.slice(-300);this.rebuildAiIdx();this.save();
      }catch(e){
        if(tok!==this.genToken)return;
        toast('AI practice failed: '+e.message,'red');
        if(!cached.length){this.showView('cov');return}
      }
    }
    const steps=[...cached.map(a=>shuffleMCQ({type:'mcq',question:a.q,options:a.o,correctIndex:a.a,correctExplanation:a.why,wrongExplanations:a.w,domain:a.d,src:'ai',ob,vf:a.vf||undefined})),...fresh].slice(0,5);
    if(!steps.length){toast('No questions came back. Try again.','amber');this.showView('cov');return}
    if(note)toast(note,'amber');
    this.startRun({mode:'ai',steps,label:`AI practice · ${ob} ${obj.title.slice(0,50)} · level ${LEVEL_NAMES[lv]}`});
  },
});
