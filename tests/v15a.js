const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
let f=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)f++};
setTimeout(async()=>{const w=dom.window,d=w.document,a=w.eval('app'),s=a.state;
 const LABS=w.eval('IOS_LABS');
 s.track='CCNA';s.myCerts=['CCNA'];a.showView('dash');
 const dash=d.getElementById('v-dash').textContent;
 ok(/IOS labs/.test(dash)&&LABS.length===12&&d.querySelectorAll('[data-click^="app.startIosLab"]').length===12,'dashboard lists 12 IOS labs');
 // ---- play the VLAN lab through the real UI methods
 a.startIosLab('vlans');await new Promise(r=>setTimeout(r,150));
 ok(a.session&&a.session.mode==='ioslab'&&d.getElementById('ios-out'),'lab screen opens');
 ok(/0\/12/.test(d.getElementById('ios-count').textContent)||/\(0\/7\)/.test(d.getElementById('ios-count').textContent),'0 of 7 tasks at the start ('+d.getElementById('ios-count').textContent+')');
 const type=l=>a.iosRun(l);
 type('hello');ok(/Invalid input/.test(d.getElementById('ios-out').textContent)&&/\^/.test(d.getElementById('ios-out').textContent),'bad command prints a caret and an error');
 ok(d.getElementById('ios-prompt').textContent==='SW1> '||d.getElementById('ios-prompt').textContent==='SW1# ','prompt shown ('+d.getElementById('ios-prompt').textContent.trim()+')');
 const inp=d.getElementById('ios-in');
 inp.value='sho';inp.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Tab',bubbles:true}));ok(inp.value==='show ','Tab completes in the input ('+inp.value+')');
 inp.value='show ';inp.dispatchEvent(new w.KeyboardEvent('keydown',{key:'?',bubbles:true}));ok(/vlan/.test(d.getElementById('ios-out').textContent),'? shows the next keywords');
 inp.value='';
 a.iosHint();ok(/\[HINT\]/.test(d.getElementById('ios-out').textContent)&&a.session.ios.hints===1,'hint printed and counted');
 for(const l of LABS.find(x=>x.id==='vlans').solution){if(a.session.ios.done)break;type(l)}
 await new Promise(r=>setTimeout(r,900));
 ok(a.session.ios.done,'lab finishes itself when every task passes');
 const fb=d.getElementById('ios-fb').textContent;ok(/LAB COMPLETE/.test(fb)&&/7\/7/.test(fb)&&/95%/.test(fb),'result shows 7/7 and 95% after one hint ('+fb.slice(0,70)+')');
 ok(s.ios.vlans&&Math.abs(s.ios.vlans.best-0.95)<1e-9&&s.ios.vlans.n===1,'best score saved');
 ok(a.session.graded===1&&a.session.xp===Math.round(150*0.95),'session xp = 150 x score ('+a.session.xp+')');
 ok(s.domains.Access&&s.domains.Access.total>=1,'domain stats updated');
 ok(/Reference solution/.test(fb),'reference solution is offered');
 a.advance();await new Promise(r=>setTimeout(r,300));
 ok(!a.session.active||d.getElementById('v-results').textContent.length>0,'session finishes normally after the lab');
 // ---- partial credit and reset
 a.showView('dash');a.startIosLab('trunk');await new Promise(r=>setTimeout(r,150));
 type('conf t');type('interface gi0/1');type('switchport mode trunk');
 ok(/\(1\/5\)/.test(d.getElementById('ios-count').textContent),'1 of 5 tasks after one correct command');
 a.iosReset();ok(/\(0\/5\)/.test(d.getElementById('ios-count').textContent)&&a.session.ios.dev.mode==='priv','reset restores the starting device');
 type('conf t');type('interface gi0/1');type('switchport mode trunk');type('switchport trunk native vlan 99');
 a.iosFinish();ok(/LAB ENDED/.test(d.getElementById('ios-fb').textContent)&&a.session.correct>0.39&&a.session.correct<0.41,'ending early gives partial credit ('+a.session.correct.toFixed(2)+')');
 ok(s.ios.trunk.best>0.39&&s.ios.trunk.best<0.41,'partial best stored');
 ok(a.session.missed.length===1,'unfinished lab is listed for review');
 a.advance();await new Promise(r=>setTimeout(r,200));
 // ---- every lab can be started and rendered
 for(const L of LABS){a.showView('dash');a.startIosLab(L.id);await new Promise(r=>setTimeout(r,60));ok(!!d.getElementById('ios-tasks')&&d.querySelectorAll('.ios-task').length===L.tasks.length,'renders: '+L.id)}
 // ---- exhibit questions render as monospaced boxes
 const ex=w.eval("MCQ_BANK.find(m=>m.cp==='ccna'&&/```/.test(m.q)&&/Gateway of last resort/.test(m.q))");
 ok(!!ex,'a CCNA exhibit question is loaded from the content file');
 a.showView('dash');a.session={active:true,mode:'daily',steps:[w.eval('shuffleMCQ')({type:'mcq',question:ex.q,options:ex.o,correctIndex:ex.a,correctExplanation:ex.why,wrongExplanations:ex.w,domain:ex.d})],step:0,correct:0,graded:0,xp:0,missed:[],label:'t',meta:{},debrief:'',graduated:0,answered:false};
 a.showView('session');a.renderStep();
 ok(d.querySelectorAll('#step-area pre.exhibit').length===1&&/Gateway of last resort/.test(d.querySelector('#step-area pre.exhibit').textContent)&&!/```/.test(d.getElementById('step-area').textContent),'exhibit shown in a pre box, fences removed');
 ok(/longest matching prefix|Which entry does R1 use/.test(d.getElementById('step-area').textContent),'question prose shown with the exhibit');
 a.save();const raw=JSON.parse(w.localStorage.getItem('certTerminalState'));ok(raw.ios&&raw.ios.vlans,'lab results persisted');
 console.log(f?'FAILS '+f:'ALL PASS');process.exit(0)},900);
