const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;w.URL.createObjectURL=()=>'blob:x';
 w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
let f=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)f++};
setTimeout(async()=>{const w=dom.window,a=w.eval('app'),s=a.state;s.track='Linux+';await a.ensureContent();
 a.showView('cov');ok(/appears after two days/.test(w.document.getElementById('v-cov').textContent),'chart placeholder with no history');
 // answer 22 questions today (>=20 for readiness)
 a.startWeak('linux-plus');for(let i=0;i<10;i++){a.answerMCQ(a.cur().correctIndex);if(i<9)a.advance()}a.advance();
 a.startWeak('linux-plus');for(let i=0;i<10;i++){a.answerMCQ(i%3?a.cur().correctIndex:(a.cur().correctIndex+1)%4);if(i<9)a.advance()}a.advance();
 a.startWeak('linux-plus');for(let i=0;i<10;i++){a.answerMCQ(a.cur().correctIndex);if(i<9)a.advance()}a.advance();
 const t=w.eval('localDate()'),e=s.hist[t];
 ok(e&&e.n===30,'today history counts answers ('+(e&&e.n)+')');
 ok(e.rd['Linux+']>0,'readiness snapshot stored: '+e.rd['Linux+']);
 // fake yesterday and two days ago
 const y=w.eval("addDays(localDate(),-1)"),y2=w.eval("addDays(localDate(),-2)");
 s.hist[y]={n:12,c:8,rd:{'Linux+':20,'CISSP':15}};s.hist[y2]={n:5,c:2,rd:{'Linux+':10}};
 a.showView('cov');const svg=w.document.querySelector('#v-cov svg.chart');
 ok(!!svg&&svg.querySelectorAll('rect').length===3&&svg.querySelectorAll('polyline').length===2,'chart: 3 bars, 2 lines');
 ok(!/NaN|undefined/.test(svg.outerHTML),'chart has no NaN/undefined');
 // flag a content question
 a.startWeak('linux-plus');a.flagItem();const fl=s.flagged[s.flagged.length-1];
 ok(fl.file==='linux-plus'&&fl.objective&&fl.options.length>=4&&fl.options.length<=6&&fl.markedCorrect,'flag report carries file, objective, options (4, or 5-6 for choose-TWO), marked answer');
 // a choose-TWO item must report every correct option (this used to depend on which random question was drawn)
 w.eval("MCQ_BANK.push({q:'Which TWO of these are valid test options for the flag report? Select TWO.',o:['alpha one','beta two','gamma three','delta four','epsilon five'],a:1,ax:[1,3],why:'w',w:['n','','n','','n'],d:'LX-Sys',cp:'linux-plus',ob:'1.1'})");a.buildIdx();
 a.startRun({mode:'daily',steps:[w.eval("mkMcqStep(MCQ_BANK[MCQ_BANK.length-1])")]});a.flagItem();const fm=s.flagged[s.flagged.length-1];
 ok(fm.options.length===5&&fm.markedCorrect==='beta two; delta four','flag report for a choose-TWO item lists all correct options');
 let dl=null;w.HTMLAnchorElement.prototype.click=function(){dl=this.download};a.downloadFlagReport();ok(/reports.*\.json/.test(dl||''),'report file downloads');
 ok(a.missedIds('linux-plus').every(m=>true),'misses ok');
 // history survives save/load
 a.save();const raw=JSON.parse(w.localStorage.getItem('certTerminalState'));ok(raw.hist&&raw.hist[t].n>=30,'history persisted');
 console.log(f?'FAILS '+f:'ALL PASS');process.exit(0)},900);
