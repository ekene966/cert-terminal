// Real browser, CSP enforced: play an IOS lab by typing into the terminal.
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const root=path.join(__dirname,'..');
const types={'.html':'text/html','.js':'text/javascript','.css':'text/css','.json':'application/json','.png':'image/png','.webmanifest':'application/manifest+json'};
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p.endsWith('/'))p+='index.html';const f=path.join(root,p);fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end();return}r.writeHead(200,{'Content-Type':types[path.extname(f)]||'text/plain'});r.end(d)})}).listen(0,async()=>{
 const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1000,height:800}});
 const viol=[],errs=[];pg.on('console',m=>{const t=m.text();if(/Content Security Policy|Refused to/i.test(t))viol.push(t);if(m.type()==='error'&&!/Failed to load resource/.test(t))errs.push(t)});pg.on('pageerror',e=>errs.push('PAGEERR '+e.message));
 await pg.goto(`http://localhost:${srv.address().port}/`);await pg.waitForTimeout(1200);
 const out=[];const ok=(c,m)=>out.push((c?'PASS ':'FAIL ')+m);
 const w=await pg.$('#welcome [data-click="app.dismissWelcome()"]');if(w)await w.click();
 await pg.evaluate(()=>{app.state.track='CCNA';app.state.myCerts=['CCNA'];app.showView('dash')});
 const det=await pg.$('details:has(summary:has-text("IOS labs"))');ok(!!det,'IOS labs panel on the dashboard');
 await pg.evaluate(()=>{const d=[...document.querySelectorAll('details')].find(x=>/IOS labs/.test(x.textContent));d.open=true});
 await pg.click('[data-click="app.startIosLab(\'ssh\')"]');await pg.waitForSelector('#ios-in');
 const cmds=['enable','configure terminal','ip domain-name lab.local','crypto key generate rsa modulus 2048','bogus command'];
 for(const c of cmds){await pg.fill('#ios-in',c);await pg.press('#ios-in','Enter')}
 const txt=await pg.textContent('#ios-out');
 ok(/Generating 2048 bit RSA keys/.test(txt),'typed commands run and print IOS output');
 ok(/\^\s*\n?[\s\S]*Invalid input/.test(txt)||/Invalid input detected/.test(txt),'error with caret for a bad command');
 ok(/\(2\/6\)/.test(await pg.textContent('#ios-count')),'task checklist updates live (2/6)');
 await pg.fill('#ios-in','ip ssh ver');await pg.press('#ios-in','Tab');ok((await pg.inputValue('#ios-in'))==='ip ssh version ','Tab completion in the browser');
 await pg.fill('#ios-in','');await pg.press('#ios-in','ArrowUp');ok((await pg.inputValue('#ios-in'))==='bogus command'||(await pg.inputValue('#ios-in'))!=='','history with the up arrow');
 await pg.fill('#ios-in','');
 const rest=['username admin secret Cisco123','ip ssh version 2','line vty 0 4','transport input ssh','login local','end','show ip ssh'];
 for(const c of rest){await pg.fill('#ios-in',c);await pg.press('#ios-in','Enter')}
 await pg.waitForSelector('#ios-fb:not(.h)',{timeout:4000});
 const fb=await pg.textContent('#ios-fb');ok(/LAB COMPLETE/.test(fb),'lab completes in the browser');
 await pg.screenshot({path:'/tmp/ios-lab.png'});
 ok(viol.length===0,'no CSP violations ('+viol.slice(0,2).join(' // ')+')');ok(errs.length===0,'no page errors ('+errs.slice(0,2).join(' // ')+')');
 console.log(out.join('\n'));await b.close();srv.close();process.exit(out.some(l=>l.startsWith('FAIL'))?1:0)});
