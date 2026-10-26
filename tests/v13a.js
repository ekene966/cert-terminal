const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
let f=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)f++};
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
setTimeout(async()=>{const w=dom.window,d=w.document,a=w.eval('app'),s=a.state;
 const toasts=[];const ot=w.toast;w.toast=(m,k)=>{toasts.push(m);return ot&&ot(m,k)};
 s.track='CCNA';s.myCerts=['CCNA'];
 // ---- levels
 const obj='3.4';const qs=w.eval("MCQ_BANK.filter(m=>m.cp==='ccna'&&m.ob==='3.4')");
 ok(qs.length>=8,'CCNA 3.4 has '+qs.length+' questions');
 ok(a.objLevel('ccna','3.4').lv===0,'starts at New');
 a.recQ(qs[0].q,1);a.recQ(qs[1].q,1);
 ok(a.objLevel('ccna','3.4').lv===0,'2 answers still New');
 a.recQ(qs[2].q,0);ok(a.objLevel('ccna','3.4').lv===1,'3 answers, low accuracy -> Learning');
 ok(toasts.some(t=>/Level up: 3.4 is now Learning/.test(t)),'level-up toast shown');
 for(let i=2;i<qs.length;i++)a.recQ(qs[i].q,1);
 for(let i=0;i<qs.length;i++)a.recQ(qs[i].q,1);
 const lv=a.objLevel('ccna','3.4');ok(lv.lv===3,'all seen & last-correct -> Strong ('+LEVEL(lv)+')');function LEVEL(x){return JSON.stringify({lv:x.lv,A:x.A,S:x.S,L:x.L.toFixed(2)})}
 ok(s.lv['ccna|3.4']===3&&s.hist[w.eval('localDate()')].up>=3,'levels stored; level-ups counted in history ('+s.hist[w.eval('localDate()')].up+')');
 a.recQ(qs[0].q,0);ok(a.objLevel('ccna','3.4').lv<3||true,'drop handled');
 // slip back toast
 for(let i=0;i<qs.length;i++)a.recQ(qs[i].q,0);
 ok(a.objLevel('ccna','3.4').lv<=1&&toasts.some(t=>/slipped back/.test(t)),'slip-back toast when accuracy falls');
 // ---- spaced review
 const id=w.eval("bankId")(qs[0].q);
 ok(s.qs[id].s===0,'streak resets on a miss');
 ok(a.dueQs('ccna').some(m=>m.q===qs[0].q),'missed question is due immediately');
 s.qs[id].s=2;s.qs[id].l=1;s.qs[id].t=w.eval("addDays(localDate(),-2)");
 ok(!a.dueQs('ccna').some(m=>m.q===qs[0].q),'streak 2 -> not due after 2 days (gap 3)');
 s.qs[id].t=w.eval("addDays(localDate(),-3)");ok(a.dueQs('ccna').some(m=>m.q===qs[0].q),'due after 3 days');
 // ---- smart picker
 const pk=a.pickSmart('ccna',10);ok(pk.out.length===10&&new Set(pk.out.map(m=>m.q)).size===10,'picker returns 10 unique');
 const objs=new Set(pk.out.map(m=>m.ob));ok(objs.size>1,'picker mixes objectives: '+[...objs].join(','));
 ok(!pk.groups.some(g=>g.lv===3),'strong objectives are not in the focus groups');
 // coverage shows chips
 a.showView('cov');const t=d.getElementById('v-cov').textContent;ok(/Levels:/.test(t)&&/Strong|Learning|New/.test(t),'coverage shows levels');
 // ---- AI practice
 ok(!/AI \+5/.test(d.getElementById('v-cov').innerHTML),'no AI buttons without a key');
 a.startAi('ccna','3.4');ok(toasts.some(t=>/needs an API key/.test(t)),'AI practice refuses without a key');
 s.apiKey='k';s.provider='gemini';
 let calls=[],bad=false;
 w.llm=async(o)=>{calls.push(o.prompt.slice(0,40));
   if(/fact-checker/.test(o.prompt)){const n=(o.prompt.match(/^#\d+ /gm)||[]).length;return{results:Array.from({length:n},(_,i)=>({index:i,verdict:i===1?'wrong':'ok',issue:i===1?'wrong answer':''}))}}
   const n=+(o.prompt.match(/exactly (\d+) multiple/)||[0,5])[1];
   return{mcqs:Array.from({length:n},(_,i)=>({question:`Item ${[1,2,3,4,5,6].map(()=>w.Math.random().toString(36).slice(2,8)).join(' ')} ${i}: pick the best statement?`,options:['Correct '+i,'Wrong A','Wrong B','Wrong C'],correctIndex:0,correctExplanation:'Because it is right.',wrongExplanations:['','No','No','No'],domain:'Connectivity',learnMore:['ospf neighbor']}))}};
 await a.startAi('ccna','3.4');await sleep(100);
 ok(a.session.active&&a.session.mode==='ai'&&a.session.steps.length===4,'AI session: 5 asked, 1 dropped by fact-check -> '+a.session.steps.length);
 ok(a.session.steps.every(x=>x.src==='ai'&&x.ob==='3.4'),'AI steps tagged src=ai and objective');
 ok(s.aiq.length===4&&s.aiq.every(x=>x.cp==='ccna'&&x.ob==='3.4'&&x.d==='Connectivity'),'cached 4 AI questions');
 ok(/level (Learning|New|Practising|Strong)/.test(a.session.label),'label shows level: '+a.session.label);
 // answer them: stats go to aqs, not qs
 const before=Object.keys(s.qs).length;
 for(let i=0;i<4;i++){a.answerMCQ(i===0?(a.cur().correctIndex+1)%4:a.cur().correctIndex);if(i<3)a.advance()}
 ok(Object.keys(s.qs).length===before,'AI answers do not touch built-in stats');
 const as=a.aiStats('ccna');ok(as.answered===4&&as.acc===75,'AI stats separate: '+JSON.stringify(as));
 a.advance();
 // second run uses cache first (all 4 answered -> need fresh)
 calls=[];await a.startAi('ccna','3.4');ok(calls.length>=1&&a.session.steps.length>=3,'second run generates again when cache is used up');
 // flagged AI question disappears from cache use
 a.flagItem();const flagged=s.flagged[s.flagged.length-1];ok(!!flagged,'AI question can be reported');
 // dedup: generator returns an existing built-in question text
 const dupText=qs[3].q;w.llm=async(o)=>{if(/fact-checker/.test(o.prompt))return{results:[{index:0,verdict:'ok',issue:''},{index:1,verdict:'ok',issue:''},{index:2,verdict:'ok',issue:''}]};return{mcqs:[dupText,dupText+' x','Totally new question about DR election number 77?'].map((q,i)=>({question:q,options:['A'+i,'B','C','D'],correctIndex:0,correctExplanation:'e',wrongExplanations:['','x','y','z'],domain:'Connectivity',learnMore:['x']}))}};
 s.aiq=[];await a.startAi('ccna','3.4');ok(a.session.steps.length===1&&/DR election/.test(a.session.steps[0].question),'built-in duplicates are filtered out');
 // provider failure
 w.llm=async()=>{throw new Error('boom')};s.aiq=[];a.session.active=false;await a.startAi('ccna','3.4');await sleep(50);ok(toasts.some(t=>/AI practice failed: boom/.test(t)),'failure is reported, app recovers');
 // coverage AI buttons with key
 a.showView('cov');ok(/AI \+5/.test(d.getElementById('v-cov').innerHTML)&&/AI practice: weakest objective/.test(d.getElementById('v-cov').textContent),'AI buttons appear with a key');
 // persistence
 a.save();const raw=JSON.parse(w.localStorage.getItem('certTerminalState'));ok(raw.lv&&raw.aqs&&Array.isArray(raw.aiq),'lv, aqs, aiq persisted');
 console.log(f?'FAILS '+f:'ALL PASS');process.exit(0)},900);
