// Real-browser check (CSP enforced): a choose-TWO question can be answered by clicking, and the page logs no errors.
const {chromium}=require('playwright');
const http=require('http'),fs=require('fs'),path=require('path');
const root=path.join(__dirname,'..','www');
const types={'.js':'text/javascript','.css':'text/css','.json':'application/json','.html':'text/html','.png':'image/png','.svg':'image/svg+xml'};
let bad=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)bad++};
const srv=http.createServer((q,r)=>{let p=path.join(root,q.url.split('?')[0]);if(fs.existsSync(p)&&fs.statSync(p).isDirectory())p=path.join(p,'index.html');fs.readFile(p,(e,d)=>{if(e){r.writeHead(404);r.end()}else{r.writeHead(200,{'content-type':types[path.extname(p)]||'application/octet-stream'});r.end(d)}})}).listen(0,async()=>{
 const b=await chromium.launch(),pg=await (await b.newContext({viewport:{width:390,height:844}})).newPage(),errs=[];
 pg.on('pageerror',e=>errs.push(e.message));pg.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await pg.goto('http://localhost:'+srv.address().port+'/');await pg.waitForTimeout(800);
 const skip=pg.locator('button',{hasText:/skip/i}).first();if(await skip.count())await skip.click().catch(()=>{});
 await pg.evaluate(()=>{const m={q:'Which TWO of these are common malware delivery vectors for a company? Select TWO.',o:['Phishing attachment','Infected USB drive','Approved backup job','Signed vendor update','Change board minutes'],a:0,ax:[0,1],why:'Email and removable media are classic vectors.',w:['','','Normal activity.','Trusted channel.','Governance record.'],d:'Threats'};
  app.guardNew=()=>true;app.startRun({mode:'daily',steps:[mkMcqStep(m)]});window.__st=app.cur()});
 const need=await pg.evaluate(()=>__st.correctIndexes);
 ok(await pg.locator('#mcq-opts .opt').count()===5,'five options render');
 ok(await pg.locator('#mx-check').isDisabled(),'Check is disabled at first');
 await pg.locator('#mcq-opts .opt').nth(need[0]).click();await pg.locator('#mcq-opts .opt').nth(need[1]).click();
 ok(await pg.locator('#mcq-opts .opt.sel').count()===2&&!(await pg.locator('#mx-check').isDisabled()),'two picks enable Check');
 await pg.locator('#mx-check').click();await pg.waitForTimeout(150);
 ok(await pg.locator('#mcq-opts .opt.right').count()===2&&/ACCESS GRANTED/.test(await pg.locator('#mcq-fb').textContent()),'exact answer is graded right');
 ok(await pg.locator('#mcq-next').isVisible(),'Next appears after checking');
 ok(errs.length===0,'no console or page errors under CSP '+errs.join(' | ').slice(0,200));
 await b.close();srv.close();process.exit(bad?1:0);
});
