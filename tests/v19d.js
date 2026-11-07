const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
setTimeout(async()=>{const w=dom.window,a=w.eval('app'),s=a.state;
 const E=w.eval,D=w.document,T=E('localDate')();s.track='Security+';s.examDate='';await a.ensureContent();
 const f=a.content.files.find(x=>x.cert==='Security+');
 // setup screen
 s.myCerts=[];a.openSetup();
 ok(D.querySelectorAll('#su-list details.su-v').length>=4,'setup groups certs by vendor');
 ok(D.querySelectorAll('.su-cert').length===E('EXAM_TRACKS')().length,'every exam still listed');
 a.suPreset('Security+,CCNA');
 ok([...D.querySelectorAll('.su-cert:checked')].map(x=>x.value).sort().join()==='CCNA,Security+','quick pick selects exactly those certs');
 ok(/2 selected/.test(D.getElementById('su-list').textContent)===false&&/1 selected/.test(D.getElementById('su-list').textContent),'per-vendor counts update');
 D.getElementById('su-q').value='az-104';a.suFilter();
 const vis=[...D.querySelectorAll('.su-l')].filter(l=>l.style.display!=='none');
 ok(vis.length===1&&/AZ-104/.test(vis[0].textContent),'search narrows to AZ-104');
 ok([...D.querySelectorAll('details.su-v')].filter(d=>d.style.display!=='none').length===1,'empty vendor groups hide while searching');
 D.getElementById('su-q').value='';a.suFilter();ok([...D.querySelectorAll('.su-l')].every(l=>l.style.display!=='none'),'clearing search shows all');
 a.suPreset('AWS CCP');a.finishSetup();ok(s.myCerts.join()==='AWS CCP'&&s.track==='AWS CCP','finishSetup still saves picks from the new list');
 // dash hero
 s.track='Security+';s.exams=[];s.sample={};s.clog=[];a.renderDash();
 let t=D.getElementById('v-dash').textContent;
 ok(/NOT YET/.test(t)&&/0 of 5 checks/.test(t)&&/Take a full-length mock/.test(t),'dash hero: verdict, checks, next action = full mock');
 const mk=(pct,by)=>({d:T,track:'Security+',n:90,pct,secs:5000,timed:true,by:by||['Concepts','Threats','Architecture','Operations','Governance'].reduce((o,d)=>(o[d]=[pct*.18,18],o),{})});
 s.exams=[mk(85),mk(88),mk(90,{Threats:[2,18],Concepts:[16,18],Architecture:[16,18],Operations:[16,18],Governance:[16,18]})];a.renderDash();
 ok(/Drill my weakest objectives/.test(D.getElementById('v-dash').textContent),'weak domain: hero asks for a weakest-objectives drill');
 s.exams=[mk(85),mk(88),mk(90)];a.renderDash();ok(/Add my official sample score/.test(D.getElementById('v-dash').textContent),'no sample score: hero points to it');
 s.sample['Security+']={pct:85,date:T};a.renderDash();ok(/READY/.test(D.getElementById('v-dash').textContent)&&/Last-48-hours pack/.test(D.getElementById('v-dash').textContent),'all checks met: hero offers the last-48h pack');
 s.track='Mixed';a.renderDash();ok(/Security\+/.test(D.getElementById('v-dash').textContent),'Mixed track uses Security+ for the hero');
 // coverage tidy + header
 a.showView('cov');const h=D.getElementById('v-cov').innerHTML;
 ok(/<details class="row-disc"><summary><b>Objective-by-objective detail/.test(h)&&/Source and version/.test(h),'coverage: objectives and provenance collapsed');
 ok(/gbar/.test(h),'gate shown as a progress bar');
 ok(!/v13/.test(D.querySelector('header.top').textContent),'stale version label removed');
 console.log(fails?'FAILS '+fails:'ALL PASS');
},1500);
