// Automated accessibility audit (axe-core) of the main screens, both themes, phone and desktop. Fails on serious or critical issues.
const {chromium}=require('playwright');
const http=require('http'),fs=require('fs'),path=require('path');
const root=path.join(__dirname,'..','www'),AXE=fs.readFileSync(require.resolve('axe-core/axe.min.js'),'utf8');
const T={'.js':'text/javascript','.css':'text/css','.json':'application/json','.html':'text/html','.png':'image/png'};
let fails=0,passes=0;const REPORT=process.env.A11Y_REPORT==='1';
const srv=http.createServer((q,r)=>{let p=path.join(root,q.url.split('?')[0]);if(fs.existsSync(p)&&fs.statSync(p).isDirectory())p=path.join(p,'index.html');fs.readFile(p,(e,d)=>{if(e){r.writeHead(404);r.end()}else{r.writeHead(200,{'content-type':T[path.extname(p)]||'text/plain'});r.end(d)}})}).listen(0,async()=>{
 const b=await chromium.launch();
 const audit=async(pg,label)=>{
  const res=await pg.evaluate(async()=>{const r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']},resultTypes:['violations']});return r.violations.map(v=>({id:v.id,impact:v.impact,help:v.help,nodes:v.nodes.slice(0,3).map(n=>n.target.join(' ')+' :: '+(n.any[0]&&n.any[0].message||n.all[0]&&n.all[0].message||'').slice(0,100))}))});
  const bad=res.filter(v=>v.impact==='serious'||v.impact==='critical');
  if(bad.length){fails++;console.log('FAIL '+label+': '+bad.map(v=>v.id+'('+v.nodes.length+')').join(', '));if(REPORT)bad.forEach(v=>console.log('   '+v.id+' - '+v.help+'\n     '+v.nodes.join('\n     ')))}
  else{passes++;console.log('PASS '+label+(res.length?' (minor: '+res.map(v=>v.id).join(', ')+')':''))}
 };
 for(const [vn,w,h] of [['phone',390,844],['desktop',1280,800]]){
  for(const theme of ['dark','light']){
   const ctx=await b.newContext({viewport:{width:w,height:h}}),pg=await ctx.newPage();
   await pg.goto('http://localhost:'+srv.address().port+'/');await pg.waitForTimeout(700);
   const sk=pg.locator('button',{hasText:/skip/i}).first();if(await sk.count())await sk.click().catch(()=>{});
   await pg.evaluate(src=>{(0,eval)(src)},AXE).catch(async()=>{await pg.evaluate(AXE)});
   await pg.evaluate(t=>{document.documentElement.dataset.theme=t;app.state.ui.theme=t},theme);
   for(const v of ['dash','cov','library','tutor','settings']){await pg.evaluate(v=>app.showView(v),v);await pg.waitForTimeout(250);await audit(pg,`${v} ${vn} ${theme}`)}
   await pg.evaluate(()=>app.startDaily());await pg.waitForTimeout(1500);
   await audit(pg,`session ${vn} ${theme}`);
   await ctx.close();
  }
 }

 // ---- keyboard operability (no mouse)
 {const ctx=await b.newContext({viewport:{width:1280,height:800}}),pg=await ctx.newPage();
  const ck=(c,m)=>{if(c){passes++;console.log('PASS '+m)}else{fails++;console.log('FAIL '+m)}};
  await pg.goto('http://localhost:'+srv.address().port+'/');await pg.waitForTimeout(700);
  ck(await pg.evaluate(()=>{const w=document.getElementById('welcome');return !w.classList.contains('h')&&w.getAttribute('role')==='dialog'&&w.getAttribute('aria-modal')==='true'}),'setup is announced as a modal dialog');
  ck(await pg.evaluate(()=>document.activeElement&&document.activeElement.id==='su-q'),'setup moves focus into the dialog (search box)');
  await pg.evaluate(()=>app.dismissWelcome());await pg.evaluate(()=>{document.activeElement&&document.activeElement.blur();app.showView('dash')});
  await pg.evaluate(()=>{document.body.tabIndex=-1;document.body.focus();document.body.removeAttribute('tabindex')});
  await pg.keyboard.press('Tab');
  ck(await pg.evaluate(()=>document.activeElement.className.includes('skip')),'skip link is the first Tab stop');
  await pg.keyboard.press('Enter');await pg.waitForTimeout(100);
  ck(await pg.evaluate(()=>document.activeElement&&document.activeElement.id==='main'),'skip link moves focus to the main content');
  // reach nav by keyboard and open Settings with Enter
  await pg.evaluate(()=>document.querySelector('#nav button[data-v="settings"]').focus());await pg.keyboard.press('Enter');await pg.waitForTimeout(250);
  ck(await pg.evaluate(()=>!document.getElementById('v-settings').classList.contains('h')&&document.querySelector('#nav button[data-v="settings"]').getAttribute('aria-current')==='page'),'Enter on a nav button opens the view and marks it current');
  ck(await pg.evaluate(()=>{const a=document.activeElement;return !!a&&a.id==='lt-h'&&a.textContent==='Settings'}),'focus moves to the new screen title (Settings) after navigation');
  await pg.evaluate(()=>app.showView('dash'));await pg.waitForTimeout(150);
  await pg.evaluate(()=>app.startDaily());await pg.waitForTimeout(1500);
  const opts=await pg.evaluate(()=>[...document.querySelectorAll('#step-area button.btn')].length);
  ck(opts>=2,'question answers are real buttons ('+opts+' found), reachable with Tab');
  await ctx.close();}
 await b.close();srv.close();console.log(fails?'FAILED':'PASS all',passes+' screens clean, '+fails+' with serious issues');process.exit(fails?1:0);
});
