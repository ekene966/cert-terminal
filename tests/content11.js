const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';
const html=fs.readFileSync(B+'index.html','utf8');
function mk(proto,over){return new Promise(res=>{
 const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:proto+'//localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
  w.fetch=async(u,o)=>{const p=String(u);const f=over&&over[p]!==undefined?over[p]:null;
   if(f==='404')return{ok:false,status:404,json:async()=>({})};
   if(f)return{ok:true,status:200,json:async()=>JSON.parse(f)};
   const path=B+p.replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};
   return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
 setTimeout(()=>res(dom.window),600)})}
const NCERT=JSON.parse(fs.readFileSync(B+'content/manifest.json','utf8')).files.length;let fails=0;const MAN=JSON.parse(fs.readFileSync(B+'content/manifest.json','utf8')).files;const SECN=MAN.find(f=>f.cert==='Security+').q;const SECV8=JSON.parse(fs.readFileSync(B+'content/security-plus.json','utf8')).questions.filter(q=>q.exams&&q.exams.length).length;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
(async()=>{
 // 1 normal load (V8 default)
 let w=await mk('http:'),app=w.eval('app'),s=app.state;
 const sec=()=>w.eval("MCQ_BANK.filter(m=>m.cp==='security-plus')");
 ok(app.content.loaded&&app.content.avail.length===NCERT&&app.content.files.length===2&&app.content.files.map(f=>f.cert).sort().join()==='CCNA,Security+','manifest lists all certs; the default track (Mixed = Security+ & CCNA) downloads only those two');
 await app.setTrack('CISSP');await new Promise(r=>setTimeout(r,200));
 ok(app.content.files.length===3&&app.content.files.some(f=>f.cert==='CISSP'),'switching track downloads that cert');
 s.myCerts=['Security+','CCNA','AWS CCP','Linux+','CISSP'];await app.ensureContent();
 ok(app.content.files.length===5,'selecting all certs loads all five files');
 ok(s.secVer==='V8'&&sec().length===SECN,'V8 default: '+SECN+' content questions in the bank ('+sec().length+')');
 ok(w.eval("DOMAINS.find(d=>d.id==='S4').w")===27&&w.eval("DOMAINS.find(d=>d.id==='S5').w")===14,'V8 domain weights applied (27/14)');
 ok(/SY0-801/.test(w.eval("CERT_FULL['Security+']")),'cert name is SY0-801');
 ok(sec().every(m=>m.ob&&/^\d\.\d$/.test(m.ob)),'every content question kept its objective id');
 ok(sec().some(m=>m.rf&&m.rf.startsWith('https://')),'official reference links kept');
 // AI prompt uses the active code
 ok(w.eval('secCode()')==='SY0-801','secCode() is SY0-801');
 // 2 switch to V7
 app.setSecVer('V7');
 ok(sec().length===SECN-SECV8,'V7: V8-only AI questions excluded ('+sec().length+')');
 ok(w.eval("DOMAINS.find(d=>d.id==='S5').w")===20&&/SY0-701/.test(w.eval("CERT_FULL['Security+']"))&&w.eval('secCode()')==='SY0-701','V7 weights and name applied');
 app.renderCov();let t=w.document.getElementById('v-cov').textContent;
 ok(/SY0-701/.test(t)||/V7/.test(t),'coverage shows V7 label');
 ok(/domain totals only/.test(t),'V7 has no objective list: says domain totals only (honest)');
 app.setSecVer('V8');
 // 3 coverage dashboard
 app.renderCov();t=w.document.getElementById('v-cov').textContent;
 ok(/Security\+ V8 \(SY0-801\)/.test(t)&&/objectives checked 2026-10-25/.test(t),'coverage names exam version and date checked');
 ok(/AI-written, fact-checked by AI, not expert-reviewed/.test(t),'honest review label shown');
 const trim=JSON.parse(fs.readFileSync(B+'content/security-plus.json','utf8'));trim.questions=trim.questions.filter(q=>q.objective!=='2.6'&&q.objective!=='5.6');
 const w3=await mk('http:',{'content/security-plus.json':JSON.stringify(trim)});w3.eval('app').renderCov();const t3=w3.document.getElementById('v-cov').textContent;
 ok(/no questions yet/.test(t3)&&!/no questions yet/.test(t),'gaps are visible only when objectives lack questions');
 const cardVals=()=>{const c=[...w.document.querySelectorAll('#v-cov .cert-card')].find(x=>x.querySelector('h2')&&x.querySelector('h2').textContent==='Security+');return c?[...c.querySelectorAll('.cc-stats b')].map(b=>b.textContent):[]};
 ok(JSON.stringify(cardVals())===JSON.stringify([String(SECN),'0','--']),'starts at '+SECN+' questions, 0 seen: '+cardVals());
 // 4 stats
 const q0=sec()[0],q1=sec()[1];
 app.recQ(q0.q,1);app.recQ(q0.q,0);app.recQ(q1.q,1);app.recQ('some AI generated question not in the bank',1);
 ok(Object.keys(s.qs).length===2&&s.qs[w.eval('bankId')(q0.q)].n===2,'answers recorded per bank question only (AI one ignored)');
 app.renderCov();t=w.document.getElementById('v-cov').textContent;
 ok(JSON.stringify(cardVals())===JSON.stringify([String(SECN),'2','67%']),'coverage shows seen and accuracy (2 of 3 credit): '+cardVals());
 // 5 real exam flow records stats
 s.track='Security+';s.apiKey='';s.hidden=w.eval('PBQ_BANK.map(p=>bankId(p.title))');
 app.examSetup();w.document.getElementById('ex-n').value='20';await app.startExam();
 const st=app.session.steps,n0=Object.keys(s.qs).length;
 st.forEach((q,i)=>{app.session.exam.ans[i]=q.correctIndex});app.examFinish(true);
 const fromContent=st.filter(q=>app.objIdx.has(w.eval('bankId')(q.question))).length;
 ok(Object.keys(s.qs).length>=n0&&Object.values(s.qs).every(r=>r.c<=r.n),'exam finish updates stats consistently (content questions in exam: '+fromContent+')');
 // 6 save + reload keeps stats
 const saved=JSON.parse(w.localStorage.getItem('certTerminalState'));ok(saved&&saved.qs&&Object.keys(saved.qs).length>=2&&saved.secVer==='V8','stats and version persisted');
 // 7 settings control
 app.fillSettings();ok(w.document.getElementById('cfg-secver').value==='V8','settings selector reflects version');
 // 8 import of a user pack with objective/ref fields; bad ref dropped
 const pk=JSON.stringify({name:'t',track:'Security+',questions:[{type:'mcq',domain:'Threats',objective:'2.5',ref:'javascript:alert(1)',question:'Which attack replays captured valid credentials to a service?',options:['Replay attack','Smurf','Bluejacking','Cross-site scripting'],correctIndex:0,explanation:'A replay re-sends captured valid data.',wrong:['','x','y','z']}]});
 const p=w.eval('packParse')(pk,'t',[]);ok(p.mcq.length===1&&p.mcq[0].ob==='2.5'&&!p.mcq[0].rf,'pack importer keeps objective, drops non-https ref');
 // 9 failure modes
 let w2=await mk('file:');ok(w2.eval('app').content.files.length===0&&/Opened as a file/.test(w2.eval('app').content.msg),'file:// shows an explanation, app still works');
 w2.eval('app').renderCov();ok(/Opened as a file/.test(w2.document.getElementById('v-cov').textContent),'coverage page explains it');
 w2=await mk('http:',{'content/manifest.json':'404'});ok(/not loaded/.test(w2.eval('app').content.msg)&&w2.eval("MCQ_BANK.length")>0,'missing manifest: message, built-in bank intact');
 w2=await mk('http:',{'content/security-plus.json':'{"format":"nope"}'});w2.eval("app.state.myCerts=['Security+','CCNA','AWS CCP','Linux+','CISSP']");await w2.eval('app.ensureContent()');ok(w2.eval('app').content.files.length===4&&w2.eval('app').content.errs.length===1,'bad content file rejected');
 const good=JSON.parse(fs.readFileSync(B+'content/security-plus.json','utf8'));good.questions=good.questions.concat(good.questions[0]);good.questions.push({type:'mcq',domain:'Nope',question:'Bad domain question here?',options:['a','b','c','d'],correctIndex:0,explanation:'x'});
 w2=await mk('http:',{'content/security-plus.json':JSON.stringify(good)});ok(w2.eval("MCQ_BANK.filter(m=>m.cp==='security-plus')").length===SECN&&w2.eval('app').content.errs.length===2,'duplicates and invalid rows rejected, others kept');
 w2=await mk('http:',{'content/manifest.json':JSON.stringify({files:['../../etc/passwd','x/y.json','ok.json']})});ok(w2.eval('app').content.files.length===0,'manifest path traversal names ignored');
 // 10 nav
 ok(!!w.document.querySelector('#nav button[data-v="cov"]'),'COVERAGE tab exists');
 app.showView('cov');ok(!w.document.getElementById('v-cov').classList.contains('h'),'coverage view opens');
 console.log(fails?'FAILURES: '+fails:'ALL PASS');process.exit(fails?1:0);
})();
