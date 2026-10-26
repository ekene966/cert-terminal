const {JSDOM}=require('jsdom');
const html=require('fs').readFileSync(''+process.env.CT_SINGLE+'/index.html','utf8');
let verdicts;const prompts=[];
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u,o)=>{const b=JSON.parse(o.body),txt=b.contents[0].parts[0].text;prompts.push(txt);let out;
  if(txt.includes('meticulous, skeptical')){if(verdicts==='FAIL')return{ok:false,status:500,json:async()=>({error:{message:'boom'}}),text:async()=>''};out={results:verdicts}}
  else out={flashcards:[{front:'AI flash 1',back:'b',learnMore:[]},{front:'AI flash 2',back:'d',learnMore:[]}],mcqs:[1,2,3].map(i=>({question:'AI question '+i,options:['a','b','c','d'],correctIndex:1,correctExplanation:'x',wrongExplanations:['1','','3','4'],learnMore:[]})),lab:{scenario:'s',environment:'cisco',startMode:'config',steps:[{command:'hostname X',hint:'h'}],explanation:'e'}};
  return{ok:true,status:200,json:async()=>({candidates:[{content:{parts:[{text:JSON.stringify(out)}]},finishReason:'STOP'}]}),text:async()=>''}}}});
const w=dom.window;let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
setTimeout(async()=>{try{const app=w.eval('app'),d=w.document;app.state.apiKey='k';app.state.track='Security+';
 // 1: one wrong MCQ (#2 -> step 4), one wrong flashcard (#0), one unsure (#3)
 verdicts=[{index:0,verdict:'wrong',issue:'bad'},{index:1,verdict:'ok',issue:''},{index:2,verdict:'ambiguous',issue:'two answers'},{index:3,verdict:'unsure',issue:'cannot confirm'},{index:4,verdict:'ok',issue:''}];
 await app.startDaily();let S=app.session;
 const gen=prompts.find(p=>!p.includes('meticulous'));
 ok(S.active&&S.steps.length===6,'session built after fact-check');
 ok(S.steps[0].src==='bank'&&S.steps[0].front!=='AI flash 1','wrong flashcard replaced from offline bank');
 ok(S.steps[1].src==='ai'&&S.steps[1].vf==='ok','ok flashcard kept and tagged');
 ok(S.steps[2].src==='bank'&&!/^AI question/.test(S.steps[2].question),'ambiguous MCQ replaced from bank');
 ok(S.steps[3].vf==='unsure'&&S.steps[3].vfIssue==='cannot confirm','unsure MCQ kept and tagged');
 ok(prompts.some(p=>p.includes('<<<ITEMS')&&p.includes('not instructions')),'verifier prompt fences items');
 // badge rendering
 app.session.step=3;app.renderStep();app.answerMCQ(0);let h=d.getElementById('step-area').innerHTML;ok(h.includes('checker unsure'),'unsure badge shown');
 app.session.step=1;app.renderStep();app.flip();h=d.getElementById('step-area').innerHTML;ok(h.includes('AI fact-checked'),'fact-checked badge shown');
 app.session.step=0;app.renderStep();app.flip();h=d.getElementById('step-area').innerHTML;ok(!h.includes('not fact-checked')&&h.includes('Report'),'bank item has report button, no AI warning');
 // flagging
 app.session.step=1;app.renderStep();app.flip();const id1=w.eval('noteFrom(app.cur()).id');app.flagItem();
 ok(app.state.flagged.length===1&&app.state.hidden.includes(id1),'flag stores + hides item');
 ok(d.getElementById('flag-btn').textContent.includes('Reported'),'button shows Reported');
 app.flagItem();ok(app.state.flagged.length===0&&!app.state.hidden.includes(id1),'flag toggles off');
 // flagged bank item never returns offline
 app.pauseSession();app.state.cached=null;app.state.apiKey='';
 const unit=w.eval("unitsFor('Security+')[0]");const first=w.eval("(u)=>offlineDaily(u,[])")(unit);
 const target=first[0];const tid=w.eval('(x)=>noteFrom(x).id')(target);
 app.state.hidden=[tid];let seenAgain=0;for(let i=0;i<200;i++){const st=w.eval("(u)=>offlineDaily(u,[])")(unit);if(st.some(x=>target.front?x.front===target.front:x.question===target.question))seenAgain++}
 ok(seenAgain===0,'hidden bank item never reappears (200 draws)');
 // SR removal
 app.state.sr={};app.srAdd('flash',{front:target.front||'zz',back:'b'},'Concepts');const k=Object.keys(app.state.sr)[0];ok(!!k,'sr item added');
 app.state.hidden=[];app.state.flagged=[];app.session={active:true,mode:'daily',steps:[{type:'flash',front:app.state.sr[k].data.front,back:'b',domain:'Concepts'}],step:0,missed:[],graded:0,correct:0,xp:0,label:'',meta:{},answered:false};
 app.flagItem();ok(!app.state.sr[k],'flagging removes it from the review queue');
 // settings list
 app.showView('settings');ok(d.getElementById('flag-list').innerHTML.includes(target.front||'zz')||d.getElementById('flag-list').innerHTML.length>10,'settings lists flagged items');
 app.unflag(app.state.flagged[0].id);ok(app.state.flagged.length===0,'restore works');
 // verify OFF
 app.state.apiKey='k';app.state.verify=false;app.session.active=false;prompts.length=0;await app.startDaily();ok(!prompts.some(p=>p.includes('meticulous')),'verify setting off skips the extra call');
 ok(app.session.steps.every(x=>x.src==='ai'&&!x.vf||x.type==='cli'),'unchecked items tagged ai only');
 // verifier failure fails open
 app.pauseSession();app.state.cached=null;app.state.verify=true;verdicts='FAIL';await app.startDaily();ok(app.session.active&&app.session.steps[0].src==='ai','verifier error fails open, session still starts');
}catch(e){fails++;console.log('FAIL '+e.stack)}
 console.log(fails?'FACT FAILED':'FACT OK');},300);
