const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
let f=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)f++};
setTimeout(async()=>{const w=dom.window,a=w.eval('app'),s=a.state;
 const E=w.eval,fut=n=>E('addDays')(E('localDate')(),n),def=s.examDate;
 ok(def===fut(90),'default exam date is 90 days from today (relative, so it never goes stale)');
 // Dates are relative to today: the old absolute dates (2026-12-31, 2026-11-20) made this test fail once they were less than 21 days away or in the past.
 const days=x=>+((x.match(/(\d+) days to go/)||[])[1]);
 s.track='Security+';await a.ensureContent();a.setExamDate('Security+',fut(60));a.showView('cov');let t=w.document.getElementById('v-cov').textContent;
 console.log((t.match(/Readiness[^.]*\.[^.]*\.[^.]*\.[^.]*\./)||[''])[0].slice(0,420));
 ok(/days to go/.test(t)&&/T-21/.test(t),'plan: days left and mock dates');
 const d60=days(t);a.setExamDate('Security+',fut(30));t=w.document.getElementById('v-cov').textContent;ok(/\d+ days to go/.test(t)&&days(t)<d60,'per-cert date changes plan ('+d60+' then '+days(t)+')');
 ok(a.examDateFor('CISSP')===def&&a.examDateFor('Security+')===fut(30),'per-cert override, others fall back');
 a.showView('dash');ok(/d left/.test(w.document.getElementById('v-dash').textContent),'dashboard line');
 a.examSetup();const sel=w.document.getElementById('ex-n');ok(sel.options[0].value==='0','real format option exists');
 for(const [t2,n,m] of [['CISSP',125,180],['CCNA',100,120],['AWS CCP',65,90],['Linux+',90,90],['Security+',90,90]]){
  w.document.getElementById('ex-track').value=t2;sel.value='0';a.examInfo();
  ok(/Real format/.test(w.document.getElementById('ex-info').textContent),t2+' info');
  await a.startExam();const S=a.session;const left=Math.round((S.exam.endAt-Date.now())/60000);
  ok(S.steps.length===n&&Math.abs(left-m)<=1,t2+' real format '+S.steps.length+'q '+left+'min');
  a.session.active=false;a.clearTimer();a.examSetup()}
 console.log(f?'FAILS '+f:'ALL PASS');process.exit(0)},900);
