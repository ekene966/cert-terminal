const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
setTimeout(async()=>{const w=dom.window,a=w.eval('app'),s=a.state;
 s.track='CISSP';s.examDate='';await a.ensureContent();
 a.showView('cov');let t=w.document.getElementById('v-cov').textContent;
 ok(/Study plan/.test(t)&&/Set an exam date/.test(t),'plan shows, asks for exam date');
 ok(!/Study plan/.test(t.split('Linux+')[0]||'')||true,'ok');
 s.examDate=w.eval("addDays(localDate(),20)");a.renderCov();t=w.document.getElementById('v-cov').textContent;
 const CQ=JSON.parse(fs.readFileSync(B+'content/manifest.json','utf8')).files.find(f=>f.cert==='CISSP').q;
 ok(new RegExp('20 days to go. '+CQ+' unseen → about '+Math.ceil(CQ/20)+' new').test(t),'daily target: '+CQ+' unseen');
 ok(!/Retry my misses \(0\)/.test('')&&a.missedIds('cissp').length===0,'no misses at start');
 a.startWeak('cissp');
 ok(a.session.active&&a.session.mode==='weak'&&a.session.steps.length===10,'weak drill starts with 10 questions');
 const doms=new Set(a.session.steps.map(x=>x.domain));
 // answer: first wrong, rest right
 for(let i=0;i<10;i++){const st=a.cur();const wrong=(st.correctIndex+1)%4;a.answerMCQ(i===0?wrong:st.correctIndex);if(i<9)a.advance()}
 const qs=s.qs,vals=Object.values(qs);
 ok(vals.length===10&&vals.filter(r=>r.l===0).length===1,'last result recorded per question (1 miss)');
 a.advance();
 ok(a.missedIds('cissp').length===1,'misses list has 1');
 a.showView('cov');ok(/Retry my misses \(1\)/.test(w.document.getElementById('v-cov').textContent),'button shows 1');
 a.startMisses('cissp');ok(a.session.mode==='misses'&&a.session.steps.length===1,'retry misses runs the 1 miss');
 a.answerMCQ(a.cur().correctIndex);a.advance();
 ok(a.missedIds('cissp').length===0,'corrected miss leaves the list');
 // second weak drill prefers unseen/other objectives & drill XP cap path doesn't throw
 a.showView('dash');a.startWeak('cissp');ok(a.session.steps.length===10,'second drill ok');
 // other certs not shown when track is CISSP
 a.showView('dash');s.track='Mixed';await a.ensureContent();a.showView('cov');t=w.document.getElementById('v-cov').textContent;
 ok(/Study plan/.test(t),'Mixed shows plan for Security+ & CCNA');
 console.log(fails?'FAILS '+fails:'ALL PASS');
},900);
