// Real-browser check (CSP enforced): create a profile, set a PIN, sign out, unlock, switch profiles; no console errors.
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
 await pg.evaluate(()=>{app.state.xp=500;app.save();app.showView('settings')});
 ok(!(await pg.evaluate(()=>document.documentElement.hasAttribute('data-signin'))),'one profile, no PIN: no sign-in screen');
 await pg.fill('#pf-new','Sam');await pg.locator('button',{hasText:'Add profile'}).click();await pg.waitForTimeout(150);
 ok(await pg.locator('#pf-body .row.small').count()===2,'a second profile appears in the list');
 await pg.fill('#pf-pin1','secret1');await pg.fill('#pf-pin2','secret1');await pg.locator('button',{hasText:'Set PIN'}).click();await pg.waitForTimeout(500);
 ok(await pg.evaluate(()=>!!CT_PROF.cur.pin&&!JSON.stringify(CT_PROF.reg).includes('secret1')),'a PIN is set and stored only as a hash');
 await Promise.all([pg.waitForNavigation(),pg.locator('button',{hasText:'Sign out'}).click()]);await pg.waitForTimeout(600);
 ok(await pg.evaluate(()=>document.documentElement.hasAttribute('data-signin'))&&await pg.locator('#signin-list button').count()===2,'after sign out the profile picker shows both profiles');
 ok(!(await pg.locator('#v-dash').isVisible().catch(()=>false)),'the app content is hidden behind the sign-in screen');
 await pg.locator('#signin-list button',{hasText:'Me'}).click();
 ok(await pg.locator('#signin-pin').isVisible(),'picking a profile with a PIN asks for it');
 await pg.fill('#signin-pin','nope');await pg.locator('#signin-pin-row button').click();await pg.waitForTimeout(500);
 ok(/not right/.test(await pg.locator('#signin-msg').textContent()),'a wrong PIN is refused');
 await pg.fill('#signin-pin','secret1');await pg.locator('#signin-pin-row button').click();await pg.waitForTimeout(500);
 ok(!(await pg.evaluate(()=>document.documentElement.hasAttribute('data-signin')))&&await pg.evaluate(()=>app.state.xp)===500,'the right PIN opens the profile with its progress');
 await pg.evaluate(()=>app.showView('settings'));
 await Promise.all([pg.waitForNavigation(),pg.locator('#pf-body button',{hasText:'Switch'}).click()]);await pg.waitForTimeout(600);
 ok(await pg.evaluate(()=>CT_PROF.cur.name==='Sam'&&app.state.xp===0&&!document.documentElement.hasAttribute('data-signin')),'switching opens the other profile, empty and separate');
 ok(await pg.evaluate(()=>JSON.parse(localStorage.getItem('certTerminalState')).xp===500),'the first profile\'s progress is still stored');
 // ---- restore from the cloud on a brand-new device (a fake sync endpoint answers over https; real WebCrypto)
 const ctx2=await b.newContext({viewport:{width:390,height:844}}),p2=await ctx2.newPage(),errs2=[];
 p2.on('pageerror',e=>errs2.push(e.message));p2.on('console',m=>{if(m.type()==='error'&&!/status of 401/.test(m.text()))errs2.push(m.text())}); // the wrong-code probe returns a deliberate 401
 await p2.goto('http://localhost:'+srv.address().port+'/');await p2.waitForTimeout(800);
 const sk2=p2.locator('button',{hasText:/skip/i}).first();if(await sk2.count())await sk2.click().catch(()=>{});
 const blob=await p2.evaluate(async()=>{const snap=Object.assign(app.snapshot(),{xp:321,streak:5,completed:3,log:[{d:'2026-10-24',m:'daily',p:80,x:50}]});return encryptJSON(snap,'pw-123456')});
 let probes=0;await p2.route('https://proxy.example/v1/sync',r=>{probes++;const h=r.request().headers();r.fulfill({status:h.authorization==='Bearer good-code'?200:401,contentType:'application/json',headers:{'access-control-allow-origin':'*','access-control-allow-headers':'*'},body:JSON.stringify(h.authorization==='Bearer good-code'?{rev:1,blob}:{error:{message:'no'}})})});
 await p2.evaluate(()=>app.showView('settings'));await p2.locator('summary',{hasText:'Restore from cloud'}).click();
 await p2.fill('#pf-rs-url','https://proxy.example/v1');await p2.fill('#pf-rs-code','bad-code');await p2.fill('#pf-rs-pass','pw-123456');await p2.click('#pf-rs-btn');await p2.waitForTimeout(600);
 ok(/did not accept that access code/.test(await p2.locator('#pf-rs-msg').textContent())&&await p2.evaluate(()=>app.state.xp)===0,'a wrong access code is refused and nothing changes');
 await p2.fill('#pf-rs-code','good-code');await p2.fill('#pf-rs-pass','nope');await p2.click('#pf-rs-btn');await p2.waitForTimeout(800);
 ok(/does not open/.test(await p2.locator('#pf-rs-msg').textContent())&&await p2.evaluate(()=>app.state.xp)===0,'a wrong passphrase is refused and nothing changes');
 await p2.fill('#pf-rs-pass','pw-123456');await p2.click('#pf-rs-btn');await p2.waitForTimeout(1500);
 ok(await p2.evaluate(()=>app.state.xp===321&&app.state.streak===5&&app.state.provs.proxy.key==='good-code'),'the right details restore the cloud progress into the empty profile');
 ok(probes>=3&&errs2.length===0,'the restore works under CSP with no console errors '+errs2.join(' | ').slice(0,200));
 ok(errs.length===0,'no console or page errors under CSP '+errs.join(' | ').slice(0,200));
 await b.close();srv.close();process.exit(bad?1:0);
});
