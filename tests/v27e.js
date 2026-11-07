const fs=require('fs');const {JSDOM}=require('jsdom');
const nodeCrypto=require('crypto').webcrypto,{Blob:NBlob}=require('buffer');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
const mk=(seed)=>new Promise(res=>{
 const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){
  w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
  Object.defineProperty(w,'crypto',{value:nodeCrypto,configurable:true});
  w.TextEncoder=TextEncoder;w.TextDecoder=TextDecoder;w.CompressionStream=CompressionStream;w.DecompressionStream=DecompressionStream;w.Blob=NBlob;w.Response=Response;
  for(const k in (seed||{}))w.localStorage.setItem(k,seed[k]);
  w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
 setTimeout(()=>res(dom),400)});
const dump=w=>{const o={};for(let i=0;i<w.localStorage.length;i++){const k=w.localStorage.key(i);o[k]=w.localStorage.getItem(k)}return o};
const wait=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{
 const K='certTerminalState',E=x=>x;
 let d=await mk(null),w=d.window,a=w.eval('app'),D=w.document;await a.ensureContent();
 const f=a.content.files.find(x=>x.cert==='Security+'),ex=f.exams[a.examFor(f)],ob=ex.domains[0].objectives[0].id,dm=ex.domains[0].short;
 const V=i=>({cp:f.id,ob,d:dm,q:'Valid AI question number '+i+' about '+ob+'?',o:['alpha','bravo','charlie','delta'],a:i%4,why:'because '+i,w:['w0','w1','w2','w3'],vf:'',ts:'2026-01-01'});
 const valid=[0,1,2,3,4,5].map(V);
 const bad=[null,5,'x',[],{},{q:'only a question'},{...V(9),o:['one']},{...V(9),o:[1,2,3,4]},{...V(9),a:7},{...V(9),a:-1},{...V(9),a:'1'},{...V(9),q:''},{...V(9),cp:null},{...V(9),ob:5},{...V(9),o:'abcd'}];
 const aqs={[w.eval('bankId')(valid[0].q)]:{n:3,c:2,t:'2026-01-01',l:1},junk:'x',nope:null};
 const save={...a.snapshot(),xp:4321,streak:9,track:'Security+',aiq:[...bad.slice(0,4),valid[0],...bad.slice(4,9),valid[1],valid[2],...bad.slice(9),valid[3],valid[4],valid[5]],aqs};
 const toasts=[];w.eval('window.__t=[];toast=function(m){window.__t.push(m)}');
 // 1. import malformed AI-question entries
 a.importData({target:{files:[new w.File([JSON.stringify(save)],'x.json')],value:''}});await wait(200);
 ok(a.state.xp===4321&&a.state.streak===9,'import accepted; study progress (xp, streak) kept');
 ok(a.state.aiq.length===6&&JSON.stringify(a.state.aiq)===JSON.stringify(valid),'only the 6 valid AI questions remain, byte-identical and in order ('+a.state.aiq.length+')');
 ok(Object.keys(a.state.aqs).length===1,'junk AI answer-stats rows dropped, the valid one kept');
 ok(w.eval('window.__t').some(m=>/Progress imported\. 15 unusable AI question\(s\) were skipped/.test(m)),'user is told how many AI questions were skipped ('+w.eval('window.__t').join('|')+')');
 // 2. the stored save
 const seed=dump(w),stored=JSON.parse(seed[K]);
 ok(stored.aiq.length===6&&stored.xp===4321,'persisted save contains only the valid AI questions');
 // 3. fresh app from the stored save
 d=await mk(seed);w=d.window;a=w.eval('app');D=w.document;
 ok(a.state.xp===4321&&a.dsBlocked!==true&&!w.localStorage.getItem(K+'.corrupt'),'fresh instance initialises from the stored save (no recovery path, saving not blocked)');
 ok(a.aiIdx instanceof w.Map&&a.aiIdx.size===6,'rebuildAiIdx indexed all 6 valid questions');
 // 4. views
 await a.ensureContent();let r='';try{a.renderDash();r=D.getElementById('v-dash').textContent.length>20?'ok':'empty'}catch(e){r='threw '+e.message}ok(r==='ok','dashboard renders');
 try{a.renderCov();r='ok'}catch(e){r='threw '+e.message}ok(r==='ok','coverage view renders');
 ok(a.aiStats(f.id).cached===6&&a.aiStats(f.id).answered===3&&a.aiStats(f.id).acc===67,'AI stats count the valid questions and keep their answer history');
 a.state.apiKey='k';
 await a.startAi(f.id,ob);
 ok(a.session&&a.session.active&&a.session.mode==='ai'&&a.session.steps.length===5,'AI practice starts from saved questions (5 unanswered of 6, no network needed)');
 ok(a.session.steps.every(s=>s.options.length===4&&s.src==='ai'&&Number.isInteger(s.correctIndex)),'each saved question became a well-formed step');
 // 5. valid questions unchanged after the reload too
 ok(JSON.stringify(a.state.aiq)===JSON.stringify(valid),'valid AI questions unchanged after reload');
 // 6. a save written BEFORE this fix, with aiq:[null], now loads instead of throwing in rebuildAiIdx
 const old={...stored,aiq:[null,valid[0],{q:5},valid[1]]},k2=Object.assign({},seed,{[K]:JSON.stringify(old)});
 d=await mk(k2);w=d.window;a=w.eval('app');
 ok(a.state.xp===4321&&a.state.aiq.length===2&&a.aiIdx.size===2&&!w.localStorage.getItem(K+'.corrupt'),'an already-stored save with aiq:[null] loads cleanly, valid entries kept, no recovery path');
 let t='';try{a.renderDash();t='ok'}catch(e){t='threw '+e.message}ok(t==='ok','dashboard renders from that save');
 console.log(fails?'FAILS '+fails:'ALL PASS');
 process.exit(fails?1:0);
})();
