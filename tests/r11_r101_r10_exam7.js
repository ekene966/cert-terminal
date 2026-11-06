const {JSDOM}=require('jsdom');
const html=require('fs').readFileSync(''+process.env.CT_SINGLE+'/index.html','utf8');
let seq=0;const prompts=[];
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u,o)=>{const b=JSON.parse(o.body),txt=b.contents[0].parts[0].text;prompts.push(txt);let out;
  if(txt.includes('meticulous, skeptical')){const items=[...txt.matchAll(/^#(\d+) \[MCQ\] (.*)$/gm)];out={results:items.map(m=>({index:+m[1],verdict:m[2].includes('BADQ')?'wrong':'ok',issue:m[2].includes('BADQ')?'bad':''}))}}
  else{const n=+txt.match(/Write exactly (\d+)/)[1],dt=txt.match(/Domain: (.*?) \(/)[1];out={mcqs:Array.from({length:n},()=>{const k=++seq;return{question:`GEN ${dt} #${k}${k%7===0?' BADQ':''}`,options:['a','b','c','d'],correctIndex:1,correctExplanation:'because',wrongExplanations:['x','','z','w'],searchTerms:'t',learnMore:[]}})}}
  return{ok:true,status:200,json:async()=>({candidates:[{content:{parts:[{text:JSON.stringify(out)}]},finishReason:'STOP'}]}),text:async()=>''}}}});
const w=dom.window;let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
setTimeout(async()=>{try{
 const app=w.eval('app'),d=w.document;app.state.hidden=w.eval('PBQ_BANK.map(p=>bankId(p.title))'); // v7 behaviour: MCQ-only exam (PBQs are covered by pbq9.js)
 // offline
 app.state.apiKey='';app.state.track='Security+';app.examSetup();
 ok(d.getElementById('ex-track')&&d.getElementById('ex-info').innerHTML.includes('No API key'),'setup renders with offline notice');
 const avail=w.eval("MCQ_BANK.filter(m=>SHORT2CERT[m.d]==='Security+').length");
 d.getElementById('ex-n').value='20';await app.startExam();
 ok(app.session.mode==='exam'&&app.session.steps.length===Math.min(20,avail),'offline exam uses only what exists ('+app.session.steps.length+' of '+avail+')');
 app.examFinish(true);
 // allocation
 const alloc=w.eval('allocByWeight');const doms=w.eval("DOMAINS.filter(d=>d.cert==='Security+')");
 const a=alloc(doms,90);ok(a.reduce((x,y)=>x+y,0)===90&&a.every(x=>x>0),'allocByWeight sums to total: '+a.join(','));
 ok(alloc(doms,20).reduce((x,y)=>x+y,0)===20&&alloc(w.eval("DOMAINS.filter(d=>d.cert==='CISSP')"),20).reduce((x,y)=>x+y,0)===20,'allocation exact for 20');
 // AI exam
 app.state.apiKey='k';app.state.track='Security+';app.examSetup();d.getElementById('ex-track').value='Security+';d.getElementById('ex-n').value='20';
 ok(d.getElementById('ex-info').innerHTML.includes('Building a full exam'),'setup shows AI info');
 await app.startExam();let S=app.session;
 ok(S.active&&S.mode==='exam'&&S.steps.length===20,'AI exam has 20 questions ('+S.steps.length+')');
 ok(!S.steps.some(q=>/BADQ/.test(q.question)),'fact-check dropped BADQ items');
 const byDom={};S.steps.forEach(q=>byDom[q.domain]=(byDom[q.domain]||0)+1);
 ok(Object.keys(byDom).length===5,'all five Security+ domains represented '+JSON.stringify(byDom));
 ok(app.state.qbank['Security+'].length>0&&app.state.qbank['Security+'].every(q=>!/BADQ/.test(q.question)),'clean AI questions cached ('+app.state.qbank['Security+'].length+')');
 ok(prompts.filter(p=>p.includes('Write exactly')).every(p=>p.includes('original ones')),'prompt asks for original questions');
 // UI
 let h=d.getElementById('step-area').innerHTML;
 ok(h.includes('Mark for review')&&h.includes('Finish exam')&&h.includes('[1]')&&!h.includes('right'),'question page, no feedback shown');
 ok(/⏱ \d+:\d\d/.test(d.getElementById('sess-xp').textContent),'timer displayed '+d.getElementById('sess-xp').textContent);
 // answer: keys
 const ev=k=>({key:k,preventDefault(){},target:{tagName:'BODY'},ctrlKey:false,metaKey:false,altKey:false});
 app.globalKey(ev('2'));ok(S.exam.ans[0]===1,'key 2 selects option B');
 app.globalKey(ev('ArrowRight'));ok(S.exam.i===1,'arrow moves next');app.globalKey(ev('f'));ok(S.exam.flag[1]===true,'F marks for review');
 app.globalKey(ev('p'));ok(S.exam.i===0,'p moves back');
 app.examAnswer(1);ok(S.exam.ans[0]===-1,'clicking selected option clears it');app.examAnswer(1);
 // answer first 14 correctly (index = correctIndex), 3 wrong, rest blank
 const rightAns=q=>q.correctIndexes?q.correctIndexes:q.correctIndex,wrongAns=q=>q.correctIndexes?[[...q.options.keys()].find(i=>!q.correctIndexes.includes(i))]:(q.correctIndex+1)%4; // choose-TWO items take an array answer
 S.steps.forEach((q,k)=>{S.exam.ans[k]=k<14?rightAns(q):(k<17?wrongAns(q):-1)});
 let confirmMsg='';w.confirm=m=>{confirmMsg=m;return true};
 const xp0=app.state.xp,sr0=Object.keys(app.state.sr).length,doms0=JSON.stringify(app.state.domains);
 app.examFinish(false);ok(/3 unanswered/.test(confirmMsg)&&/marked/.test(confirmMsg),'finish confirms with unanswered/marked counts');
 h=d.getElementById('v-results').innerHTML;
 ok(S.active===false&&!d.getElementById('v-results').classList.contains('h'),'results shown');
 ok(h.includes('70%')&&h.includes('14/20')&&h.includes('Borderline'),'score 14/20=70% -> Borderline band');
 ok(h.includes('By domain')&&h.includes('Review misses (6)')&&h.includes('Your answer: (unanswered)')&&h.includes('Learn more'),'domain table + review with learn links');
 ok(Object.keys(app.state.sr).length>sr0&&Object.keys(app.state.sr).length-sr0<=6,'misses queued in SR ('+(Object.keys(app.state.sr).length-sr0)+')');
 ok(app.state.xp-xp0===28&&app.state.exams.length===2&&app.state.exams[1].pct===70,'XP=2/correct (28) and history recorded');
 ok(JSON.stringify(app.state.domains)!==doms0,'domain mastery updated');
 // cache reuse: second exam should contain cached questions and fewer generation calls
 prompts.length=0;app.examSetup();d.getElementById('ex-n').value='20';await app.startExam();
 const cachedUsed=app.session.steps.filter(q=>q.src==='cache').length;
 ok(cachedUsed>0&&app.session.steps.length===20,'second exam reuses cache ('+cachedUsed+' cached)');
 // timer expiry auto-submits
 app.session.exam.endAt=Date.now()-1000;app.examTick();
 ok(app.session.active===false&&!d.getElementById('v-results').classList.contains('h'),'timer expiry auto-submits');
 // untimed
 app.examSetup();d.getElementById('ex-timed').checked=false;d.getElementById('ex-n').value='20';await app.startExam();
 ok(app.session.exam.endAt===null&&d.getElementById('sess-xp').textContent==='untimed','untimed mode');
 // leaving
 let asked='';w.confirm=m=>{asked=m;return false};app.showView('dash');ok(/Leave the exam/.test(asked)&&app.session.active,'leaving asks confirmation and cancel keeps exam');
 w.confirm=()=>true;app.showView('dash');ok(app.session.active===false&&app.timer===null,'leaving abandons and clears timer');
 // other tracks work
 for(const t of ['CCNA','AWS CCP','Linux+','CISSP']){app.state.track=t;app.examSetup();d.getElementById('ex-track').value=t;d.getElementById('ex-n').value='20';await app.startExam();const n=app.session.steps.length,tk=app.session.exam&&app.session.exam.track;ok(n===20&&tk===t&&app.session.steps.every(q=>q.type==='pbq'||q.options.length===4),t+' exam builds 20 questions');app.examFinish(true)}
 // hidden questions excluded
 const hid=app.state.qbank['CISSP'][0].question;app.state.hidden.push(w.eval('bankId')(hid));
 app.examSetup();d.getElementById('ex-track').value='CISSP';d.getElementById('ex-n').value='20';await app.startExam();
 ok(!app.session.steps.some(q=>q.question===hid),'reported question excluded from exams');
 app.examFinish(true);
 // dashboard button
 app.showView('dash');ok(d.getElementById('v-dash').innerHTML.includes('Exam simulator'),'exam simulator choice present');
}catch(e){fails++;console.log('FAIL '+e.stack)}
 console.log(fails?'EXAM FAILED':'EXAM OK');process.exit(fails?1:0)},300);
