'use strict';
/* 37-multi-select: "choose TWO/THREE" questions, as on the real CompTIA, AWS and Cisco exams.
   Data: a built bank item has `ax` (sorted correct option indexes, 2 or 3) and 5 to 6 options; a step carries `correctIndexes`
   (and `correctIndex` = one of them, so old code paths never crash). Scoring is exact match, no partial credit. */
const isMulti=st=>!!st&&Array.isArray(st.correctIndexes)&&st.correctIndexes.length>1;
const mxHas=(ans,k)=>Array.isArray(ans)?ans.includes(k):ans===k;
const mxAns=st=>isMulti(st)?st.correctIndexes.map(i=>st.options[i]).join('; '):st.options[st.correctIndex];
const mxWord=n=>({2:'TWO',3:'THREE'}[n]||String(n));
const mxExact=(st,picked)=>{const c=st.correctIndexes,p=Array.isArray(picked)?picked:[];return c.length===p.length&&c.every(i=>p.includes(i))};
const mxMine=(q,mine)=>Array.isArray(mine)?mine.map(i=>q.options[i]).join('; '):(mine>=0?q.options[mine]:'');
Object.assign(app,{
  mxRender(st){
    const S=this.session,need=st.correctIndexes.length;this.mxSel=[];
    const opts=st.options.map((o,i)=>`<button class="btn opt" data-click="app.mxToggle(${i})" aria-pressed="false"><span class="dim">[${i+1}]</span> ${esc(o)}</button>`).join('');
    $('step-area').innerHTML=`<div style="max-width:760px;margin:0 auto">
      <div class="box mb"><span class="tiny a upper">Scenario · select ${mxWord(need)}</span><div class="qtext" style="font-size:16px;margin:6px 0 0">${qHtml(st.question)}</div></div>
      <div id="mcq-opts">${opts}</div><div id="mcq-fb" class="box mt h"></div>
      <div class="row mt sticky-next"><span id="mx-count" class="tiny dim grow">0 of ${need} selected</span><button id="mx-check" class="btn cyan" data-click="app.mxSubmit()" disabled>Check answer</button><button id="mcq-next" class="btn h" data-click="app.advance()">${S.step===S.steps.length-1?'Finish »':'Next »'}</button></div></div>`;
    this.confPrompt(st);
  },
  mxToggle(i){
    const S=this.session,st=this.cur();if(!S.active||S.answered||!isMulti(st)||!(i>=0&&i<st.options.length))return;
    const sel=this.mxSel||(this.mxSel=[]),at=sel.indexOf(i);
    if(at>=0)sel.splice(at,1);else if(sel.length<st.correctIndexes.length)sel.push(i);else{toast(`Select exactly ${mxWord(st.correctIndexes.length)}. Tap one to deselect first.`,'amber');return}
    [...document.querySelectorAll('#mcq-opts .opt')].forEach((b,k)=>{const on=sel.includes(k);b.classList.toggle('sel',on);b.setAttribute('aria-pressed',on)});
    $('mx-count').textContent=`${sel.length} of ${st.correctIndexes.length} selected`;$('mx-check').disabled=sel.length!==st.correctIndexes.length;
  },
  /* shortcut: grading and feedback repeat the shape of answerMCQ rather than refactoring it; fold them together if a third answer style appears */
  mxSubmit(){
    const S=this.session,st=this.cur();if(!S.active||S.answered||!isMulti(st))return;
    const sel=(this.mxSel||[]).slice(),need=st.correctIndexes.length;if(sel.length!==need){toast(`Select exactly ${mxWord(need)}.`,'amber');return}
    this.undoSnap();S.answered=true;
    const full=mxExact(st,sel),credit=full?1:0;
    S.graded++;S.correct+=credit;this.recordRunDomain(st.domain,credit);this.recQ(st.question,credit);
    let gain=Math.round(50*credit);if(!credit&&this.state.difficulty==='Hard')gain-=10;S.xp+=gain;
    const btns=[...document.querySelectorAll('#mcq-opts .opt')];btns.forEach(b=>b.disabled=true);
    st.correctIndexes.forEach(i=>btns[i].classList.add('right'));sel.filter(i=>!st.correctIndexes.includes(i)).forEach(i=>btns[i].classList.add('wrong'));
    if(!st.drill){const d=this.state.domains[st.domain]||(this.state.domains[st.domain]={correct:0,total:0});d.total++;d.correct+=credit}
    if(st.srId)this.srResult(st.srId,full);else if(!full&&!st.drill)this.srAdd('mcq',{question:st.question,options:st.options,correctIndex:st.correctIndex,correctIndexes:st.correctIndexes,correctExplanation:st.correctExplanation,wrongExplanations:st.wrongExplanations},st.domain);
    if(!full)S.missed.push({t:st.question.slice(0,90),kw:kwFor(st),d:st.domain});
    full?sfx.ok():sfx.bad();
    const fb=$('mcq-fb');fb.classList.remove('h');fb.className='box mt '+(full?'':'red');
    let h=`<b class="${full?'g':'r'}">${full?'ACCESS GRANTED':'ACCESS DENIED'}</b>`;
    if(!full){
      const why=sel.filter(i=>!st.correctIndexes.includes(i)).map(i=>st.wrongExplanations[i]).filter(Boolean);
      const missed=st.correctIndexes.filter(i=>!sel.includes(i)).map(i=>st.options[i]);
      if(why.length)h+=`<p class="a">Why a pick is wrong: ${why.map(esc).join(' ')}</p>`;
      if(missed.length)h+=`<p class="a">You missed: ${missed.map(esc).join('; ')}</p>`;
      h+=`<p class="g">Correct: ${esc(mxAns(st))}</p>`;
    }
    h+=`<p>${esc(st.correctExplanation)}</p><div class="mt row">${this.extraBtns(st)}</div>`;
    fb.innerHTML=h;this.mlogPrompt(st,credit);this.confAfter(st,credit);$('mcq-next').classList.remove('h');$('mx-check').classList.add('h');this.xpBadge();this.undoShow();
  }
});
