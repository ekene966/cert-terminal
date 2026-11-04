// UI shell and design system: large titles, theme auto, no external fonts, structured Progress, consistent rows, switches.
const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
const R=p=>fs.readFileSync(__dirname+'/../'+p,'utf8');
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
const mk=(dark)=>new Promise(res=>{
 const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){
  w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
  const mq={matches:!!dark,addEventListener(){},removeEventListener(){}};w.matchMedia=q=>/prefers-color-scheme: dark/.test(q)?mq:{matches:false,addEventListener(){},removeEventListener(){}};
  w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
 setTimeout(()=>res({w:dom.window,a:dom.window.eval('app'),D:dom.window.document}),500)});
(async()=>{
 const t=await mk(false),a=t.a,w=t.w,D=t.D;
 const ev=s=>w.eval(s);
 // ---- content integrity (built files)
 let multi=0,bad=0;
 for(const f of fs.readdirSync(__dirname+'/../content').filter(x=>x.endsWith('.json')&&x!=='manifest.json')){
  for(const q of JSON.parse(R('content/'+f)).questions){
   if(!q.correctIndexes)continue;multi++;
   const c=q.correctIndexes,n=q.options.length;
   if(!(n>=5&&n<=6&&c.length>=2&&c.length<=3&&c.every(i=>Number.isInteger(i)&&i>=0&&i<n)&&new Set(c).size===c.length&&c.includes(q.correctIndex)&&/select (two|three)/i.test(q.question)&&new Set(q.options).size===n&&q.wrong.every((x,i)=>c.includes(i)?x==='':x.length>0)))bad++;
  }
 }
 ok(multi>=25&&bad===0,'built multi-select items are well formed ('+multi+' items, '+bad+' bad)');
 // ---- pack parser
 const parse=s=>ev('packParse')(JSON.stringify(s),'t',[],50);
 const base={type:'mcq',domain:'Threats',question:'Which TWO of these are common attack vectors for malware? Select TWO.',options:['a1 email','b2 usb','c3 backup','d4 update','e5 change'],explanation:'because'};
 let p=parse([{...base,correctIndexes:[0,1]}]);
 ok(p.mcq.length===1&&JSON.stringify(p.mcq[0].ax)==='[0,1]'&&p.mcq[0].o.length===5&&p.mcq[0].w[0]===''&&p.mcq[0].w[1]===''&&p.errors.length===0,'packParse keeps a 5-option multi-select item with ax');
 p=parse([{...base,correctIndexes:[0]}]);ok(p.mcq.length===0&&p.errors.length===1,'a lone correctIndexes entry with 5 options is not accepted as multi-select');
 p=parse([{...base,options:['a','b','c','d'],correctIndexes:[0,1]}]);ok(p.mcq.length===0&&p.errors.length===1,'multi-select with 4 options is rejected');
 p=parse([{...base,correctIndexes:[0,9]}]);ok(p.mcq.length===0&&p.errors.length===1,'out-of-range correct index is rejected');
 p=parse([{...base,options:['a','b','c','d'],correctIndex:2}]);ok(p.mcq.length===1&&!p.mcq[0].ax,'old single-answer items still load');
 p=parse([{...base,options:['a','b','c','d','e'],correctIndex:2}]);ok(p.mcq.length===0,'5 options without correctIndexes is still rejected');
 // ---- step building
 const m={q:base.question,o:base.options,a:0,ax:[0,3],why:'w',w:['','x','y','','z'],d:'Threats'};
 let all=true;for(let i=0;i<20;i++){const s=ev('mkMcqStep')(m);const c=s.correctIndexes;if(!(c.length===2&&c.every(k=>['a1 email','d4 update'].includes(s.options[k]))&&s.wrongExplanations.every((x,k)=>c.includes(k)?x==='':x!=='')&&c.includes(s.correctIndex)))all=false}
 ok(all,'shuffle keeps correctIndexes, correctIndex and per-option notes aligned');
 ok(!ev('mkMcqStep')({...m,ax:undefined}).correctIndexes,'a single-answer item has no correctIndexes');
 // ---- practice session
 const step=()=>ev('mkMcqStep')(m);
 let st=step();a.state.sr={};a.startRun({mode:'daily',steps:[st,step()]});
 ok(!!D.getElementById('mx-check')&&D.querySelectorAll('#mcq-opts .opt').length===5&&D.getElementById('mx-check').disabled,'multi step renders 5 options and a disabled Check button');
 a.mxToggle(st.correctIndexes[0]);ok(D.getElementById('mx-check').disabled&&/1 of 2/.test(D.getElementById('mx-count').textContent),'Check stays disabled until exactly 2 are chosen');
 const wrongIdx=[0,1,2,3,4].find(i=>!st.correctIndexes.includes(i));
 a.mxToggle(st.correctIndexes[1]);a.mxToggle(wrongIdx);
 ok(a.mxSel.length===2&&!a.mxSel.includes(wrongIdx),'cannot select more than the required number');
 a.mxToggle(st.correctIndexes[1]);a.mxToggle(wrongIdx);a.mxSubmit();
 ok(a.session.correct===0&&a.session.graded===1&&Object.keys(a.state.sr).length===1,'one right plus one wrong scores zero and joins the review queue');
 const item=Object.values(a.state.sr)[0];
 ok(JSON.stringify(item.data.correctIndexes)===JSON.stringify(st.correctIndexes),'the review queue keeps correctIndexes');
 ok(D.querySelectorAll('#mcq-opts .opt.right').length===2&&D.querySelectorAll('#mcq-opts .opt.wrong').length===1,'feedback marks both correct options and the wrong pick');
 a.advance();
 const st2=a.cur();st2.correctIndexes.forEach(i=>a.mxToggle(i));a.mxSubmit();
 ok(a.session.correct===1&&a.session.graded===2,'the exact pair scores full credit');
 // ---- review queue round trip
 a.state.sr[item.id].due='2000-01-01';a.session.active=false;a.guardNew=()=>true;let run=null;const sr=a.startRun;a.startRun=o=>{run=o};a.startReview();a.startRun=sr;
 ok(run&&run.steps[0].type==='mcq'&&isMultiOf(run.steps[0]),'a review step rebuilt from the queue is still multi-select');
 function isMultiOf(s){return Array.isArray(s.correctIndexes)&&s.correctIndexes.length===2}
 // ---- exam scoring
 const es=[step(),ev('mkMcqStep')({q:'Which port is HTTPS? Plain question text here.',o:['80','443','22','25'],a:1,why:'w',w:['n','','n','n'],d:'Threats'})];
 a.startRun({mode:'exam',steps:es});a.session.exam={i:0,ans:[-1,-1],flag:[false,false],t0:Date.now(),track:'Security+'};a.renderExam();
 ok(/Select TWO/.test(D.getElementById('step-area').textContent),'exam shows the Select TWO hint');
 es[0].correctIndexes.forEach(i=>a.examAnswer(i));
 ok(JSON.stringify(a.session.exam.ans[0])===JSON.stringify([...es[0].correctIndexes].sort((x,y)=>x-y))&&ev('ansDone')(a.session.exam.ans[0]),'exam stores a multi answer as an array and counts it answered');
 const extra=[0,1,2,3,4].find(i=>!es[0].correctIndexes.includes(i));a.examAnswer(extra);
 ok(a.session.exam.ans[0].length===2,'exam also refuses a third pick');
 a.examGo(1);a.examAnswer(es[1].correctIndex);
 a.examFinish(true);
 ok(a.state.exams.length===1&&a.state.exams[0].pct===100,'exam scoring gives full credit for an exact multi answer plus a correct single answer ('+(a.state.exams[0]||{}).pct+'%)');
 console.log(fails?'FAILED':'ALL PASS');process.exit(fails?1:0)})();
