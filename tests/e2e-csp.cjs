const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const root=require('path').join(__dirname,'..');
const types={'.html':'text/html','.js':'text/javascript','.css':'text/css','.json':'application/json','.png':'image/png','.webmanifest':'application/manifest+json'};
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p.endsWith('/'))p+='index.html';const f=path.join(root,p);fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end();return}r.writeHead(200,{'Content-Type':types[path.extname(f)]||'text/plain'});r.end(d)})}).listen(0,async()=>{
 const port=srv.address().port;const b=await chromium.launch();const pg=await b.newPage();
 const viol=[],errs=[];pg.on('console',m=>{const t=m.text();if(/Content Security Policy|Refused to/i.test(t))viol.push(t);if(m.type()==='error')errs.push(t)});pg.on('pageerror',e=>errs.push('PAGEERR '+e.message));
 await pg.goto(`http://localhost:${port}/`);await pg.waitForTimeout(1500);
 const out=[];const ok=(c,m)=>{out.push((c?'PASS ':'FAIL ')+m)};
 // dismiss welcome if present, then click every nav button we can find
 const clickable=await pg.$$eval('[data-click]',els=>els.map(e=>e.getAttribute('data-click')));
 ok(clickable.length>10,'data-click elements rendered: '+clickable.length);
 const noInline=await pg.evaluate(()=>document.querySelectorAll('[onclick],[onchange],[oninput],[onkeydown]').length);
 ok(noInline===0,'no inline on* attributes left in the DOM ('+noInline+')');
 const clickIf=async sel=>{const el=(await pg.$$(sel))[0];if(!el)return false;try{if(await el.isVisible()){await el.click({timeout:2000});return true}}catch(e){}return false};
 await clickIf('#welcome [data-click="app.dismissWelcome()"]');await pg.waitForTimeout(200);
 for(const v of ['cov','library','tutor','settings','dash'])ok(await clickIf(`[data-click="app.showView('${v}')"]`),'nav click works: '+v);
 const startBtns=await pg.$$eval('#v-dash [data-click]',els=>els.map(e=>e.getAttribute('data-click')).filter(x=>/start|drill|daily|run/i.test(x)));
 ok(startBtns.length>0,'start buttons on dashboard: '+startBtns.slice(0,4).join(' | '));
 const snap=()=>pg.evaluate(()=>JSON.stringify([app.session&&app.session.graded,app.session&&app.session.correct,app.session&&app.session.xp]));
 let before;
 await clickIf(`[data-click="${startBtns[0]}"]`);await pg.waitForTimeout(1200);before=await snap();
 ok(await clickIf('[data-click="app.flip()"]'),'flashcard flips on real click');await pg.waitForTimeout(300);
 const vis=await pg.$$eval('[data-click]',e=>e.filter(x=>x.offsetParent).map(x=>x.getAttribute('data-click')).filter(x=>!/showView|pauseSession|flip/.test(x)));
 ok(vis.length>0,'rating buttons appear after flip: '+vis.slice(0,3).join(' | '));
 await clickIf(`[data-click="${vis[0]}"]`);await pg.waitForTimeout(600);
 const after=await snap();
 ok(after!==before,'rating by real click updated the session score ('+before+' -> '+after+')');
 await pg.waitForTimeout(500);
 ok(viol.length===0,'no CSP violations ('+viol.length+') '+viol.slice(0,3).join(' // '));
 const real=errs.filter(e=>!/favicon|Failed to load resource/i.test(e));
 ok(real.length===0,'no page errors ('+real.length+') '+real.slice(0,3).join(' // '));
 // injected inline handler must be blocked
 const blocked=await pg.evaluate(()=>{window.__x=0;const d=document.createElement('div');d.innerHTML='<img src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" onload="window.__x=1">';document.body.appendChild(d);return new Promise(r=>setTimeout(()=>r(window.__x),300))});
 ok(blocked===0,'injected inline onload handler is blocked by CSP');
 console.log(out.join('\n'));await b.close();srv.close();process.exit(out.some(l=>l.startsWith('FAIL'))?1:0)});
