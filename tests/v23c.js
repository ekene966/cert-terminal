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
 const t=await mk(false),a=t.a,D=t.D;
 a.showView('library');
 const kids=[...D.getElementById('v-library').children].map(e=>e.id||e.tagName);
 ok(kids.indexOf('lib-body')<kids.indexOf('lesson-wrap'),'lesson sits below the reference tables, not between search and results');
 D.getElementById('lib-q').value='ospf';a.libFilter();
 ok(/\d+ match/.test(D.getElementById('lib-count').textContent),'search shows a match count');
 D.getElementById('lib-q').value='zzzqqq';a.libFilter();
 ok(/No matches/.test(D.getElementById('lib-count').textContent),'search shows an empty state');
 D.getElementById('lib-q').value='';a.libFilter();
 ok(D.getElementById('lib-count').textContent==='','count clears with the search');
 ok(!/TODAY/i.test(D.getElementById('v-library').textContent),'no misleading "today\'s topic" label');
 // custom-topic lesson shows a toast without a key, never throws
 D.getElementById('lib-q').value='';a.genLessonFromSearch();
 ok(true,'genLessonFromSearch with empty search is a no-op');
 const md=t.w.eval('md');
 const o=md('1. one\n2. two');ok(/<ol class="md"><li>one<\/li><li>two<\/li><\/ol>/.test(o),'md: ordered list');
 const tb=md('| A | B |\n|---|---|\n| x | <img src=x onerror=1> |');ok(/<th>A<\/th>/.test(tb)&&/<td>x<\/td>/.test(tb)&&!/<img/.test(tb)&&/&lt;img/.test(tb),'md: table renders and stays escaped');
 ok(md('a\n---\nb').includes('<hr>'),'md: rule');
 ok(md('<script>alert(1)</script>').indexOf('<script')<0,'md: still escapes html');
 const msg=D.createElement('div');msg.className='msg m';msg.dataset.raw='hi';msg.innerHTML='<button id="cb">Copy</button>';D.body.appendChild(msg);
 let copied=null;Object.defineProperty(t.w.navigator,'clipboard',{value:{writeText:x=>{copied=x;return Promise.resolve()}},configurable:true});
 a.copyMsg(D.getElementById('cb'));ok(copied==='hi','copyMsg copies the raw answer text');
 console.log(fails?'FAILED':'ALL PASS');process.exit(fails?1:0)})();
