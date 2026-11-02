const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}})
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
setTimeout(()=>{const w=dom.window,a=w.eval('app'),D=w.document,E=w.eval;
 // ---- redaction
 const red=E('dxRedact');
 ok(!/sk-abcdefghijklmnop/.test(red('failed with key sk-abcdefghijklmnop in header')),'OpenAI-style keys are redacted');
 ok(!/AIzaSyA1234567890abc/.test(red('url ?key=AIzaSyA1234567890abc')),'Google keys and key= parameters are redacted');
 ok(red('see https://example.com/path/x?token=secret123&a=1')==='see https://example.com/path/x','URL query strings are dropped');
 ok(!/Bearer\s+abcdef123456/.test(red('Authorization: Bearer abcdef123456')),'Bearer tokens are redacted');
 // ---- capture
 w.localStorage.removeItem('certTerminalErrors');
 w.dispatchEvent(new w.ErrorEvent('error',{message:'boom with sk-zzzzzzzzzzzzzzzz',filename:'http://localhost/js/10-app.js?v=1',lineno:42,error:new Error('boom')}));
 let rec=JSON.parse(w.localStorage.getItem('certTerminalErrors')||'[]');
 ok(rec.length===1&&/boom/.test(rec[0].m)&&!/sk-zzz/.test(rec[0].m)&&rec[0].w.startsWith('10-app.js'),'window errors are captured, redacted and located by file name only');
 const ev=new w.Event('unhandledrejection');ev.reason=new Error('async failure');w.dispatchEvent(ev);
 rec=JSON.parse(w.localStorage.getItem('certTerminalErrors'));
 ok(rec.length===2&&rec[1].k==='promise','unhandled promise rejections are captured');
 for(let i=0;i<60;i++)w.dispatchEvent(new w.ErrorEvent('error',{message:'e'+i,filename:'x.js',lineno:i}));
 ok(JSON.parse(w.localStorage.getItem('certTerminalErrors')).length===30,'ring buffer is capped at 30');
 // ---- report content
 a.state.apiKey='sk-reportsecret123456';a.state.xp=4242;
 const rep=a.dxReport();
 ok(!/sk-reportsecret/.test(rep)&&!/4242/.test(rep),'report contains no API key and no progress numbers');
 ok(/errors recorded: 30/.test(rep)&&/service worker/.test(rep),'report lists recorded errors and environment');
 a.showView('settings');a.fillSettings();
 ok(/problems recorded/.test(D.getElementById('dx-box').textContent),'Settings shows the diagnostics box');
 a.dxClear();ok(!w.localStorage.getItem('certTerminalErrors'),'Clear removes the log');
 // ---- done for today card
 const today=E('localDate')();
 a.state.lastActive=today;a.state.cached=null;a.showView('dash');
 let t=D.getElementById('v-dash').textContent;
 ok(/complete/i.test(t)&&/Up next/.test(t)&&/Bonus session/.test(t),'after today\'s session the Dash says it is complete and names what is next');
 a.state.lastActive='2000-01-01';a.showView('dash');t=D.getElementById('v-dash').textContent;
 ok(/Start today's session/.test(t)&&!/Today's session is complete/.test(t),'on a new day the normal Start button returns');
 // ---- a11y plumbing
 a.showView('library');
 ok(D.querySelector('#nav button[data-v="library"]').getAttribute('aria-current')==='page'&&!D.querySelector('#nav button[data-v="dash"]').hasAttribute('aria-current'),'current nav item exposes aria-current');
 ok(D.querySelector('a.skip')&&D.getElementById('main'),'skip link and main landmark exist');
 console.log(fails?'FAILED':'ALL PASS');process.exit(fails?1:0)},500);
