const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
setTimeout(async()=>{const w=dom.window,a=w.eval('app'),s=a.state;
 s.track='Security+';s.examDate='';await a.ensureContent();
 const E=w.eval,f=a.content.files.find(x=>x.cert==='Security+'),m=a.contentQs(f.id)[0],id=E('bankId')(m.q);
 const run=(k,right)=>{a.startRun({mode:'daily',steps:[E('mkMcqStep')(m)],label:'t'});if(k)a.confSet(k);const c=a.cur().correctIndex;a.answerMCQ(right?c:(c+1)%4)};
 a.startRun({mode:'daily',steps:[E('mkMcqStep')(m)],label:'t'});
 ok(!!w.document.getElementById('conf-row')&&w.document.querySelectorAll('#conf-row [data-conf]').length===3,'rating row with 3 levels shown');
 a.confSet('guess');ok(w.document.querySelector('[data-conf="guess"]').classList.contains('cyan'),'chosen level highlighted');
 // lucky guess
 s.qs={};s.qs[id]={n:3,c:3,l:1,s:3};
 run('guess',true);
 ok(s.qs[id].l===0&&s.qs[id].s===0&&/lucky guess/.test(w.document.getElementById('mcq-fb').textContent),'correct guess: not mastered, noted');
 ok(s.clog.length===1&&s.clog[0].k==='guess'&&s.clog[0].ok===1&&s.clog[0].cp==='Security+','rating logged with outcome');
 // confident error
 run('sure',false);
 ok(/confident errors/.test(w.document.getElementById('mcq-fb').textContent)&&s.clog.length===2&&s.clog[1].ok===0,'confident error flagged');
 // sure + right: no note, state kept
 s.qs[id]={n:3,c:3,l:1,s:3};run('sure',true);
 ok(s.qs[id].l===1&&!/lucky|confident errors/.test(w.document.getElementById('mcq-fb').textContent),'sure and right: no flag, mastery kept');
 // no rating: nothing logged
 const n0=s.clog.length;run(null,true);ok(s.clog.length===n0,'unrated answers are not logged');
 // gating
 a.startRun({mode:'daily',steps:[{...E('mkMcqStep')(m),timeLimit:30}],label:'t'});ok(!w.document.getElementById('conf-row'),'no rating in timed drills');a.clearTimer();
 a.startRun({mode:'daily',steps:[E('mkMcqStep')(m)],label:'t'});a.session.mode='exam';ok(a.confOn(a.cur())===false,'off in exam mode');a.session.mode='daily';
 s.conf=false;ok(a.confOn(a.cur())===false,'state.conf=false turns it off');delete s.conf;
 // summary
 ok(a.confSummary('Security+')==='','summary hidden under 10 rated');
 s.clog=[];for(let i=0;i<10;i++)s.clog.push({id:'a'+i,k:'sure',ok:i<5?1:0,cp:'Security+',t:'x'});
 ok(/Overconfident/.test(a.confSummary('Security+'))&&/Sure 50% right \(10\)/.test(a.confSummary('Security+')),'overconfidence detected');
 s.clog=[];for(let i=0;i<10;i++)s.clog.push({id:'g'+i,k:'guess',ok:i<8?1:0,cp:'Security+',t:'x'});
 ok(/Trust your first instinct/.test(a.confSummary('Security+')),'underconfidence detected');
 s.clog=[];for(let i=0;i<10;i++)s.clog.push({id:'g'+i,k:'sure',ok:1,cp:'Security+',t:'x'});
 ok(/matches your results/.test(a.confSummary('Security+')),'well calibrated');
 s.clog=[];for(let i=0;i<700;i++){a.startRun({mode:'daily',steps:[E('mkMcqStep')(m)],label:'t'});a.confSet('think');a.answerMCQ(a.cur().correctIndex)}
 ok(s.clog.length===600,'log capped at 600');
 a.showView('cov');ok(/Confidence check/.test(w.document.getElementById('v-cov').innerHTML),'coverage shows calibration');
 console.log(fails?'FAILS '+fails:'ALL PASS');
},1500);
