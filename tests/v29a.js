const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
setTimeout(async()=>{const w=dom.window,a=w.eval('app'),s=a.state;
 const E=w.eval,wait=ms=>new Promise(r=>setTimeout(r,ms));
 s.track='Security+';await a.ensureContent(['Security+']);
 const doms=E("DOMAINS.filter(d=>d.cert==='Security+')"),bank=a.mockBank('Security+'),alloc=E('allocByWeight')(doms,79);
 const plan=(k,n=79)=>E('mockPlan')(doms,bank,n,k,'Security+|mock');
 ok(bank.length>1500&&bank.every(m=>m.cp&&!m.pack&&m.ob),'mock bank = shipped content only, every question has an objective ('+bank.length+')');
 const p1=plan(1),p1b=plan(1),p2=plan(2),p3=plan(3);
 ok(p1.length===79&&JSON.stringify(p1.map(m=>m.q))===JSON.stringify(p1b.map(m=>m.q)),'planner returns 79 and is deterministic');
 ok(new Set(p1.map(m=>m.q)).size===79,'no repeated question inside a mock');
 let balanced=true,covered=true,expTotal=0,gotTotal=0;
 doms.forEach((d,i)=>{
   const objs=[...new Set(bank.filter(m=>m.d===d.short).map(m=>m.ob))],picks={};p1.filter(m=>m.d===d.short).forEach(m=>picks[m.ob]=(picks[m.ob]||0)+1);
   const vals=objs.map(o=>picks[o]||0),sum=vals.reduce((x,y)=>x+y,0);
   if(sum!==alloc[i])balanced=false;
   const got=Object.keys(picks).length,exp=Math.min(alloc[i],objs.length);expTotal+=exp;gotTotal+=got;if(got!==exp)covered=false;
   if(alloc[i]>=objs.length&&Math.max(...vals)-Math.min(...vals)>1)balanced=false;
 });
 ok(balanced,'each domain gets its weighted share of slots and objectives within a domain differ by at most one question');
 ok(covered,'every objective is touched when the slots allow ('+gotTotal+' of '+expTotal+' possible)');
 const ov=(x,y)=>{const sx=new Set(x.map(m=>m.q));return y.filter(m=>sx.has(m.q)).length/79};
 ok(ov(p1,p2)<.5&&ov(p1,p3)<.5&&ov(p2,p3)<.5,'Mocks 1, 2 and 3 use mostly different questions ('+[ov(p1,p2),ov(p1,p3),ov(p2,p3)].map(x=>Math.round(x*100)+'%').join('/')+')');
 // balance: no objective is starved. A random draw leaves some objectives with fewer questions than their fair share.
 const starved=items=>{let n=0;doms.forEach((d,i)=>{const objs=[...new Set(bank.filter(m=>m.d===d.short).map(m=>m.ob))],fair=Math.floor(alloc[i]/objs.length);objs.forEach(o=>{if(items.filter(m=>m.d===d.short&&m.ob===o).length<fair)n++})});return n};
 let worse=0;for(let i=0;i<20;i++)if(starved(E('shuffle')(bank).slice(0,79))>0)worse++;
 ok(starved(p1)===0&&starved(p2)===0&&starved(p3)===0,'no objective gets less than its fair share in a mock');
 ok(worse>=15,'a random draw starves at least one objective in most tries ('+worse+'/20)');
 // app level: start two fixed mocks through the real screen controls
 const set=(id,v)=>{w.document.getElementById(id).value=v};
 const run=async(mock,n='0')=>{a.examSetup();set('ex-track','Security+');set('ex-n',n);set('ex-mock',String(mock));await a.startExam()};
 a.examSetup();set('ex-track','Security+');set('ex-n','0');set('ex-mock','1');a.examInfo();
 ok(/Fixed mock 1/.test(w.document.getElementById('ex-info').textContent),'setup text explains the fixed mock');
 const names=()=>a.session.steps.map(x=>x.type==='pbq'?'PBQ:'+x.title:x.question);
 await run(1);const first=names();
 ok(a.session.mode==='exam'&&a.session.steps.length===90&&a.session.exam.mock===1,'real-format fixed mock has 90 questions');
 ok(a.session.steps.filter(x=>x.type==='pbq').length===11,'about 12% performance questions (11 of 90)');
 ok(a.session.steps.filter(x=>x.type!=='pbq').every(x=>x.ob&&x.cp),'every multiple-choice question carries its objective');
 ok(!!a.state.mocks['Security+|1|90']&&a.state.mocks['Security+|1|90'].ids.length===79,'the chosen ids are stored with the save');
 a.examFinish(true);
 const res=w.document.getElementById('v-results').innerHTML;
 ok(/By objective/.test(res)&&/touched \d+ of \d+ objectives/.test(res),'results show objective coverage and the weakest objectives');
 const last=a.state.exams[a.state.exams.length-1];ok(last.mock===1&&last.timed===true&&last.n===90,'attempt is recorded as Mock 1, timed, 90 questions');
 await run(1);ok(JSON.stringify(names())===JSON.stringify(first),'re-taking Mock 1 gives the same questions in the same order');
 a.examFinish(true);
 // a stored id that no longer exists in the bank (question removed in a later content update) is replaced; the rest stay
 const sv=a.state.mocks['Security+|1|90'],victim=sv.ids[5],vq=a.mockBank('Security+').find(m=>E('bankId')(m.q)===victim).q;sv.ids[5]='gone-from-bank';
 const realBank=a.mockBank;a.mockBank=t=>realBank.call(a,t).filter(m=>m.q!==vq); // simulate the question being deleted from the content
 await run(1);const again=names();a.mockBank=realBank;
 ok(again.length===90&&!again.includes(vq),'a question that left the bank is replaced and the mock keeps its size');
 ok(first.filter(q=>again.includes(q)).length>=89,'only that question was replaced ('+first.filter(q=>again.includes(q)).length+' of 90 unchanged)');
 ok(!a.state.mocks['Security+|1|90'].ids.includes('gone-from-bank'),'the stored list is updated with the replacement');
 a.examFinish(true);
 await run(2);ok(a.session.exam.mock===2&&names().filter(q=>first.includes(q)).length<45,'Mock 2 is a different set');a.examFinish(true);
 // a random exam still works and also shows the objective breakdown
 await run(0,'20');
 ok(a.session.mode==='exam'&&a.session.steps.length>=15&&a.session.exam.mock===0,'random exam unchanged');a.examFinish(true);
 ok(/By objective/.test(w.document.getElementById('v-results').innerHTML),'random exam results also get the objective breakdown');
 // every core cert builds a full real-format fixed mock, the same each time
 for(const cert of ['CCNA','AWS CCP','Linux+','CISSP','Security+']){
   await a.ensureContent([cert]);const sp=E('EXAM_SPEC')[cert],n1=a.mockPool(cert,sp.n,1),n1b=a.mockPool(cert,sp.n,1),n2=a.mockPool(cert,sp.n,2);
   const nm=r=>r.qs.map(x=>x.type==='pbq'?'P:'+x.title:x.question);
   ok(n1.qs.length===sp.n&&JSON.stringify(nm(n1))===JSON.stringify(nm(n1b))&&JSON.stringify(nm(n1))!==JSON.stringify(nm(n2)),cert+': fixed mock has the real-format '+sp.n+' questions, repeats exactly, and Mock 2 differs');
 }
 // saved-state validation for the new key
 const snap=a.snapshot();
 const v=a.dsValidate({...snap,mocks:{ok:{n:5,ids:['a'],pbq:[]},bad1:{n:'x',ids:[],pbq:[]},bad2:{n:5,ids:[1],pbq:[]},bad3:null,bad4:{n:5,ids:[],pbq:'x'}}});
 ok(Object.keys(v.mocks).join()==='ok','malformed stored mocks are dropped, good ones kept');
 ok(JSON.stringify(a.dsValidate(snap).mocks)===JSON.stringify(snap.mocks),'stored mocks survive a validate round trip');
 console.log(fails?'FAILS '+fails:'ALL PASS');
},2500);
