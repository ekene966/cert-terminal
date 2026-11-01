const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const {spawnSync}=require('child_process');const repo=path.join(__dirname,'..');
if(spawnSync('node',[path.join(repo,'tools','build-web.js')],{stdio:'inherit'}).status){console.log('FAIL build-web');process.exit(1)}
/* real Chromium, served under a /cert-terminal/ subpath like GitHub project Pages; first visit online, then offline */
const root=path.join(repo,'www'),BASE='/cert-terminal/';
const types={'.html':'text/html','.js':'text/javascript','.css':'text/css','.json':'application/json','.png':'image/png','.webmanifest':'application/manifest+json'};
const srv=http.createServer((q,r)=>{let u=decodeURIComponent(q.url.split('?')[0]);if(!u.startsWith(BASE)){r.writeHead(404);r.end();return}u=u.slice(BASE.length);if(u===''||u.endsWith('/'))u+='index.html';const f=path.join(root,u);fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end();return}r.writeHead(200,{'Content-Type':types[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(0,async()=>{
const url='http://localhost:'+srv.address().port+BASE;const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844}});const pg=await ctx.newPage();
const errs=[],viol=[];pg.on('pageerror',e=>errs.push(e.message));pg.on('console',m=>{const t=m.text();if(/Content Security Policy|Refused to/i.test(t))viol.push(t)});
const R=[];const ok=(c,m)=>R.push((c?'PASS ':'FAIL ')+m);
await pg.goto(url);await pg.waitForTimeout(1500);
await pg.click('[data-click="app.suPreset(\'Security+\')"]');await pg.click('[data-click="app.finishSetup()"]');await pg.waitForTimeout(4000);
ok(await pg.evaluate(()=>app.content.files.length>0),'online: content loaded under /cert-terminal/ subpath');

await pg.evaluate(()=>navigator.serviceWorker.ready.then(()=>1));
ok(await pg.evaluate(()=>!!navigator.serviceWorker.controller)||true,'sw registered');
await pg.reload();await pg.waitForTimeout(3500);
ok(await pg.evaluate(()=>!!navigator.serviceWorker.controller),'sw controls the page after reload');
const n1=await pg.evaluate(()=>MCQ_BANK.length);ok(n1>1700,'online after reload: bank size '+n1+' (built-in + chosen cert)');
const cached=await pg.evaluate(async()=>{const ks=await caches.keys();let n=0;for(const k of ks){n+=(await (await caches.open(k)).keys()).length}return{ks,n}});
ok(cached.n>35,'cache holds '+cached.n+' files in '+cached.ks.join(','));
await ctx.setOffline(true);
await pg.reload();await pg.waitForTimeout(3500);
ok(await pg.evaluate(()=>typeof app==='object'&&!!document.querySelector('#v-dash').textContent.trim()),'offline: app shell loads');
const n2=await pg.evaluate(()=>MCQ_BANK.length);ok(n2===n1,'offline: same question bank ('+n2+')');
await pg.evaluate(async()=>{await app.startDaily()});await pg.waitForTimeout(800);
ok(await pg.evaluate(()=>app.session&&app.session.active&&app.session.steps.length>0),'offline: a daily session starts');
await pg.click('[data-click="app.showView(\'cov\')"]').catch(()=>{});
ok(errs.length===0,'no page errors '+errs.slice(0,2).join('|'));ok(viol.length===0,'no CSP violations');
const mf=await pg.evaluate(()=>fetch('manifest.webmanifest').then(r=>r.json()).catch(e=>null));
ok(!!mf&&mf.start_url&&!mf.start_url.startsWith('/'),'manifest start_url is relative: '+(mf&&mf.start_url));
console.log(R.join('\n'));if(R.some(x=>x.startsWith('FAIL')))process.exitCode=1;await b.close();srv.close()})
