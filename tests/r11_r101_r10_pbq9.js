const {JSDOM}=require('jsdom');
const html=require('fs').readFileSync(''+process.env.CT_SINGLE+'/index.html','utf8');
const errs=[];
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.HTMLCanvasElement.prototype.getContext=()=>null;w.confirm=()=>true;w.alert=()=>{};w.addEventListener('error',e=>errs.push(e.message));
 w.fetch=async()=>{throw new Error('no network in this test')}}});
const w=dom.window;let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
const G=n=>w.eval(n);
setTimeout(async()=>{try{
 const app=G('app'),d=w.document,s=app.state;
 const subnetInfo=G('subnetInfo'),genSubnet=G('genSubnet'),pbqScore=G('pbqScore'),fwEval=G('fwEval'),mkPbq=G('mkPbq'),pbqInit=G('pbqInit'),validatePbq=G('validatePbq'),PBQ_BANK=G('PBQ_BANK'),DOMAINS=G('DOMAINS');
 // ---- subnet math
 let i=subnetInfo('192.168.10.77',26);
 ok(i.network==='192.168.10.64'&&i.broadcast==='192.168.10.127'&&i.first==='192.168.10.65'&&i.last==='192.168.10.126'&&i.mask==='255.255.255.192'&&i.wildcard==='0.0.0.63'&&i.hosts==='62','192.168.10.77/26');
 i=subnetInfo('172.16.5.130',20);ok(i.network==='172.16.0.0'&&i.broadcast==='172.16.15.255'&&i.hosts==='4094'&&i.mask==='255.255.240.0','172.16.5.130/20');
 i=subnetInfo('10.1.1.1',30);ok(i.network==='10.1.1.0'&&i.broadcast==='10.1.1.3'&&i.first==='10.1.1.1'&&i.last==='10.1.1.2'&&i.hosts==='2','/30');
 i=subnetInfo('10.0.0.0',8);ok(i.mask==='255.0.0.0'&&i.hosts==='16777214'&&i.broadcast==='10.255.255.255','/8');
 i=subnetInfo('192.168.1.1',31);ok(i.hosts==='2'&&i.first==='192.168.1.0','/31 point-to-point');
 ok(subnetInfo('300.1.1.1',24)===null&&subnetInfo('1.1.1.1',40)===null,'bad input rejected');
 // seeded generator
 let seed=7;const rng=()=>{seed=(seed*1664525+1013904223)%4294967296;return seed/4294967296};
 let allOk=true,fieldsOk=true,wrongOk=true;
 for(let n=0;n<300;n++){const e=genSubnet(rng),q=mkPbq(e),inf=subnetInfo(e.ip,e.prefix);
  if(!(e.prefix>=20&&e.prefix<=30&&e.fields.includes('network')&&e.fields.length===4))fieldsOk=false;
  const v={};e.fields.forEach(f=>v[f]=inf[f]);if(pbqScore(q,v).score!==1)allOk=false;
  const bad={...v,network:'1.2.3.4'};if(pbqScore(q,bad).score>=1)wrongOk=false;
  // host really inside its network
  const a=G('ipToInt')(e.ip),nn=G('ipToInt')(inf.network),bb=G('ipToInt')(inf.broadcast);if(!(a>=nn&&a<=bb))allOk=false}
 ok(allOk&&fieldsOk&&wrongOk,'300 generated subnet questions: answer key consistent, wrong answers rejected');
 const sq=mkPbq(genSubnet());let sc=pbqScore(sq,{});ok(sc.score===0,'blank subnet answers score 0');
 const sinfo=subnetInfo(sq.ip,sq.prefix),half={};sq.fields.slice(0,2).forEach(f=>half[f]=sinfo[f]);sc=pbqScore(sq,half);ok(Math.abs(sc.score-.5)<1e-9,'partial credit 2 of 4 = 50%');
 const hq=mkPbq({kind:'subnet',domain:'Fundamentals',title:'t',ip:'10.0.0.0',prefix:16,fields:['hosts','mask']});ok(pbqScore(hq,{hosts:'65,534',mask:'255.255.0.0'}).score===1,'hosts accepts thousands separator');
 // ---- bank sanity
 const titles=new Set();let bankOk=true;const why=[];
 PBQ_BANK.forEach(e=>{try{validatePbq(e)}catch(x){bankOk=false;why.push(e.title+': '+x.message)}if(titles.has(e.title)){bankOk=false;why.push('dup '+e.title)}titles.add(e.title);if(!DOMAINS.some(z=>z.short===e.domain)){bankOk=false;why.push('domain '+e.domain)}});
 ok(bankOk,'all '+PBQ_BANK.length+' built-in PBQs validate'+(why.length?': '+why.join('; '):''));
 // perfect solutions for each bank entry (shuffled instance)
 let perfect=true,imperfect=true;
 PBQ_BANK.forEach(e=>{for(let r=0;r<10;r++){const q=mkPbq(e);let v;
   if(q.kind==='match')v=q.answer.slice();
   else if(q.kind==='order')v=q.items.map((_,k)=>k);
   else v=q.packets.filter(p=>p.expect==='allow').map(p=>({act:'allow',src:p.src,dst:p.dst,proto:p.proto,port:p.proto==='icmp'?'any':p.port}));
   if(pbqScore(q,v).score!==1){perfect=false;why.push('perfect fails '+e.title)}
   const init=pbqInit(q).v;if(q.kind==='order'&&init.every((x,k)=>x===k)){imperfect=false}
   if(q.kind==='fw'){if(pbqScore(q,[]).score>=1)imperfect=false;if(pbqScore(q,[{act:'allow',src:'any',dst:'any',proto:'any',port:'any'}]).score>=1)imperfect=false}
   if(q.kind==='match'){const wrong=q.answer.map(a=>(a+1)%q.choices.length);if(pbqScore(q,wrong).score>=1)imperfect=false}
  }});
 ok(perfect,'every built-in PBQ is solvable (match/order/firewall, shuffled)'+(perfect?'':why.join(';')));
 ok(imperfect,'wrong/empty/allow-all/unshuffled-order answers never reach full marks');
 // match: shuffling keeps mapping, choices unique
 const mq=mkPbq(PBQ_BANK.find(e=>e.title==='Name the attack'));ok(mq.items.every((it,k)=>mq.choices[mq.answer[k]]===PBQ_BANK[0].choices[PBQ_BANK[0].answer[k]]),'match shuffle preserves the answer key');
 // ACL ordering
 const acl=mkPbq(PBQ_BANK.find(e=>e.title.startsWith('ACL order')));
 const R=(act,src,dst,proto,port)=>({act,src,dst,proto,port});
 ok(pbqScore(acl,[R('deny','Guest PC','Web server','tcp','443'),R('allow','any','Web server','tcp','443')]).score===1,'ACL: specific deny before broad permit passes');
 ok(pbqScore(acl,[R('allow','any','Web server','tcp','443'),R('deny','Guest PC','Web server','tcp','443')]).score<1,'ACL: reversed order fails (first match wins)');
 // order partial credit
 const oq=mkPbq(PBQ_BANK.find(e=>e.title==='DHCP: the four steps'));
 ok(pbqScore(oq,[0,1,3,2]).score===.5&&pbqScore(oq,[0,1,2,3]).score===1&&pbqScore(oq,[3,2,1,0]).score===0,'order: partial credit by position');
 // validatePbq rejections
 const thr=(f)=>{try{f();return false}catch(e){return e.message}};
 ok(/solvable/.test(thr(()=>validatePbq({kind:'fw',domain:'Architecture',title:'x',nodes:['A','B'],ports:['80'],packets:[{src:'A',dst:'B',proto:'tcp',port:'80',expect:'allow'},{src:'A',dst:'B',proto:'tcp',port:'80',expect:'deny'},{src:'B',dst:'A',proto:'tcp',port:'80',expect:'deny'}]}))),'unsolvable (contradictory) firewall question rejected');
 ok(/answer/.test(thr(()=>validatePbq({kind:'match',domain:'X',title:'t',items:['a','b'],choices:['1','2'],answer:[0,5]}))),'match with bad answer index rejected');
 ok(/unknown kind/.test(thr(()=>validatePbq({kind:'draw',domain:'X',title:'t'}))),'unknown kind rejected');

 // ---- packs
 const packParse=G('packParse'),packExample=G('packExample');
 const ex=packParse(JSON.stringify(packExample()),'example-pack.json');
 ok(ex.mcq.length===1&&ex.pbq.length===2&&ex.errors.length===0,'example pack parses: '+JSON.stringify(ex.errors));
 const json={name:'T',reviewed:true,track:'Security+',questions:[
  {type:'mcq',domain:'Threats',question:'Which attack redirects users to a fake site via DNS tampering?',options:['Pharming','Smishing','Vishing','Whaling'],correctIndex:0,explanation:'Pharming tampers with name resolution.'},
  {type:'mcq',domain:'Threats',question:'Which attack redirects users to a fake site via DNS tampering?',options:['Pharming','Smishing','Vishing','Whaling'],correctIndex:0,explanation:'dup in same file'},
  {type:'mcq',domain:'Nonsense',question:'A question with a domain that does not exist at all?',options:['a','b','c','d'],correctIndex:0,explanation:'x'},
  {type:'mcq',domain:'Threats',question:'Only three options are provided in this question?',options:['a','b','c'],correctIndex:0,explanation:'x'},
  {type:'mcq',domain:'Threats',question:'The correct index is out of range for this question?',options:['a1','b1','c1','d1'],correctIndex:7,explanation:'x'},
  {type:'mcq',domain:'Threats',question:'There is no explanation provided for this question?',options:['a2','b2','c2','d2'],correctIndex:1},
  {type:'mcq',domain:'Concepts',question:'A firewall rule that blocks inbound Telnet is best classified as which control category?',options:['Managerial','Operational','Technical','Physical'],correct:'C',explanation:'dup of built-in bank'},
  {type:'mcq',domain:'Threats',question:'Letter answers are accepted for the correct field?',options:['no','yes','maybe','never'],correct:'b',explanation:'Letters map to indexes.'},
  {type:'mcq',domain:'Threats',question:'Duplicate options are rejected by the importer?',options:['same','Same','x1','y1'],correctIndex:0,explanation:'x'},
  'junk'
 ]};
 const jp=packParse(JSON.stringify(json),'t.json');
 ok(jp.mcq.length===2&&jp.errors.length===8,'JSON pack: 2 accepted, 8 rejected ('+jp.mcq.length+'/'+jp.errors.length+')');
 const reasons=jp.errors.map(e=>e.msg).join(' | ');
 ok(/duplicate/.test(reasons)&&/unknown domain/.test(reasons)&&/exactly 4/.test(reasons)&&/A, B, C or D/.test(reasons)&&/explanation is required/.test(reasons)&&/different/.test(reasons),'rejection reasons are specific: '+reasons.slice(0,160));
 ok(jp.mcq[1].a===1,'letter answer b -> index 1');
 // CSV
 const csv='track,domain,question,a,b,c,d,correct,explanation\r\nSecurity+,Threats,"Which one, if any, is a ""vishing"" attack?","SMS phishing","Phone call phishing","DNS tampering","Exec phishing",B,"Vishing = voice.\nSecond line, with comma."\nCCNA,Fundamentals,What is the well-known port for SSH on TCP?,21,22,23,25,2,SSH uses TCP 22.\n,Threats,missing cols are ok here? yes but blank answer,a,b,c,d,,x\n';
 const cp=packParse(csv,'q.csv');
 ok(cp.mcq.length===2&&cp.mcq[0].q.includes('"vishing"')&&cp.mcq[0].a===1&&cp.mcq[0].why.includes('\n')&&cp.mcq[1].a===1&&cp.errors.length===1,'CSV: quotes, commas, newlines, numeric answers; bad row rejected ('+cp.mcq.length+'/'+cp.errors.length+')');
 ok(/missing column/.test(thr(()=>packParse('domain,question\nThreats,Hi there everyone','x.csv'))),'CSV without required columns -> clear error');
 ok(/invalid JSON/.test(thr(()=>packParse('{bad','x.json'))),'invalid JSON -> clear error');
 // install + bank effect + remove
 const before=G('MCQ_BANK').length;
 const id=app.commitPack(jp);
 ok(G('MCQ_BANK').length===before+2&&s.packs.length===1&&G('MCQ_BANK').filter(m=>m.pack===id).length===2,'commitPack adds questions to the offline bank');
 app.rebuildPacks();app.rebuildPacks();ok(G('MCQ_BANK').length===before+2,'rebuildPacks is idempotent (no duplicates)');
 // second import of same content is all duplicates
 const again=packParse(JSON.stringify(json),'t.json');ok(again.mcq.length===0,'re-importing the same pack adds nothing');
 const ex2=app.commitPack(packParse(JSON.stringify(packExample()),'example-pack.json'));
 ok(G('pbqPoolFor')('Security+',G('pbqAllExtra')()).some(e=>e.title==='CIA triad')&&G('pbqPoolFor')('Security+',G('pbqAllExtra')()).some(e=>e.title==='Patch rollout'),'imported PBQs join the Security+ pool');
 const steps=G('offlineDaily')({cert:'Security+',domain:'Threats',sub:'x',id:'S2-0',title:'Threats',domainTitle:'Threats'},[]);
 ok(!!steps,'offline daily still builds with packs installed');
 // exam with packs
 s.track='Security+';s.apiKey='';app.examSetup();
 d.getElementById('ex-track').value='Security+';d.getElementById('ex-n').value='20';
 await app.startExam();
 let S=app.session;
 const pb=S.steps.filter(x=>x.type==='pbq');
 ok(S.mode==='exam'&&pb.length===2&&S.steps[0].type==='pbq'&&S.steps[1].type==='pbq','exam of 20 has 2 PBQs first ('+S.steps.length+' questions)');
 ok(d.getElementById('step-area').innerHTML.includes('performance')||d.getElementById('step-area').innerHTML.includes(S.steps[0].title),'PBQ renders inside the exam');
 // answer first PBQ perfectly via the UI methods, leave second blank
 const solve=(q,ctxFn)=>{
   if(q.kind==='match')q.answer.forEach((a,k)=>app.pbqPick(k,a));
   else if(q.kind==='order'){q.items.forEach((_,pos)=>{const st=app.pbqCtx().st;const at=st.v.indexOf(pos);for(let g=at;g>pos;g--)app.pbqMove(g,-1)})}
   else if(q.kind==='fw'){q.packets.filter(p=>p.expect==='allow').forEach((p,k)=>{app.pbqAddRule();app.pbqRule(k,'src',p.src);app.pbqRule(k,'dst',p.dst);app.pbqRule(k,'proto',p.proto);app.pbqRule(k,'port',p.proto==='icmp'?'any':p.port)})}
 };
 solve(S.steps[0],0);
 const st0=S.exam.ans[0];ok(st0&&st0.t===true,'touching a PBQ marks it answered');
 ok(pbqScore(S.steps[0],st0.v).score===1,'UI methods produce a fully correct answer ('+S.steps[0].kind+')');
 app.examGo(1);ok(d.getElementById('step-area').innerHTML.length>200,'navigate to second PBQ');
 // keyboard on PBQ must not throw
 app.examKey({key:'1',preventDefault(){}});app.examKey({key:'f',preventDefault(){}});app.examFlag();
 // answer an MCQ right and one wrong
 const mi=S.steps.findIndex(x=>x.type==='mcq');app.examGo(mi);[].concat(S.steps[mi].correctIndexes||S.steps[mi].correctIndex).forEach(k=>app.examAnswer(k)); // a choose-TWO item needs every correct option
 const mj=S.steps.findIndex((x,k)=>x.type==='mcq'&&k!==mi);app.examGo(mj);app.examAnswer(S.steps[mj].correctIndexes?[...S.steps[mj].options.keys()].find(i=>!S.steps[mj].correctIndexes.includes(i)):(S.steps[mj].correctIndex+1)%4);
 app.examFinish(true);
 const ex_=s.exams.at(-1),rh=d.getElementById('v-results').innerHTML;
 ok(ex_&&rh.includes('Exam_Complete'),'exam finishes and stores result ('+(ex_&&ex_.pct)+'%)');
 const expected=Math.round(100*((1)+(S.steps[1].kind?0:0)+1)/S.steps.length);
 ok(Math.abs(ex_.pct-expected)<=1,'score = 1 PBQ solved + 1 MCQ right of '+S.steps.length+' -> '+expected+'% (got '+ex_.pct+'%)');
 ok(rh.includes('[Performance]')&&rh.includes('not attempted'),'review lists the unattempted PBQ');
 ok(Object.values(ex_.by).every(([c,t])=>Number.isFinite(c)&&t>0),'by-domain totals are numeric');
 // ---- PBQ Lab
 s.track='CCNA';app.startPbqLab();S=app.session;
 ok(S.mode==='pbq'&&S.steps.length>=4&&S.steps.every(x=>x.type==='pbq'),'PBQ Lab starts with '+S.steps.length+' CCNA tasks');
 ok(S.steps.some(x=>x.kind==='subnet'),'CCNA lab includes generated subnet tasks');
 const xp0=s.xp;let n=S.steps.length;
 for(let k=0;k<n;k++){
   const q=app.cur();
   if(k%2===0){ // solve
     if(q.kind==='subnet'){const inf=subnetInfo(q.ip,q.prefix);q.fields.forEach(f=>app.pbqField(f,inf[f]))}else solve(q);
   }
   app.pbqCheck();
   const fb=d.getElementById('pbq-fb').innerHTML;
   if(k%2===0&&!fb.includes('Correct'))ok(false,'solved task '+k+' shows Correct ('+q.title+')');
   if(k%2===1&&fb.includes('Correct')&&!fb.includes('Score'))ok(false,'unsolved task '+k+' should not be Correct');
   app.pbqCheck(); // double-check must not double count
   app.advance();
 }
 ok(d.getElementById('v-results').innerHTML.includes('Session_Terminated'),'lab finishes to results');
 const gain=s.xp-xp0;ok(gain>0&&gain<=200,'lab XP positive and drill-capped ('+gain+')');
 ok(S.graded===n,'each task graded exactly once ('+S.graded+'/'+n+')');
 // non-cert track
 s.track='English Tech';const sess=app.session;app.startPbqLab();ok(app.session===sess||app.session.mode!=='pbq','language track: lab does not start (toast)');

 // ---- every bank PBQ solved purely through the UI handlers in lab mode
 {const all=PBQ_BANK.map(mkPbq);app.startRun({mode:'pbq',steps:all,label:'t'});let bad=[];
  for(let k=0;k<all.length;k++){const q=app.cur();
    if(q.kind==='match')q.answer.forEach((a,j)=>app.pbqPick(j,a));
    else if(q.kind==='order'){q.items.forEach((_,pos)=>{const st=app.pbqCtx().st;const at=st.v.indexOf(pos);for(let g=at;g>pos;g--)app.pbqMove(g,-1)})}
    else{q.packets.filter(p=>p.expect==='allow').forEach((p,j)=>{app.pbqAddRule();app.pbqRule(j,'src',p.src);app.pbqRule(j,'dst',p.dst);app.pbqRule(j,'proto',p.proto);app.pbqRule(j,'port',p.proto==='icmp'?'any':p.port)});
      if(q.kind==='fw'){/* add/delete/move controls */ app.pbqAddRule();app.pbqDelRule(app.pbqCtx().st.v.length-1)}}
    app.pbqCheck();if(!d.getElementById('pbq-fb').innerHTML.includes('Correct'))bad.push(q.title);app.advance()}
  ok(bad.length===0,'all '+all.length+' bank PBQs fully solvable through the UI handlers'+(bad.length?': '+bad.join(', '):''));
  ok(app.session.correct===all.length||d.getElementById('v-results').innerHTML.includes('100%'),'lab scores 100% when everything is solved');}
 // settings UI renders pack list
 s.track='Mixed';app.fillSettings();ok(d.getElementById('pack-list').innerHTML.includes('Example pack')&&d.getElementById('pack-list').innerHTML.includes('T'),'settings lists installed packs');
 app.removePack(id);ok(G('MCQ_BANK').every(m=>m.pack!==id)&&s.packs.length===1,'remove pack deletes its questions');
 app.removePack(ex2);ok(s.packs.length===0&&s.packQ.pbq.length===0,'all packs removed');
 // export keeps no keys but keeps packs
 // hub button
 app.showView('dash');app.updateAll();ok(d.getElementById('v-dash').innerHTML.includes('PBQ Lab'),'hub has PBQ Lab button');
 ok(errs.length===0,'no page errors'+(errs.length?': '+errs.join(';'):''));
 console.log(fails?'PBQ9 FAILS '+fails:'PBQ9 OK');
}catch(x){console.log('FAIL exception',x.stack)}process.exit(0)},600);
