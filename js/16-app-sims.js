'use strict';
/* app methods: 16-app-sims (added onto the app object defined in 10-app.js) */
Object.assign(app,{
  /* ---------- real test execution for Python tickets ---------- */
  callText(st,tc){
    let a;try{a=JSON.parse(tc.args).map(x=>JSON.stringify(x)).join(', ')}catch(e){a=tc.args}
    const t=`${st.entry}(${a})`;return t.length>140?t.slice(0,137)+'…':t;
  },
  async gradeTests(st,src){
    const total=(st.tests||[]).length;
    if(!total)return{status:'unavailable',why:'No tests for this ticket.'};
    if(!PyRunner.supported())return{status:'unavailable',why:'This browser cannot start the Python sandbox.'};
    try{
      if(st.aiTests&&st._ref===undefined){
        const rr=await PyRunner.run(st.model,st.entry,st.tests,st.setup);
        st._ref=!!(rr&&rr.loaded&&rr.results&&rr.results.length===total&&rr.results.every(r=>r.ok));
        if(!st._ref){st.tests=null;return{status:'unavailable',why:'The auto-generated tests failed against their own reference solution, so they were discarded.'}}
      }
      const r=await PyRunner.run(src,st.entry,st.tests,st.setup);
      const head=`<div class="tiny dim upper">Python sandbox · ${total} tests</div>`;
      if(r.timeout)return{status:'timeout',pass:0,total,pct:0,summary:'timed out',html:head+`<p class="r small">✗ Timed out after 6 seconds. Look for an infinite loop or a very slow algorithm.</p>`};
      if(!r.loaded)return{status:'loaderror',pass:0,total,pct:0,summary:'script failed to load: '+r.error,html:head+`<p class="r small">✗ Your script did not load: <code>${esc(r.error)}</code></p>`};
      const rows=r.results.map((x,i)=>{
        const ex=i<2,label=ex?`Example ${i+1}`:`Hidden test ${i+1}`;
        if(x.ok)return`<div class="g small">✓ ${label}</div>`;
        if(ex)return`<div class="r small">✗ ${label}: <code>${esc(this.callText(st,st.tests[i]))}</code><br>&nbsp;&nbsp;expected <code>${esc(st.tests[i].expect.slice(0,160))}</code> but got <code>${esc(x.err||x.got.slice(0,160))}</code></div>`;
        return`<div class="r small">✗ ${label}: ${x.err?esc(x.err.slice(0,120)):'wrong result'}</div>`;
      }).join('');
      const pass=r.results.filter(x=>x.ok).length,pct=Math.round(100*pass/total);
      const fails=r.results.map((x,i)=>x.ok?null:(i<2?`Example ${i+1} (${this.callText(st,st.tests[i])}) expected ${st.tests[i].expect.slice(0,80)} got ${(x.err||x.got).slice(0,80)}`:`Hidden test ${i+1} ${x.err?'raised '+x.err.slice(0,60):'wrong result'}`)).filter(Boolean);
      const out=r.stdout?`<details><summary class="tiny dim">Your print() output</summary><pre class="codebox">${esc(r.stdout)}</pre></details>`:'';
      return{status:'ok',pass,total,pct,summary:`${pass}/${total} tests passed`+(fails.length?'. Failures: '+fails.join('; '):''),html:head+`<b class="${pct===100?'g':pct>=50?'a':'r'}">${pass} / ${total} tests passed</b>${rows}${out}`};
    }catch(e){return{status:'unavailable',why:'Python sandbox unavailable ('+e.message+').'}}
  },
  async runOnly(){
    const S=this.session,st=this.cur(),inp=$('wr-in'),box=$('wr-tests');
    if(!S.active||S.answered||!inp||!inp.value.trim()||this.pyBusy||!st.tests)return;
    this.pyBusy=true;box.classList.remove('h');box.className='box mt';
    box.innerHTML='<span class="c pulse">Starting the Python sandbox… the first run downloads about 10 MB.</span>';
    const b=$('wr-run');if(b)b.disabled=true;
    try{
      const tr=await this.gradeTests(st,inp.value);
      if(this.cur()!==st||!$('wr-tests'))return;
      box.innerHTML=tr.status==='unavailable'?`<span class="a small">${esc(tr.why)} You can still submit for review.</span>`:tr.html;
    }finally{this.pyBusy=false;const b2=$('wr-run');if(b2)b2.disabled=false}
  },

  /* ---------- Helpdesk Simulator ---------- */
  async startHelpdesk(){
    if(!this.guardNew())return;
    const s=this.state,tok=++this.genToken;let steps=null;
    this.showLoading(s.apiKey?'Opening the ticket queue…':'Loading offline tickets…');
    if(s.apiKey){
      try{
        const d=await withRetry(()=>gemini({prompt:`You write realistic IT helpdesk tickets for a training app. Create exactly 3 tickets that a technician can resolve with a short script: one in bash, one in powershell, one in python. Difficulty: ${s.difficulty==='Hard'?'harder, with edge cases':'beginner to intermediate'}.
For each: ticket (the user's complaint with system context, 1-3 sentences), language (bash, powershell or python), prompt (the exact task for the technician, naming inputs and expected output), modelAnswer (a correct, safe script), rubric (what a good solution must include). If the language is python, ALSO return entryPoint (the name of a pure function the learner must define; state its exact signature and behavior, including tie-breaking and ordering, in the prompt; no input(), files, network or randomness; the return value must be JSON-serializable with exactly one correct result for each test) and testCases (5 to 7 items; each has args = a JSON array string of the function arguments and expected = a JSON string of the return value). modelAnswer must define that function and pass every test case. Never include destructive tasks.`,temperature:.8,schema:{type:'OBJECT',properties:{tickets:S_ARR({type:'OBJECT',properties:{ticket:S_STR,language:S_STR,prompt:S_STR,modelAnswer:S_STR,rubric:S_STR,entryPoint:S_STR,testCases:TESTCASES_SCHEMA},required:['ticket','language','prompt','modelAnswer','rubric']},3,3)},required:['tickets']}}));
        if(tok!==this.genToken)return;
        steps=d.tickets.slice(0,3).map(t=>{if(typeof t.prompt!=='string'||typeof t.modelAnswer!=='string')throw new Error('Malformed ticket.');const cl=['bash','cmd','powershell','python'].includes(String(t.language).toLowerCase())?String(t.language).toLowerCase():'bash';const o={type:'write',code:true,drill:true,cl,ticket:String(t.ticket||''),prompt:t.prompt,instr:'',model:t.modelAnswer,rubric:String(t.rubric||'Accept any correct approach.'),domain:({bash:'AU-CLI',cmd:'AU-CLI',powershell:'AU-PS',python:'AU-Py'})[cl],src:'ai'};if(cl==='python'){const tt=parseTests(t.entryPoint,t.testCases);if(tt){o.entry=t.entryPoint;o.tests=tt;o.aiTests=true}}return o});
      }catch(e){if(tok!==this.genToken)return;steps=null;toast('AI tickets unavailable: '+e.message+' Using offline tickets.','amber')}
    }
    if(!steps){const pool=CODE_BANK,by={};shuffle(pool).forEach(t=>{(by[t.cl]=by[t.cl]||[]).push(t)});const langs=shuffle(Object.keys(by));steps=[];for(let i=0;steps.length<3&&i<12;i++){const l=langs[i%langs.length],t=by[l].shift();if(t)steps.push({type:'write',code:true,drill:true,cl:t.cl,ticket:t.ticket,prompt:t.prompt,instr:t.instr,model:t.model,rubric:t.rubric,domain:t.d,src:'bank',entry:t.entry,tests:t.tests,setup:t.setup})}}
    if(tok!==this.genToken)return;
    this.startRun({mode:'helpdesk',steps,label:`Helpdesk Simulator · ${steps.length} tickets`});
  },

  /* ---------- Interview Simulator ---------- */
  async startInterview(){
    if(!this.guardNew())return;
    const s=this.state,tok=++this.genToken,tags=INTERVIEW_TAGS[s.track]||INTERVIEW_TAGS.Mixed,dom=(unitsFor(s.track)[0]||{}).domain||'Concepts';
    const trackName=s.track==='Mixed'?'IT support, networking and security':TRACK_META[s.track].full;
    let qs=null;
    this.showLoading(s.apiKey?'Preparing your interviewer…':'Loading interview questions…');
    if(s.apiKey){
      try{
        const d=await withRetry(()=>gemini({prompt:`You are a hiring manager interviewing a candidate for an entry- to mid-level IT role related to: ${trackName}. Ask exactly 5 open-ended questions: 3 technical (a mix of conceptual and troubleshooting scenarios), 1 about automation or tooling, 1 behavioral (STAR style). Difficulty: ${s.difficulty==='Hard'?'senior-leaning':'entry to mid level'}. For each give question and keyPoints (4-6 short strings describing what a strong answer covers).`,temperature:.8,schema:{type:'OBJECT',properties:{questions:S_ARR({type:'OBJECT',properties:{question:S_STR,keyPoints:S_ARR(S_STR,3,7)},required:['question','keyPoints']},5,5)},required:['questions']}}));
        if(tok!==this.genToken)return;
        qs=d.questions.slice(0,5).map(q=>{if(typeof q.question!=='string'||!Array.isArray(q.keyPoints))throw new Error('Malformed question.');return{q:q.question,pts:q.keyPoints.map(String)}});
      }catch(e){if(tok!==this.genToken)return;qs=null;toast('AI interviewer unavailable: '+e.message+' Using the offline bank.','amber')}
    }
    if(!qs){
      let pool=INTERVIEW_BANK.filter(x=>x.t.some(t=>tags.includes(t)));if(pool.length<5)pool=INTERVIEW_BANK;
      const beh=INTERVIEW_BANK.filter(x=>x.t.includes('behavioral')),pick5=shuffle(pool).slice(0,5);
      if(beh.length&&!pick5.some(x=>x.t.includes('behavioral')))pick5[4]=pick(beh);
      qs=uniqBy(pick5,x=>x.q);
    }
    if(tok!==this.genToken)return;
    const steps=qs.map(x=>({type:'write',interview:true,drill:true,domain:dom,prompt:x.q,instr:'Answer as you would in the room: 4 to 8 sentences, structured, with a concrete example if you have one.',model:x.pts.map(p=>'• '+p).join('\n'),rubric:x.pts.join('; ')}));
    this.startRun({mode:'interview',steps,label:`Interview Simulator · ${steps.length} questions`});
  },

});
