// UI shell and design system: large titles, theme auto, no external fonts, structured Progress, consistent rows, switches.
const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
const R=p=>fs.readFileSync(__dirname+'/../'+p,'utf8');
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
const mk=(dark)=>new Promise(res=>{
 const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){
  w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
  const mq={matches:!!dark,addEventListener(){},removeEventListener(){}};w.matchMedia=q=>/prefers-color-scheme: dark/.test(q)?mq:{matches:false,addEventListener(){},removeEventListener(){}};
  w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
 setTimeout(()=>res({w:dom.window,a:dom.window.eval('app'),D:dom.window.document}),500)});
(async()=>{
 const t=await mk(false),a=t.a,w=t.w;
 const is=w.eval('isScenarioQ');
 ok(is({q:'A security manager discovers a serious flaw just before a launch. What should the manager do FIRST?'}),'scenario: situation plus capitalised qualifier');
 ok(is({q:'A router shows the output below. Why is the time source not trusted?\n```\nR1# show ntp status\n```'}),'scenario: exhibit');
 ok(!is({q:"In security threats, what is 'Ransomware'?"}),'recall template is not a scenario');
 ok(!is({q:'Which port does HTTPS use?'}),'plain recall is not a scenario');
 w.eval("for(let i=0;i<12;i++)MCQ_BANK.push({q:'An administrator in company number '+i+' notices a repeated login failure on a server overnight. What should be done FIRST?',o:['Review the logs','Reboot it','Ignore it','Delete it'],a:0,why:'x',w:['','','',''],d:'D',cp:'tst'});MCQ_BANK.push({q:\"In X, what is 'Y'?\",o:['a','b','c','d'],a:0,why:'x',w:['','','',''],d:'D',cp:'tst'})");
 ok(a.scnQs('tst').length===12,'scnQs keeps only the scenario items of a cert ('+a.scnQs('tst').length+')');
 ok(/Scenario practice \(12\)/.test(a.scnBtn('tst'))&&a.scnBtn('none')==='','button shows the count and hides when there are none');
 let run=null;a.guardNew=()=>true;a.startRun=o=>{run=o};a.scnStart('tst',5);
 ok(run&&run.steps.length===5&&run.steps.every(s=>s.type==='mcq'&&/FIRST/.test(s.question)),'scnStart builds a 5-question mcq run of scenario items');
 console.log(fails?'FAILED':'ALL PASS');process.exit(fails?1:0)})();
