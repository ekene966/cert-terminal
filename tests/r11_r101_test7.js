const {JSDOM}=require('jsdom');
const fs=require('fs');
const html=fs.readFileSync(''+process.env.CT_SINGLE+'/index.html','utf8');
const errs=[];const FILEC=new Set(JSON.parse(fs.readFileSync(process.env.CT_SINGLE+'/content/manifest.json','utf8')).files.filter(f=>!f.core).map(f=>f.cert));
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.confirm=()=>true;w.scrollTo=()=>{};w.HTMLCanvasElement.prototype.getContext=()=>null;w.addEventListener('error',e=>errs.push('ERR '+e.message));}});
const w=dom.window;
const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)process.exitCode=1};
w.eval(`window.__t={ip2int,int2ip,cidr2mask,subnetQuestion,iosNorm,iosTransition,cmdMatches,portQuestion,offlineDaily,normalizeDaily,incidentToSteps,INCIDENT_OFFLINE,unitsFor,safeLearn,CODE_BANK,INTERVIEW_BANK,TRACK_META,WRITE_BANK,FLASH_BANK,SHORT2CERT,DOMAINS,resLinks,kwFor,httpQuestion,cloudQuestion,phrasalQuestion,vocabQuestion,DRILLS,MCQ_BANK,LAB_BANK,localDate,addDays,dayNum,md}`);
const t=w.__t;
setTimeout(async()=>{
 try{
 ok(t.cidr2mask(27)==='255.255.255.224','cidr2mask /27');
 ok(t.cidr2mask(17)==='255.255.128.0','cidr2mask /17');
 ok(t.iosNorm('conf t')==='configure terminal','conf t');
 ok(t.iosNorm('int g0/1')===t.iosNorm('interface GigabitEthernet0/1'),'int g0/1 == full');
 ok(t.iosNorm('int gi 0/1')===t.iosNorm('interface gigabitethernet0/1'),'iface split token');
 ok(t.iosNorm('copy run start')==='copy running-config startup-config','copy run start');
 ok(t.cmdMatches('cisco','en',{command:'enable'}),'en matches enable');
 ok(!t.cmdMatches('cisco','hostname sw2',{command:'hostname SW1'}),'wrong hostname rejected');
 ok(t.cmdMatches('cisco','hostname sw1',{command:'hostname SW1'}),'hostname case-insens');
 ok(t.cmdMatches('linux','sudo ss -tulnp',{command:'ss -tulnp'}),'linux sudo optional');
 ok(!t.cmdMatches('linux','h',{command:'hostname'}),'no substring fuzz');
 ok(t.iosTransition('user','enable')==='priv'&&t.iosTransition('priv','configure terminal')==='config'&&t.iosTransition('config','interface gigabitethernet0/1')==='config-if'&&t.iosTransition('config-if','exit')==='config','ios transitions');
 // subnet question correctness fuzz
 let bad=0;for(let i=0;i<500;i++){const q=t.subnetQuestion();const m=q.prompt.match(/(\d+\.\d+\.\d+\.\d+)\/(\d+)/);if(!m)continue;const ip=t.ip2int(m[1]),c=+m[2],mask=c?(0xFFFFFFFF<<(32-c))>>>0:0,net=(ip&mask)>>>0,bc=(net|(~mask>>>0))>>>0;
  const exp=/NETWORK/.test(q.prompt)?t.int2ip(net):/BROADCAST/.test(q.prompt)?t.int2ip(bc):/FIRST/.test(q.prompt)?t.int2ip(net+1):/LAST/.test(q.prompt)?t.int2ip(bc-1):null;if(exp&&exp!==q.accept[0])bad++;}
 ok(bad===0,'subnet answers correct x500');
 // port questions well-formed
 let pb=0;for(let i=0;i<300;i++){const q=t.portQuestion();if(new Set(q.options).size!==q.options.length||q.options.length!==4||!q.options[q.correctIndex])pb++;}
 ok(pb===0,'port questions well-formed x300');
 // bank integrity
 let bb=0;t.MCQ_BANK.forEach(m=>{if(m.o.length!==4||m.w.length!==4||m.a<0||m.a>3||m.w[m.a]!=='')bb++;});
 ok(bb===0,'MCQ bank aligned ('+t.MCQ_BANK.length+')');
 // offline daily for every unit
 let ob=0;for(const tr of ['Mixed',...Object.keys(t.TRACK_META)].filter(x=>!FILEC.has(x)))for(const u of t.unitsFor(tr)){const s=t.offlineDaily(u,[]),k=['write','code'].includes(t.TRACK_META[u.cert].kind)?'write':'cli';if(s.length!==6||s[5].type!==k||s.some(x=>!x))ob++;}
 ok(ob===0,'offline daily builds for all units');
 const inc=t.incidentToSteps(t.INCIDENT_OFFLINE);ok(inc.length===5&&inc.every(q=>q.options[q.correctIndex]&&q.credits[q.correctIndex]===1),'incident steps ok');
 // normalizeDaily with AI-shaped payload
 const ai={flashcards:[{front:'a',back:'b'},{front:'c',back:'d'}],mcqs:[1,2,3].map(i=>({question:'q'+i,options:['a','b','c','d'],correctIndex:2,correctExplanation:'x',wrongExplanations:['1','2','','4']})),lab:{scenario:'s',environment:'cisco',startMode:'config',steps:[{command:'hostname X',hint:'h'}],explanation:'e'}};
 const n=t.normalizeDaily(ai,{domain:'Access',cert:'CCNA'});ok(n.length===6&&n[2].options[n[2].correctIndex]==='c','normalizeDaily + shuffle keeps correct');
 ok(t.md('**b** `c`\n- x').includes('<b>b</b>')&&!t.md('<script>').includes('<script>'),'md escapes');

 // v4 extras
 for(const tr of Object.keys(t.TRACK_META)){const us=t.unitsFor(tr);ok(us.length>=4,tr+' has units '+us.length);}
 ok(t.DOMAINS.every(d=>t.TRACK_META[d.cert]),'all domains map to a track');
 // every domain has content in its cert
 const missing=[];t.DOMAINS.forEach(d=>{const n=t.FLASH_BANK.filter(x=>x.d===d.short).length+t.MCQ_BANK.filter(x=>x.d===d.short).length+t.WRITE_BANK.filter(x=>x.d===d.short).length+t.LAB_BANK.filter(x=>x.d===d.short).length;if(!n)missing.push(d.short)});
 console.log('domains with no offline item:',missing.join(',')||'none');
 // each new track has enough offline content for a full session
 for(const tr of Object.keys(t.TRACK_META).filter(x=>!FILEC.has(x))){const cert=tr;const f=t.FLASH_BANK.filter(x=>t.SHORT2CERT[x.d]===cert).length,m=t.MCQ_BANK.filter(x=>t.SHORT2CERT[x.d]===cert).length;ok(f>=2&&m>=3,tr+' bank f='+f+' m='+m);}
 const kinds=t.TRACK_META;let wb=0;t.WRITE_BANK.forEach(x=>{if(!x.prompt||!x.model||!x.rubric||!t.SHORT2CERT[x.d])wb++});ok(wb===0,'write bank ok');
 let lb=0;t.LAB_BANK.forEach(x=>{if(!t.SHORT2CERT[x.d]||!x.steps.length)lb++});ok(lb===0,'lab bank domains valid');
 for(const g of [t.httpQuestion,t.cloudQuestion,t.phrasalQuestion,()=>t.vocabQuestion('fr'),()=>t.vocabQuestion('es')]){let b=0;for(let i=0;i<300;i++){const q=g();if(new Set(q.options).size!==4||!q.options[q.correctIndex]||q.options.some(x=>!x))b++;}ok(b===0,'drill generator well-formed '+g.toString().slice(0,30));}
 const L1=t.resLinks('subnet mask','Security+');ok(L1.length>=4&&L1.every(l=>/^https:\/\//.test(l[2])),'resLinks https');
 for(const c of Object.keys(t.TRACK_META))ok(t.resLinks('x y',c).length>=3,'resLinks '+c);
 const aiw={flashcards:[{front:'a',back:'b',speak:'bonjour'},{front:'c',back:'d'}],mcqs:[1,2,3].map(i=>({question:'q'+i,options:['a','b','c','d'],correctIndex:1,correctExplanation:'x',wrongExplanations:['1','','3','4'],searchTerms:'term'})),writing:{prompt:'p',modelAnswer:'m',rubric:'r'}};
 const nw=t.normalizeDaily(aiw,{domain:'FR-Work',cert:'French Tech'});ok(nw.length===6&&nw[5].type==='write'&&nw[0].lang==='fr-FR','normalizeDaily writing track');

 // v5 extras
 const sl=t.safeLearn(['https://docs.aws.amazon.com/','http://insecure.com/x','javascript:alert(1)','https://www.youtube.com/watch?v=abc','https://youtu.be/abc','https://user:pw@evil.com/','https://github.com/ktbyers/netmiko','https://github.com/ktbyers/netmiko','https://www.youtube.com/@ProfessorMesser']);
 ok(sl.length===2&&sl[0].url==='https://docs.aws.amazon.com/'&&sl[1].url==='https://github.com/ktbyers/netmiko','safeLearn filters unsafe/invented links');
 ok(t.safeLearn('x').length===0&&t.safeLearn([null,{}]).length===0,'safeLearn robust');
 const au=t.unitsFor('Automation');ok(au.length===21&&au[0].domain==='AU-CLI'&&au[7].domain==='AU-PS'&&au[14].domain==='AU-Py','Automation units chronological L1->L2->L3');
 let chrono=0;for(const u of au){const lv=u.domain==='AU-CLI'?1:u.domain==='AU-PS'?2:3;for(let r=0;r<10;r++){const st=t.offlineDaily(u,[]);for(const x of st){const d=x.domain||(x.lab&&x.lab.domain);const l=d==='AU-CLI'?1:d==='AU-PS'?2:d==='AU-Py'?3:9;if(l>lv)chrono++}}}
 ok(chrono===0,'offline Automation never uses later-level content');
 let cb=0;t.CODE_BANK.forEach(x=>{if(!x.ticket||!x.model||!x.rubric||!['bash','cmd','powershell','python'].includes(x.cl))cb++});ok(cb===0,'code bank ok '+t.CODE_BANK.length);
 for(const d of ['AU-CLI','AU-PS','AU-Py'])ok(t.CODE_BANK.filter(x=>x.d===d).length>=2,'code tickets for '+d);
 ok(t.INTERVIEW_BANK.length>=14,'interview bank');
 const awsU=t.unitsFor('AWS CCP'),lxU=t.unitsFor('Linux+'),csU=t.unitsFor('CISSP');ok(awsU.length===19&&lxU.length===29&&csU.length===35,'new cert unit counts '+awsU.length+','+lxU.length+','+csU.length);
 for(const tr of ['AWS CCP','Linux+','CISSP']){const sum=t.DOMAINS.filter(d=>d.cert===tr).reduce((a,d)=>a+d.w,0);ok(sum===100,tr+' weights sum '+sum);}
 const aic={flashcards:[{front:'a',back:'b',learnMore:['https://docs.python.org/3/','https://www.youtube.com/watch?v=zz']},{front:'c',back:'d',learnMore:[]}],mcqs:[1,2,3].map(i=>({question:'q'+i,options:['a','b','c','d'],correctIndex:1,correctExplanation:'x',wrongExplanations:['1','','3','4'],learnMore:['https://github.com/psf/requests']})),writing:{ticket:'#1 test',language:'Python',prompt:'p',modelAnswer:'print(1)',rubric:'r'}};
 const nc=t.normalizeDaily(aic,{domain:'AU-Py',cert:'Automation'});ok(nc[5].code===true&&nc[5].cl==='python'&&nc[0].learn.length===1&&nc[2].learn.length===1,'normalizeDaily code step + learn links');
 }catch(e){ok(false,'unit exception '+e.stack)}
 // UI smoke
 const d=w.document,app=w.eval('app'),click=s=>d.querySelector(s).click();
 try{
  ok(/Start today's session|Resume session|Bonus session/.test(d.getElementById('v-dash').textContent)&&d.getElementById('v-dash').innerHTML.includes('class="today'),'dashboard renders (Today card with its main action)');
  await app.startDaily();
  ok(app.session.active&&app.session.steps.length===6,'daily started offline');
  // flashcards
  for(let i=0;i<2;i++){app.flip();app.rateFlash(i===0);await new Promise(r=>setTimeout(r,300));}
  ok(app.session.step===2,'flash -> mcq');
  for(let i=0;i<3;i++){const st=app.cur();app.answerMCQ(i===1?(st.correctIndex+1)%4:st.correctIndex);app.advance();}
  ok(app.cur().type==='cli','reached cli');
  const L=app.cur().lab;
  for(const s of L.steps){d.getElementById('cli-in').value='';app.cliRun(s.command);}
  ok(app.session.cli.done,'cli completed with correct commands');
  app.advance();
  ok(d.getElementById('v-results').innerHTML.includes('Session_Terminated')&&!d.getElementById('v-results').classList.contains('h'),'results shown');
  ok(app.state.streak===1&&app.state.xp>0&&Object.keys(app.state.sr).length===2,'streak/xp/SR updated (1 flash + 1 mcq missed) xp='+app.state.xp);
  ok(app.state.lastActive===w.eval('localDate()'),'lastActive local date');
  // second daily = bonus
  app.showView('dash');await app.startDaily();ok(app.session.meta.bonus===true,'bonus flag on 2nd session');app.pauseSession();ok(!!app.state.cached,'pause caches');app.resume();ok(app.session.active,'resume works');app.pauseSession();app.state.cached=null;
  // review
  app.state.sr[Object.keys(app.state.sr)[0]].due='2000-01-01';app.startReview();ok(app.session.mode==='review','review starts');
  for(let i=0;i<app.session.steps.length;i++){const st=app.cur();if(st.type==='mcq')app.answerMCQ(st.correctIndex);else{app.flip();app.rateFlash(true);}app.advance();}
  // drills
  app.startSubnet();for(let i=0;i<8;i++){const st=app.cur();d.getElementById('ty-in').value=st.accept[0];app.answerType();app.advance();}
  ok(app.state.subnetCorrect===8&&app.state.drillXp.xp<=200,'subnet gym ok, xp '+app.state.drillXp.xp);
  app.startPorts();for(let i=0;i<10;i++){const st=app.cur();app.answerMCQ(st.correctIndex);app.advance();}
  ok(app.state.drillXp.xp<=200,'drill cap respected '+app.state.drillXp.xp);
  // incident
  await app.startIncident();for(let i=0;i<5;i++){app.answerMCQ(app.cur().correctIndex);app.advance();}
  ok(d.getElementById('v-results').innerHTML.includes('Debrief'),'incident debrief shown');
  // boss lock + unlock
  await app.startBoss();ok(app.session.active===false||app.session.mode!=='boss','boss locked initially');
  app.state.completed=7;await app.startBoss();ok(app.session.mode==='boss'&&app.session.steps.length===10&&app.timer,'boss starts w/ timer');
  app.answerMCQ(-1);ok(app.session.graded===1,'boss timeout handled');app.pauseSession();
  // lab wrong then reveal path
  app.state.cached=null;await app.startDaily();app.session.step=5;app.renderStep();const L2=app.cur().lab;
  for(let i=0;i<3;i++)app.cliRun('zzz bogus');
  ok(app.session.cli.i===1,'3 wrong auto-reveals step');
  app.pauseSession();
 
  // v4 UI: every track daily offline
  app.state.cached=null;
  for(const tr of Object.keys(w.eval('TRACK_META')).filter(x=>!FILEC.has(x))){
    if(app.session&&app.session.active)app.pauseSession();app.state.track=tr;app.state.cached=null;app.state.completed=0;app.state.lastActive='';
    await app.startDaily();const k=w.eval('TRACK_META')[tr].kind;
    ok(app.session.active&&app.session.steps.length===6,tr+' daily starts');
    for(let i=0;i<2;i++){app.flip();ok(d.getElementById('step-area').innerHTML.includes('Learn more'),tr+' flash has Learn more '+app.session.step+app.cur().type+app.session.mode);app.rateFlash(true);await new Promise(r=>setTimeout(r,900));}
    for(let i=0;i<3;i++){const st=app.cur();app.answerMCQ((st.correctIndex+1)%4);ok(d.getElementById('step-area').innerHTML.includes('res-pop'),tr+' mcq wrong shows resources');app.advance();}
    if(k==='write'||k==='code'){ok(app.cur().type==='write'&&!!d.getElementById('wr-in'),tr+' writing step');d.getElementById('wr-in').value='my answer';await app.submitWrite();ok(!d.getElementById('wr-next').classList.contains('h')==false,'next hidden until rate');app.selfRate(true);ok(!d.getElementById('wr-next').classList.contains('h'),tr+' write next shown');app.advance();}
    else{const L=app.cur().lab;for(const s of L.steps)app.cliRun(s.command);app.advance();}
    ok(!d.getElementById('v-results').classList.contains('h'),tr+' finishes');
    app.showView('dash');
    ok(d.getElementById('v-dash').innerHTML.includes('Drill arcade'),tr+' dashboard ok');
  }
  app.state.track='French Tech';app.state.cached=null;await app.startDaily();
  ok(d.getElementById('step-area').innerHTML.length>0,'fr session render');
  app.pauseSession();
  // notebook
  app.state.track='Cloud';app.state.cached=null;await app.startDaily();app.flip();app.saveNote();ok(app.state.notes.length===1,'note saved');
  app.showView('library');ok(d.getElementById('lib-body').innerHTML.includes('My Notebook (1)')&&d.getElementById('lib-body').innerHTML.includes('Learning Resources'),'library shows notebook + hubs');
  app.deleteNote(app.state.notes[0].id);ok(app.state.notes.length===0,'note deleted');
  app.pauseSession();
  // all drills
  for(const dr of w.eval('DRILLS')){app.state.drillXp={date:w.eval('localDate()'),xp:0};await app.startDrill(dr.id);ok(app.session.active&&app.session.steps.length>=Math.min(dr.n,8),dr.id+' drill starts');for(let i=0;i<app.session.steps.length;i++){const st=app.cur();if(st.type==='mcq')app.answerMCQ(st.correctIndex);else{d.getElementById('ty-in').value=st.accept[0];app.answerType();}app.advance();}ok(!d.getElementById('v-results').classList.contains('h'),dr.id+' drill completes');}
  // exam countdown
  app.state.track='Security+';app.state.examDate=w.eval("addDays(localDate(),30)");app.showView('dash');ok(d.getElementById('v-dash').innerHTML.includes('to target'),'exam countdown shows');
  // missed items clickable resources on results
  app.state.examDate='';

  // v5 UI: helpdesk + interview offline
  if(app.session&&app.session.active)app.pauseSession();
  app.state.apiKey='';app.state.drillXp={date:w.eval('localDate()'),xp:0};
  await app.startHelpdesk();ok(app.session.active&&app.session.mode==='helpdesk'&&app.session.steps.length===3&&app.session.steps.every(x=>x.code),'helpdesk offline starts');
  const ta=d.getElementById('wr-in');ok(ta&&ta.classList.contains('codein')&&d.getElementById('step-area').innerHTML.includes('🎫'),'code editor + ticket rendered');
  ta.value='a\n\tb';let prevented=false;app.wrKey({key:'Tab',target:ta,preventDefault(){prevented=true},shiftKey:false});ok(prevented&&ta.value.includes('    '),'Tab inserts spaces in code editor');
  for(let i=0;i<3;i++){d.getElementById('wr-in').value='echo hi\nline two';await app.submitWrite();app.selfRate(true);ok(d.getElementById('wr-fb').innerHTML.includes('REFERENCE SOLUTION'),'offline shows reference solution');app.advance();}
  ok(!d.getElementById('v-results').classList.contains('h'),'helpdesk completes');
  const domBefore=JSON.stringify(app.state.domains);
  await app.startInterview();ok(app.session.mode==='interview'&&app.session.steps.length===5&&app.session.steps.every(x=>x.interview&&x.model.includes('•')),'interview offline starts');
  for(let i=0;i<5;i++){d.getElementById('wr-in').value='My answer';await app.submitWrite();app.selfRate(i%2===0);app.advance();}
  ok(!d.getElementById('v-results').classList.contains('h')&&JSON.stringify(app.state.domains)===domBefore,'interview completes, no mastery stats touched');
  for(const tr of Object.keys(w.eval('TRACK_META'))){app.state.track=tr;await app.startInterview();ok(app.session.steps.length===5,tr+' interview 5 q');app.pauseSession();}
  app.state.track='Mixed';app.showView('dash');ok(d.getElementById('v-dash').innerHTML.includes('Interview Simulator')&&d.getElementById('v-dash').innerHTML.includes('Helpdesk Simulator'),'hub buttons present');
 // library + settings + export
  app.showView('library');ok(d.querySelectorAll('#lib-body details').length>=10,'library built');
  d.getElementById('lib-q').value='ospf';app.libFilter();ok([...d.querySelectorAll('#lib-body details')].some(x=>!x.classList.contains('h')),'library filter');
  app.showView('settings');ok(d.getElementById('cfg-key').value==='','settings fill');
  // streak freeze logic
  app.state.streak=5;app.state.freezes=1;app.state.lastActive=w.eval("addDays(localDate(),-2)");app.streakCheck();ok(app.state.streak===5&&app.state.freezes===0,'freeze protects 1 missed day');
  app.state.lastActive=w.eval("addDays(localDate(),-4)");app.streakCheck();ok(app.state.streak===0,'streak resets when freezes short');
 }catch(e){ok(false,'ui exception '+e.stack)}
 console.log('page errors:',errs.length?errs:'none');
},200);
