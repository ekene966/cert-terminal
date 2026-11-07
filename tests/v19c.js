const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
setTimeout(async()=>{const w=dom.window,a=w.eval('app'),s=a.state;
 const E=w.eval,D=w.document;s.track='Security+';s.examDate='';await a.ensureContent();
 const f=a.content.files.find(x=>x.cert==='Security+'),T=E('localDate')(),old=E('addDays')(T,-40),DS=['Concepts','Threats','Architecture','Operations','Governance'],mk=(pct,d,by)=>({d:d||T,track:'Security+',n:90,pct,secs:5000,timed:true,by:by||DS.reduce((o,d)=>(o[d]=[pct*.18,18],o),{})});
 s.exams=[];s.sample={};s.clog=[];
 let g=a.gateEval('Security+');
 ok(g.verdict==='NOT YET'&&g.checks.length===6&&g.met===0,'no evidence: NOT YET, 0 of 5');
 s.exams=[mk(85),mk(88),mk(90)];
 g=a.gateEval('Security+');ok(g.checks[0].ok&&g.checks[1].ok&&g.checks[2].ok&&g.checks[4].ok&&!g.checks[3].ok&&g.verdict==='ALMOST'&&g.met===4,'strong mocks but no official sample: ALMOST');
 s.sample['Security+']={pct:80,date:T};g=a.gateEval('Security+');ok(g.verdict==='READY'&&g.met===5,'mocks + sample + fresh: READY');
 s.sample['Security+']={pct:70,date:T};ok(a.gateEval('Security+').verdict==='ALMOST','sample below 75%: not ready');
 s.sample['Security+']={pct:90,date:old};ok(a.gateEval('Security+').checks[3].ok===true,'sample 40 days old is still inside the 45-day window');
 s.sample['Security+']={pct:90,date:E('addDays')(T,-50)};ok(a.gateEval('Security+').checks[3].ok===false,'sample older than 45 days: fails');
 s.sample['Security+']={pct:80,date:T};
 s.exams=[mk(85),mk(88),mk(79)];ok(a.gateEval('Security+').checks[1].ok===false&&a.gateEval('Security+').verdict==='ALMOST','one mock under target: fails the score check');
 s.exams=[mk(85),mk(88),mk(90,T,{Threats:[2,18],Concepts:[16,18],Architecture:[16,18],Operations:[16,18],Governance:[16,18]})];
 g=a.gateEval('Security+');ok(g.checks[2].ok===false&&/Threats/.test(g.checks[2].txt),'a weak domain blocks the gate and is named');
 s.exams=[mk(85,old),mk(88,old),mk(90,old)];ok(a.gateEval('Security+').checks[4].ok===false,'mocks older than 14 days: not fresh');
 s.exams=[mk(85),mk(88),{...mk(95),n:20},{...mk(95),secs:99999}];
 ok(a.gateMocks('Security+').length===2,'short or over-time mocks do not count');
 s.exams=[mk(85),mk(88),mk(90)];
 s.clog=[];for(let i=0;i<10;i++)s.clog.push({id:'a'+i,k:'sure',ok:i<5?1:0,cp:'Security+',t:'x'});
 g=a.gateEval('Security+');ok(g.checks[5].ok===false&&g.verdict==='ALMOST','overconfidence blocks READY even with 5 of 5');
 s.clog=[];ok(a.gateEval('Security+').verdict==='READY'&&a.gateEval('Security+').checks[5].ok===null,'no calibration data does not block');
 // v14-57: evidence rules
 s.exams=[mk(85,T,{Threats:[18,18]}),mk(88,T,{Threats:[18,18]}),mk(90,T,{Threats:[18,18]})];g=a.gateEval('Security+');ok(g.checks[2].ok===false&&/Not enough evidence/.test(g.checks[2].txt),'one strong domain cannot satisfy the every-domain check');
 s.exams=[mk(85),mk(88),mk(90)].map((e,i)=>{const by={...e.by};if(i)delete by.Governance;else by.Governance=[1,2];return{...e,by}});g=a.gateEval('Security+');ok(g.checks[2].ok===false&&/Governance/.test(g.checks[2].txt),'undersampled domain (2 questions) blocks the check');
 s.exams=[mk(85),mk(88),mk(90)].map(e=>({...e,by:{...e.by,Governance:[1,0]}}));ok(a.gateEval('Security+').checks[2].ok===false,'domain with zero questions does not pass');
 s.exams=[mk(85),mk(88),mk(90)].map(e=>{const{timed,...r}=e;return r});ok(a.gateMocks('Security+').length===0&&a.gateEval('Security+').verdict==='NOT YET','attempts without timer metadata never qualify');
 s.exams=[mk(85),mk(88),{...mk(90),timed:false}];ok(a.gateMocks('Security+').length===2,'an untimed attempt does not qualify');
 s.exams=[mk(85),mk(88),mk(90)];ok(a.gateEval('Security+').checks[2].ok===true,'full evidence in every domain passes');
 // target
 a.gateSetTarget(95);ok(s.gateTarget===95&&a.gateEval('Security+').checks[1].ok===false,'raising the target to 95 tightens the gate');
 a.gateSetTarget(10);ok(s.gateTarget===95,'out-of-range target rejected');
 s.gateTarget=null;ok(a.gateTarget()===80,'default target 80');
 // sample entry
 a.gateSetSample('Security+','82.4');ok(s.sample['Security+'].pct===82&&s.sample['Security+'].date===T,'sample score saved, rounded, dated');
 a.gateSetSample('Security+','150');ok(s.sample['Security+'].pct===82,'invalid sample score rejected');
 a.gateSetSample('Security+','');ok(!s.sample['Security+'],'blank clears the sample score');
 // other certs unaffected
 ok(a.gateEval('CCNA').verdict==='NOT YET','other certs have separate evidence');
 a.showView('cov');ok(/Readiness gate/.test(D.getElementById('v-cov').innerHTML)&&/official sample test/i.test(D.getElementById('v-cov').innerHTML),'coverage shows the gate');
 a.cramOpen(f.id);ok(/Readiness gate: /.test(D.getElementById('cram').textContent),'last-48h pack shows the verdict');a.cramClose();
 console.log(fails?'FAILS '+fails:'ALL PASS');
},1500);
