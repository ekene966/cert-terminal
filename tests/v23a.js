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
 let t=await mk(false);
 // ---- shell: one large title per screen; session/results run full-bleed
 const titles={dash:'Today',cov:'Progress',library:'Library',tutor:'Tutor',settings:'Settings'};
 let good=true;for(const [v,x] of Object.entries(titles)){t.a.showView(v);if(t.D.getElementById('lt-h').textContent!==x||t.D.body.dataset.view!==v)good=false}
 ok(good,'each main screen sets its large title (Today, Progress, Library, Tutor, Settings)');
 ok([...t.D.querySelectorAll('h1')].filter(h=>!h.closest('#lock')&&!h.closest('#signin')).length===1,'exactly one page heading (the large title); the lock and sign-in screens have their own');
 t.a.uiView('session');ok(t.D.body.dataset.view==='session','session view is marked so CSS can hide the title and tab bar');
 // ---- theme: auto follows the system and updates the browser chrome colour
 ok(t.a.state.ui.theme==='auto'&&t.D.documentElement.dataset.theme==='light'&&t.D.querySelector('meta[name="theme-color"]').getAttribute('content')==='#f2f2f7','default theme is auto; light system resolves to light and light browser chrome');
 let d=await mk(true);
 ok(d.D.documentElement.dataset.theme==='dark'&&d.D.querySelector('meta[name="theme-color"]').getAttribute('content')==='#000000','a dark system resolves to dark and black browser chrome');
 d.a.state.ui.theme='light';d.a.applyUi();ok(d.D.documentElement.dataset.theme==='light','an explicit choice overrides the system');
 ok([...d.D.querySelectorAll('#cfg-theme option')].map(o=>o.value).join()==='auto,dark,light,contrast','theme choices: match system, dark, light, high contrast');
 // ---- offline-first, no third-party requests for the UI
 const css=R('css/app.css')+R('css/ui.css'),src=R('index.html'),csp=(html.match(/Content-Security-Policy"\s+content="([^"]*)"/)||[])[1]||'';
 ok(!/@import|googleapis|gstatic/.test(css+src)&&!/fonts\.g/.test(R('sw.js')),'no web fonts, imports or external UI requests (works offline, leaks nothing)');
 ok(/font-src 'self'/.test(csp)&&!/googleapis|gstatic/.test(csp),'CSP no longer allows external fonts or styles');
 ok(/-apple-system/.test(css)&&/ui-monospace/.test(css),'system font stack (SF on Apple devices) and system monospace');
 // ---- Progress: structured cards
 t=await mk(false);t.a.state.track='Security+';await t.a.ensureContent();t.a.showView('cov');
 const card=[...t.D.querySelectorAll('#v-cov .cert-card')].find(c=>c.querySelector('h2').textContent==='Security+');
 ok(!!card&&!!card.querySelector('.cc-head .ring')&&card.querySelectorAll('.cc-stats b').length===3,'each cert has a readiness ring and three headline numbers');
 ok(card.querySelectorAll(':scope > details.row-disc').length>=4,'plan, gate, technique, objectives and source are uniform disclosure rows');
 ok(!!card.querySelector('.cc-actions .btn'),'primary actions come first');
 ok(/NOT YET|READY|ALMOST/.test(card.querySelector('.cc-title').textContent),'verdict is visible without opening anything');
 // ---- Home: one language for lists and disclosures
 t.a.showView('dash');const dash=t.D.getElementById('v-dash');
 ok(dash.querySelectorAll('details').length===3&&[...dash.querySelectorAll('details')].every(x=>/practice-more|more-sec|row-disc/.test(x.className)),'every disclosure on Home looks the same (practice modes, labs, progress)');
 ok(dash.querySelectorAll('.stats .stat').length===3&&!!dash.querySelector('.stats .ring'),'three compact stat tiles with a readiness ring');
 ok(dash.querySelectorAll('.practice-choice .choice-icon svg').length>=11&&!/[🔥⏱⚡↻]/.test(dash.querySelector('.practice-choices').textContent),'rows use symbols, not emoji');
 // ---- Settings: switches
 const cbs=[...t.D.querySelectorAll('#v-settings input[type=checkbox]')];
 ok(cbs.length>=12&&cbs.every(c=>c.getAttribute('role')==='switch'&&c.closest('label.row-sw')),'every setting toggle is a labelled switch row ('+cbs.length+')');
 console.log(fails?'FAILED':'ALL PASS');process.exit(fails?1:0)})();
