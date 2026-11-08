'use strict';
/* app methods: 15-app-exam (added onto the app object defined in 10-app.js) */
Object.assign(app,{
  /* ---------- Exam Simulator ---------- */
  examSetup(){
    if(!this.guardNew())return;
    const s=this.state,tracks=EXAM_TRACKS(),cur=tracks.includes(s.track)?s.track:'Security+';
    this.clearTimer();this.genToken++;
    this.session={active:false,mode:'exam-setup',steps:[],step:0,correct:0,graded:0,xp:0,missed:[],label:'',meta:{},debrief:'',graduated:0,answered:false};
    this.showView('session');
    $('sess-loading').classList.add('h');$('sess-body').classList.remove('h');
    $('sess-progress').textContent='[ EXAM ]';$('sess-label').textContent='Setup';$('sess-xp').textContent='';
    const last=(s.exams||[]).slice(-3).reverse().map(e=>`<div class="tiny dim">${esc(e.d)} · ${esc(TRACK_META[e.track]?TRACK_META[e.track].label:e.track)} · ${e.n} questions${e.mock?' · Mock '+e.mock:''} · <b class="${e.pct>=85?'g':e.pct>=70?'a':'r'}">${e.pct}%</b></div>`).join('');
    $('step-area').innerHTML=`<div style="max-width:620px;margin:0 auto"><div class="box mb"><h2>Exam simulator</h2>
      <p class="small">Timed, no feedback until you finish. Move freely between questions, mark items for review, then submit for a score by domain.</p>
      <label for="ex-track">Exam</label><select id="ex-track" data-change="app.examInfo()">${tracks.map(k=>`<option value="${esc(k)}" ${k===cur?'selected':''}>${esc(TRACK_META[k].full)}</option>`).join('')}</select>
      <label for="ex-n" class="mt">Length</label><select id="ex-n" data-change="app.examInfo()"><option value="0">Real format · length and time limit of the actual exam</option><option value="20">Quick · 20 questions</option><option value="40">Half · 40 questions</option><option value="65">AWS-length · 65 questions</option><option value="90">Full · 90 questions</option></select>
      <label for="ex-mock" class="mt">Exam type</label><select id="ex-mock" data-change="app.examInfo()"><option value="0">Random mix · new questions each time</option>${[1,2,3,4,5].map(k=>`<option value="${k}">Fixed mock ${k} · same questions every time, balanced across every objective</option>`).join('')}</select>
      <div class="mt"><label class="row-sw"><span>Timed</span><input type="checkbox" role="switch" id="ex-timed" checked></label></div>
      <p id="ex-info" class="small mt"></p>
      <div class="row mt"><button class="btn lg cyan" data-click="app.startExam()">Start exam</button><button class="btn" data-click="app.showView('dash')">Back</button></div></div>
      ${last?`<div class="box"><h2>Recent attempts</h2>${last}</div>`:''}</div>`;
    this.examInfo();
  },
  /* honest labels: weights the vendor publishes only as ranges (or not at all) are estimates, and Security+ V8 is not the live exam before its launch date */
  examCaveats(track,s){
    const APX={'AZ-900':'Microsoft publishes ranges; midpoints are used','AZ-104':'Microsoft publishes ranges; midpoints are used','AZ-305':'Microsoft publishes ranges; midpoints are used','SC-900':'Microsoft publishes ranges; midpoints are used','SC-300':'Microsoft publishes ranges and its sources disagree; midpoints are used','CCST Net':'the vendor outline gave no weights; estimates are used'};
    let h='';
    if(APX[track])h+=`<span class="a"><b>Approximate domain weights:</b> ${esc(APX[track])}, so treat the domain mix and domain scores as a guide, not the official blueprint.</span><br>`;
    if(track==='Security+'&&(s.secVer||'V8')==='V8'&&localDate()<'2026-11-17')h+='<span class="a"><b>Version check:</b> Security+ V8 (SY0-801) is selected, but CompTIA lists it as launching on or around 17 Nov 2026. Until then the live exam is V7 (SY0-701). If you sit the exam before then, switch the version in Settings.</span><br>';
    return h;
  },
  examInfo(){
    const el=$('ex-info');if(!el)return;
    const track=$('ex-track').value;if(this.content&&this.content.loaded&&!this.neededCerts().has(track))this.ensureContent([track]).then(()=>{if($('ex-track')&&$('ex-track').value===track)this.examInfo()});
    const n0=+$('ex-n').value,sp=n0===0?EXAM_SPEC[track]:null,n=sp?sp.n:n0,hid=hiddenSet(),s=this.state;
    const cache=(s.qbank[track]||[]).filter(q=>!hid.has(bankId(q.question))).length,bank=MCQ_BANK.filter(m=>SHORT2CERT[m.d]===track&&!hid.has(bankId(m.q))).length;
    const note=sp?`<b>Real format:</b> ${sp.n} questions in ${sp.min} minutes (approximate; the real exam's count and time can vary, so check your exam provider). `:'';
    const mk=+(($('ex-mock')||{}).value)||0,pre=this.examCaveats(track,s);
    if(mk){const nb=this.mockBank(track).length;el.innerHTML=pre+note+`<b>Fixed mock ${mk}:</b> built-in questions only (no AI), dealt across every objective of each domain in proportion to the domain weight, and kept the same each time so your scores are comparable. Mocks 1 to 5 use different questions and different objectives. Available for this exam: ${nb} built-in questions.`;return}
    el.innerHTML=pre+note+(s.apiKey?`Questions are generated by domain weight (${DOMAINS.filter(d=>d.cert===track).map(d=>d.w+'% '+esc(d.short)).join(', ')}), fact-checked${s.verify!==false?'':' (disabled in Settings)'}, and cached so later exams get cheaper. Cached: ${cache} · Built-in: ${bank}. Building a full exam takes about 20 to 60 seconds.`:`<span class="a">No API key: only ${cache+bank} questions are available offline for this exam (${cache} cached + ${bank} built-in), so it will be shorter than ${n}. Add a key in Settings for full-length exams.</span>`);
  },
  async startExam(){
    const track=$('ex-track').value,sel=+$('ex-n').value,spec=sel===0?EXAM_SPEC[track]:null,count=spec?spec.n:sel,timed=$('ex-timed').checked,s=this.state,tok=++this.genToken;
    this.showLoading(s.apiKey?'Building your exam…':'Loading questions…');
    await this.ensureContent([track]);if(tok!==this.genToken)return;
    let qs=[],info='';
    const mk=+(($('ex-mock')||{}).value)||0;
    try{const r=mk?this.mockPool(track,count,mk):await this.examPool(track,count,tok);if(tok!==this.genToken)return;qs=r.qs;info=r.info}
    catch(e){if(tok!==this.genToken)return;toast('Could not build the exam: '+e.message,'red');this.examSetup();return}
    if(qs.length<5){toast('Not enough questions available for this exam. Add an API key in Settings.','amber');this.examSetup();return}
    if(info)toast(info,'amber');
    const mins=spec?spec.min:Math.max(5,qs.length+qs.filter(x=>x.type==='pbq').length*2);
    this.session={active:true,mode:'exam',steps:qs,step:0,correct:0,graded:0,xp:0,missed:[],label:TRACK_META[track].label+' · '+qs.length+' questions',meta:{},debrief:'',graduated:0,answered:false,
      exam:{track,mock:mk||0,ans:qs.map(()=>-1),flag:qs.map(()=>false),i:0,t0:Date.now(),endAt:timed?Date.now()+mins*60000:null,warned:false}};
    this.showView('session');$('sess-loading').classList.add('h');$('sess-body').classList.remove('h');
    this.clearTimer();this.timer=setInterval(()=>this.examTick(),1000);
    this.renderExam();
  },
  async examPool(track,count,tok){
    const s=this.state,doms=DOMAINS.filter(d=>d.cert===track),alloc=allocByWeight(doms,count),hid=hiddenSet(),key=!!s.apiKey;
    const pbqs=pbqSelect(track,count);pbqs.forEach(p=>{const di=doms.findIndex(d=>d.short===p.domain);if(di>=0&&alloc[di]>0)alloc[di]--;else{const mx=alloc.indexOf(Math.max(...alloc));if(mx>=0&&alloc[mx]>0)alloc[mx]--}});
    const cache=(s.qbank[track]||[]).filter(q=>!hid.has(bankId(q.question))),bank=MCQ_BANK.filter(m=>SHORT2CERT[m.d]===track&&!hid.has(bankId(m.q)));
    const plan=doms.map((d,i)=>({d,n:alloc[i]})).filter(p=>p.n>0),old=[],jobs=[],used=new Set();
    for(const p of plan){
      let wantFresh=key?Math.ceil(p.n/2):0;
      const c=shuffle(cache.filter(q=>q.domain===p.d.short)),b=shuffle(bank.filter(m=>m.d===p.d.short));
      const picked=[];
      for(const q of c){if(picked.length>=p.n-wantFresh)break;if(!used.has(q.question)){used.add(q.question);picked.push({...q,type:'mcq',src:'cache'})}}
      for(const m of b){if(picked.length>=p.n-wantFresh)break;if(!used.has(m.q)){used.add(m.q);picked.push(mkMcqStep(m))}}
      if(key)wantFresh=p.n-picked.length;
      old.push(...picked);
      for(let left=Math.min(wantFresh,16);left>0;left-=8)jobs.push({p,n:Math.min(8,left)});
    }
    let fresh=[],failed=0;
    if(jobs.length){
      const run=async j=>{
        const d=j.p.d,m=TRACK_META[track];
        const r=await withRetry(()=>gemini({prompt:`You write questions for the practice exam: ${m.full}.
Domain: ${d.title} (${d.w}% of the exam). Subtopics: ${d.subs.join('; ')}.
Write exactly ${j.n} exam-style multiple choice questions: realistic scenarios in the style of the real exam, ${s.difficulty==='Hard'?'hard, with very plausible distractors':'moderate difficulty'}. Each has 4 options and exactly ONE best answer; vary the position of the correct answer. correctExplanation explains the right answer. wrongExplanations has 4 entries aligned to the options with "" at the correct index. searchTerms: 2-5 words naming the concept. ${LEARN_NOTE}
Do not copy real exam questions; write original ones.`,temperature:.85,timeoutMs:90000,schema:{type:'OBJECT',properties:{mcqs:S_ARR(MCQ_SCHEMA,j.n,j.n)},required:['mcqs']}}));
        return r.mcqs.map(q=>{const x=cleanMCQ(q,d.short);x.src='ai';return x});
      };
      const queue=jobs.slice(),workers=Array.from({length:3},async()=>{while(queue.length){const j=queue.shift();try{if(tok!==this.genToken)return;fresh.push(...await run(j))}catch(e){failed++}}});
      await Promise.all(workers);
      if(tok!==this.genToken)return{qs:[],info:''};
      const seenQ=new Set(old.map(x=>x.question));fresh=fresh.filter(x=>!seenQ.has(x.question)&&!hid.has(bankId(x.question)));
      if(s.verify!==false&&fresh.length){
        $('sess-loading-text').textContent='Fact-checking generated questions…';
        try{
          for(let i=0;i<fresh.length;i+=20){
            const chunk=fresh.slice(i,i+20),v=await this.verifySteps(chunk,{cert:track,domain:null},{drop:true});
            if(tok!==this.genToken)return{qs:[],info:''};
            fresh.splice(i,chunk.length,...v.steps);
          }
        }catch(e){toast('Fact-check unavailable ('+e.message+'). Fresh questions are unchecked.','amber')}
      }
    }
    const dropped=fresh.filter(x=>x.vf==='bad').length;fresh=fresh.filter(x=>x.vf!=='bad');
    // grow the cache with clean AI questions
    const keep=fresh.filter(x=>x.src==='ai'&&(x.vf==='ok'||(s.verify===false&&!x.vf)));
    if(keep.length){
      const list=(s.qbank[track]||[]).concat(keep.map(x=>({question:x.question,options:x.options,correctIndex:x.correctIndex,correctExplanation:x.correctExplanation,wrongExplanations:x.wrongExplanations,domain:x.domain,kw:x.kw||'',learn:x.learn||[]})));
      const seenC=new Set();s.qbank[track]=list.filter(q=>seenC.has(q.question)?false:(seenC.add(q.question),true)).slice(-250);this.save();
    }
    let qs=shuffle([...old,...fresh]);
    // top up from whatever remains if generation fell short
    if(qs.length<count-pbqs.length){
      const have=new Set(qs.map(x=>x.question)),extra=shuffle([...cache.filter(q=>!have.has(q.question)).map(q=>({...q,type:'mcq',src:'cache'})),...bank.filter(m=>!have.has(m.q)).map(m=>mkMcqStep(m))]);
      qs=[...qs,...extra].slice(0,count-pbqs.length);
    }
    qs=[...pbqs,...qs.slice(0,count-pbqs.length)];
    const info=failed||dropped||qs.length<count?`Built ${qs.length} of ${count} questions${dropped?` (${dropped} failed the fact-check)`:''}${failed?` (${failed} generation call${failed>1?'s':''} failed)`:''}.`:'';
    return{qs,info};
  },
  examTick(){
    const S=this.session,e=S.exam;if(!S.active||S.mode!=='exam'||!e){this.clearTimer();return}
    if(!e.endAt){$('sess-xp').textContent='untimed';return}
    const left=Math.max(0,Math.round((e.endAt-Date.now())/1000)),m=Math.floor(left/60),sec=left%60,el=$('sess-xp');
    el.textContent=`⏱ ${m}:${String(sec).padStart(2,'0')}`;el.className=left<=300?'r':'g';
    if(left<=300&&!e.warned){e.warned=true;toast('⏱ 5 minutes remaining.','amber')}
    if(left<=0){this.clearTimer();toast('Time is up. Submitting your exam.','red');this.examFinish(true)}
  },
  renderExam(){
    const S=this.session,e=S.exam,i=e.i,q=S.steps[i],n=S.steps.length,ans=e.ans[i];
    $('sess-progress').textContent=`Q ${i+1} / ${n}`;{const pb=$('sess-pbar');if(pb)pb.style.width=Math.round(100*(i+1)/n)+'%'}$('sess-label').textContent='Exam · '+TRACK_META[e.track].label;this.examTick();
    const answered=e.ans.filter(ansDone).length;
    const pal=S.steps.map((_,k)=>`<button class="btn sm ${k===i?'cyan':''}" style="width:38px;padding:4px 0;${ansDone(e.ans[k])?'border-color:var(--green);':'opacity:.75;'}${e.flag[k]?'border-style:dashed;border-color:var(--amber);color:var(--amber);':''}" data-click="app.examGo(${k})" aria-label="Question ${k+1}${ansDone(e.ans[k])?' answered':''}${e.flag[k]?' marked':''}">${k+1}</button>`).join('');
    $('step-area').innerHTML=`<div style="max-width:760px;margin:0 auto">
      <div class="box mb"><span class="tiny a upper">${esc(q.domain||'')}</span> <span class="tiny dim">· ${answered}/${n} answered${e.flag.filter(Boolean).length?` · ${e.flag.filter(Boolean).length} marked`:''}</span>
        <div style="font-size:16px;margin:8px 0 0">${q.type==='pbq'?esc(q.title):qHtml(q.question)}</div>${isMulti(q)?`<p class="tiny a" style="margin:6px 0 0">Select ${mxWord(q.correctIndexes.length)}</p>`:''}${q.type==='pbq'?`<p class="small dim" style="margin:6px 0 0">${esc(q.scenario)}</p>`:''}</div>
      ${q.type==='pbq'?pbqBody(q,this.pbqCtx().st,false):`<div class="opts">${q.options.map((o,k)=>`<button class="btn opt ${mxHas(ans,k)?'sel':''}" data-click="app.examAnswer(${k})" aria-pressed="${mxHas(ans,k)}"><span class="dim">[${k+1}]</span> ${esc(o)}</button>`).join('')}</div>`}
      <div class="row mt"><button class="btn" data-click="app.examGo(${i-1})" ${i===0?'disabled':''}>« Prev</button><button class="btn" data-click="app.examGo(${i+1})" ${i===n-1?'disabled':''}>Next »</button><button class="btn amber" data-click="app.examFlag()">${e.flag[i]?'⚑ Marked (click to unmark)':'⚑ Mark for review'}</button><span class="grow"></span><button class="btn red" data-click="app.examFinish(false)">Finish exam</button></div>
      <div class="mt tiny dim">Keys: 1-4 answer · ← → move · F mark</div>
      <div class="row mt" style="gap:4px;flex-wrap:wrap">${pal}</div></div>`;
  },
  examAnswer(k){const e=this.session.exam;if(!this.session.active||!e)return;const q=this.session.steps[e.i];if(isMulti(q)){const a=Array.isArray(e.ans[e.i])?e.ans[e.i].slice():[],at=a.indexOf(k);if(at>=0)a.splice(at,1);else if(a.length<q.correctIndexes.length)a.push(k);else{toast(`Select exactly ${mxWord(q.correctIndexes.length)}. Deselect one first.`,'amber');return}e.ans[e.i]=a.length?a.sort((x,y)=>x-y):-1;this.renderExam();return}e.ans[e.i]=(e.ans[e.i]===k)?-1:k;this.renderExam()},
  examGo(j){const S=this.session,e=S.exam;if(!S.active||!e||j<0||j>=S.steps.length)return;e.i=j;this.renderExam();window.scrollTo(0,0)},
  examFlag(){const e=this.session.exam;if(!e)return;e.flag[e.i]=!e.flag[e.i];this.renderExam()},
  examKey(e){
    const S=this.session,x=S.exam;if(!x)return;const k=e.key;
    if(/^[1-6]$/.test(k)&&S.steps[x.i].options&&+k<=S.steps[x.i].options.length){this.examAnswer(+k-1)}
    else if(k==='ArrowRight'||k==='n'||k==='N'){e.preventDefault();this.examGo(x.i+1)}
    else if(k==='ArrowLeft'||k==='p'||k==='P'){e.preventDefault();this.examGo(x.i-1)}
    else if(k==='f'||k==='F')this.examFlag();
  },
  examFinish(force){
    const S=this.session,e=S.exam,s=this.state;if(!S.active||!e||S.mode!=='exam')return;
    const n=S.steps.length,un=e.ans.filter(a=>!ansDone(a)).length,fl=e.flag.filter(Boolean).length;
    if(!force&&!confirm(`${un?un+' unanswered (counted wrong). ':''}${fl?fl+' marked for review. ':''}Submit the exam now?`))return;
    this.clearTimer();S.active=false;
    const today=localDate(),by={},wrong=[],scs=[];let correct=0;
    S.steps.forEach((q,k)=>{
      const sc=q.type==='pbq'?(ansDone(e.ans[k])?pbqScore(q,e.ans[k].v).score:0):(isMulti(q)?(mxExact(q,e.ans[k])?1:0):(e.ans[k]===q.correctIndex?1:0)),b=by[q.domain]||(by[q.domain]={c:0,t:0});b.t++;b.c+=sc;correct+=sc;scs[k]=sc;if(sc<1)wrong.push(k);
      const d=s.domains[q.domain]||(s.domains[q.domain]={correct:0,total:0});d.total++;d.correct+=sc;
      if(q.type!=='pbq'&&q.question)this.recQ(q.question,sc);
    });
    const pct=Math.round(100*correct/n),secs=Math.round((Date.now()-e.t0)/1000);
    // XP: capped with the daily drill allowance so exams cannot be farmed
    if(s.drillXp.date!==today)s.drillXp={date:today,xp:0};
    const room=Math.max(0,DRILL_CAP-s.drillXp.xp),xp=Math.min(Math.round(correct*2),room);s.drillXp.xp+=xp;s.xp+=xp;
    // misses go to the spaced-repetition queue (answered-wrong first)
    wrong.filter(k=>ansDone(e.ans[k])).concat(wrong.filter(k=>!ansDone(e.ans[k]))).slice(0,15).forEach(k=>{const q=S.steps[k];if(q.type==='pbq')return;this.srAdd('mcq',{question:q.question,options:q.options,correctIndex:q.correctIndex,...(isMulti(q)?{correctIndexes:q.correctIndexes}:{}),correctExplanation:q.correctExplanation,wrongExplanations:q.wrongExplanations},q.domain)});
    s.exams=(s.exams||[]).concat({d:today,track:e.track,n,pct,secs,timed:!!e.endAt,...(e.mock?{mock:e.mock}:{}),by:Object.fromEntries(Object.entries(by).map(([k,v])=>[k,[f1(v.c),v.t]]))}).slice(-30);
    s.log.push({d:today,m:'exam',p:pct,x:xp});s.log=s.log.slice(-150);s.cached=null;this.save();
    const band=pct>=85?['g','Strong: you are scoring comfortably above where practice exams usually need to be.']:pct>=70?['a','Borderline: keep drilling your weakest domains and retake.']:['r','Not ready yet: focus on the weakest domains below, then retake.'];
    const doms=DOMAINS.filter(d=>d.cert===e.track),rows=doms.map(d=>{const b=by[d.short]||{c:0,t:0},p=b.t?Math.round(100*b.c/b.t):null;return{d,b,p}}).sort((a,b)=>(a.p===null?101:a.p)-(b.p===null?101:b.p));
    const table=rows.map(r=>`<tr><td class="domain-name">${esc(r.d.title)} <span class="tiny dim">${r.d.w}%</span></td><td class="domain-score">${r.b.t?`${f1(r.b.c)}/${r.b.t}`:'-'}</td><td class="domain-bar"><div class="bar"><i style="width:${r.p||0}%;background:${r.p===null?'#777':r.p>=75?'var(--green)':r.p>=50?'var(--amber)':'var(--red)'}"></i></div></td></tr>`).join('');
    const weak=rows.filter(r=>r.p!==null&&r.p<70).slice(0,3);
    const review=wrong.map(k=>{const q=S.steps[k],mine=e.ans[k];if(q.type==='pbq')return pbqReviewHTML(q,mine,k);return`<details class="mt"><summary>Q${k+1}. ${esc(q.question.slice(0,110))}${q.question.length>110?'…':''}</summary><div class="small" style="padding:6px 0"><p>${esc(q.question)}</p><p class="r">Your answer: ${ansDone(mine)?esc(mxMine(q,mine)):'(unanswered)'}</p><p class="g">Correct: ${esc(mxAns(q))}</p><p class="dim">${esc(q.correctExplanation)}</p>${typeof mine==='number'&&mine>=0&&q.wrongExplanations[mine]?`<p class="dim">Why yours is wrong: ${esc(q.wrongExplanations[mine])}</p>`:''}${resBtn(q.kw||mxAns(q),e.track,true)}${learnInline(q)}</div></details>`}).join('');
    const prev=(s.exams||[]).filter(x=>x.track===e.track).slice(-6,-1);
    $('v-results').innerHTML=`<div style="max-width:760px;margin:0 auto"><h1 class="center mb" style="font-size:26px">Exam_Complete</h1>
      <div class="grid g4 mb"><div class="box center"><div class="tiny dim">Score</div><div class="big ${band[0]}">${pct}%</div></div><div class="box center"><div class="tiny dim">Correct</div><div class="big c">${f1(correct)}/${n}</div></div><div class="box center"><div class="tiny dim">Time</div><div class="big">${Math.floor(secs/60)}m</div></div><div class="box center"><div class="tiny dim">XP</div><div class="big g">+${xp}</div></div></div>
      <div class="box mb"><p class="${band[0]}"><b>${band[1]}</b></p><p class="tiny dim">This band is a rule of thumb, not a prediction. Real exams use scaled scoring, and these questions are practice questions, not official ones.</p>${prev.length?`<p class="tiny dim">Previous attempts: ${prev.map(x=>x.pct+'%').join(' · ')}</p>`:''}</div>
      <div class="box mb"><h2>By domain</h2><div class="tbl-wrap"><table class="domain-table"><tbody>${table}</tbody></table></div>${weak.length?`<p class="small a">Focus next: ${weak.map(r=>esc(r.d.title)).join(', ')}.</p>`:''}</div>
      ${this.mockObjHTML(S.steps,scs)}
      <div class="box mb"><h2>Review misses (${wrong.length})</h2><div class="review-list">${wrong.length?review+'<p class="tiny dim mt">Missed multiple-choice questions were added to your spaced-repetition queue.</p>':'<p class="g">Perfect score.</p>'}</div></div>
      <div class="row center" style="justify-content:center"><button class="btn lg cyan" data-click="app.examSetup()">New exam</button><button class="btn lg" data-click="app.showView('dash')">Return to base</button></div></div>`;
    this.showView('results');
    if(pct>=85){confetti();sfx.done()}else sfx.ok();
  },

});
