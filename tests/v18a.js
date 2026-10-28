const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
setTimeout(async()=>{const w=dom.window,a=w.eval('app'),s=a.state;
 s.track='Security+';s.examDate='';await a.ensureContent();
 const f=a.content.files.find(x=>x.cert==='Security+'),E=w.eval;
 // keyword highlight, escaped
 const h=E('qHtml')('Which is NOT a <script>x</script> control and is the BEST choice?');
 ok(/<b class="kw">NOT<\/b>/.test(h)&&/<b class="kw">BEST<\/b>/.test(h)&&!/<script>/.test(h),'keywords highlighted and markup still escaped');
 // mistake log
 const m=a.contentQs(f.id)[0];
 a.startRun({mode:'daily',steps:[E('mkMcqStep')(m)],label:'t'});
 const st=a.cur();a.answerMCQ((st.correctIndex+1)%4);
 ok(!!w.document.getElementById('mlog-row'),'miss shows the cause prompt');
 a.mlogTag('misread');
 ok(s.mlog.length===1&&s.mlog[0].c==='misread'&&s.mlog[0].cp==='Security+','cause logged with cert');
 a.mlogTag('trap');ok(s.mlog.length===1,'one tag per miss');
 a.startRun({mode:'daily',steps:[E('mkMcqStep')(m)],label:'t'});a.answerMCQ(a.cur().correctIndex);
 ok(!w.document.getElementById('mlog-row'),'correct answer: no prompt');
 a.startRun({mode:'daily',steps:[E('mkMcqStep')(m)],label:'t'});a.session.mode='exam';a.answerMCQ((a.cur().correctIndex+1)%4);
 ok(!w.document.getElementById('mlog-row'),'exam mode: no prompt');
 ok(a.mlogSummary('Security+')==='','summary hidden under 5 entries');
 for(let i=0;i<6;i++)s.mlog.push({id:'x'+i,c:i<4?'trap':'gap',d:'x',cp:'Security+',t:'2026-10-01'});
 ok(/Fell for a trap option 4/.test(a.mlogSummary('Security+'))&&/technique drill/.test(a.mlogSummary('Security+')),'summary names top cause and advice');
 for(let i=0;i<500;i++){a.startRun({mode:'daily',steps:[E('mkMcqStep')(m)],label:'t'});a.answerMCQ((a.cur().correctIndex+1)%4);a.mlogTag('gap')}
 ok(s.mlog.length===400,'log capped at 400');
 // technique
 ok(a.paceBudget('Security+')===60&&a.paceBudget('CISSP')===86&&a.paceBudget('Nope')===75,'pacing budgets: 90q/90m=60s, 125q/180m=86s, default 75s');
 ok(/Exam technique/.test(a.skillsPanel(f))&&/vendor/.test(a.skillsPanel(f)),'strategy panel shown with vendor caveat');
 a.startPace(f.id);
 ok(a.session.active&&a.session.steps.length===10&&a.session.steps.every(x=>x.timeLimit===60),'pacing drill: 10 questions at 60s');
 a.clearTimer();
 // coverage page carries the new controls
 a.showView('cov');const t=w.document.getElementById('v-cov').innerHTML;
 ok(/Last-48-hours pack/.test(t)&&/Exam technique/.test(t),'coverage shows technique and last-48h entry');
 // last 48h pack
 a.cramOpen(f.id);let c=w.document.getElementById('cram');
 ok(!!c&&/Last 48 hours/.test(c.textContent)&&/Key facts/.test(c.textContent),'cram pack opens');
 a.cramClose();ok(!w.document.getElementById('cram'),'cram pack closes');
 s.examDates={'Security+':E('addDays')(E('localDate')(),2)};a.cramOpen(f.id);
 ok(/2 days to go/.test(w.document.getElementById('cram').textContent),'cram pack shows countdown');a.cramClose();
 console.log(fails?'FAILS '+fails:'ALL PASS');
},1500);
