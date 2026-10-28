const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
setTimeout(async()=>{const w=dom.window,a=w.eval('app'),s=a.state;
 s.track='Security+';await a.ensureContent();
 const click=sel=>w.document.querySelector(sel).click?w.document.querySelector(sel):null;
 // 1 level maths
 s.qs=s.qs||{};
 s.qs.L2={n:3,c:.5,l:0};s.qs.L0={n:2,c:2,l:1};s.qs.L1={n:2,c:1,l:0};s.qs.NEW={n:1,c:0,l:0};
 ok(a.rampLevel('L2','qs')===2&&a.rampLevel('L0','qs')===0&&a.rampLevel('L1','qs')===1&&a.rampLevel('NEW','qs')===0&&a.rampLevel('none','qs')===0,'rampLevel: stubborn 2, tricky 1, fine 0, too few tries 0');
 // 2 MCQ ramp
 const m=w.eval('MCQ_BANK').find(x=>w.eval('MCQ_BANK').filter(y=>y.d===x.d).length>8),id=w.eval('bankId')(m.q);
 s.qs[id]={n:3,c:.5,l:0};
 a.startRun({mode:'daily',steps:[w.eval('mkMcqStep')(m)],label:'t'});
 ok(!!w.document.getElementById('ramp-box'),'hard MCQ shows the learning ramp');
 const st=a.cur();a.rampHint();a.rampHint();a.rampHint();
 const dis=[...w.document.querySelectorAll('#mcq-opts .opt')].map(b=>b.disabled);
 ok(dis.filter(Boolean).length===2&&!dis[st.correctIndex],'level 2: two hints rule out two wrong answers, never the right one');
 a.answerMCQ(st.correctIndex);
 ok(Math.abs(a.session.correct-.5)<1e-9,'hinted correct answer earns reduced credit (0.5)');
 ok(a.session.steps.length>1&&a.session.steps[1].rampExtra===true,'build-up questions queued after a hinted/missed hard item');
 ok(!a.session.steps.slice(1).some(x=>x.question===m.q),'build-up never repeats the same question');
 // 3 normal item: no ramp, full credit
 const m2=w.eval('MCQ_BANK').find(x=>x.q!==m.q&&w.eval('bankId')(x.q)!==id);
 a.startRun({mode:'daily',steps:[w.eval('mkMcqStep')(m2)],label:'t'});
 ok(!w.document.getElementById('ramp-box'),'normal MCQ has no ramp');
 a.answerMCQ(a.cur().correctIndex);ok(a.session.correct===1&&a.session.steps.length===1,'normal item: full credit, nothing queued');
 // 4 exam mode off
 a.session.mode='exam';ok(a.rampOn()===false,'ramp off in exam mode');a.session.mode='daily';
 s.ramp=false;ok(a.rampOn()===false,'state.ramp=false turns it off');delete s.ramp;
 // 5 PBQ ramp
 const pq=w.eval('PBQ_BANK').find(x=>x.kind==='match'),pid=w.eval('bankId')(pq.title);
 s.pqs={};s.pqs[pid]={n:3,c:.5,l:0};
 a.startRun({mode:'pbq',steps:[w.eval('mkPbq')(pq)],label:'t'});
 ok(!!w.document.getElementById('ramp-box'),'hard PBQ shows the learning ramp');
 a.rampHint();ok(/of \d+ rows are right/.test(w.document.getElementById('ramp-out').textContent),'PBQ hint 1 reveals only the count');
 a.rampHint();ok(/Rows still wrong/.test(w.document.getElementById('ramp-out').textContent),'PBQ hint 2 names wrong rows');
 ok(!/Correct/.test(w.document.getElementById('ramp-out').textContent),'hints do not reveal the answers');
 a.pbqCheck();
 ok(s.pqs[pid].n===4&&s.pqs[pid].l===0,'PBQ result recorded in pqs');
 ok(a.session.steps.length===2&&a.session.steps[1].rampRetry===true,'missed hard PBQ is retried later in the session');
 ok(a.session.correct<1,'PBQ hint penalty applied');
 // 6 PBQ stats recorded for normal items too
 const pq2=w.eval('PBQ_BANK').find(x=>x.kind==='order');
 a.startRun({mode:'pbq',steps:[w.eval('mkPbq')(pq2)],label:'t'});a.pbqCheck();
 ok(s.pqs[w.eval('bankId')(pq2.title)].n===1,'first PBQ attempt recorded');
 console.log(fails?'FAILS '+fails:'ALL PASS');
},1500);
