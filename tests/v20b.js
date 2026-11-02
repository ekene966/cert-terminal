const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}})
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
setTimeout(()=>{const w=dom.window,E=w.eval,D=w.document;
 // ---- Pyodide integrity decision
 const chk=E('pyCheck');
 ok(chk('a.js','h1',{'a.js':'h1'},'')==='ok','matching pin accepted');
 ok(chk('a.js','h2',{'a.js':'h1'},'h2')==='bad','pin mismatch rejected even if the remembered hash matches');
 ok(chk('b.js','h1',{},'')==='new','unpinned first sight is remembered');
 ok(chk('b.js','h1',{},'h1')==='ok','unpinned later load matching the remembered hash accepted');
 ok(chk('b.js','h9',{},'h1')==='bad','unpinned later load that differs is rejected');
 ok(chk('__proto__','x',{},'')==='new'||chk('__proto__','x',{},'')==='bad','prototype-key names do not crash the check');
 ok(chk('constructor','h',{},'')==='new','inherited property names are not treated as pins');
 const src=fs.readFileSync(__dirname+'/../js/07-pyodide.js','utf8');
 ok(/if\(err&&err\.integrity\)throw err/.test(src),'integrity failure never falls back to the unchecked network path');
 // ---- XSS fuzz on the render helpers
 const payloads=['<script>alert(1)</script>','<img src=x onerror=alert(1)>','"><svg onload=alert(1)>','<a href="javascript:alert(1)">x</a>','</pre><script>alert(1)</script>','`<img src=x onerror=1>`','**<b onclick=1>x</b>**','# <iframe src=//evil></iframe>','- <object data=x>',"```\n<script>alert(1)</script>\n```",'&lt;script&gt;','<math><mtext></form><form><mglyph><svg><mtext><textarea><a title="</textarea><img src onerror=alert(1)>">','<style>@import "//evil"</style>','‮<img src=x onerror=1>'];
 const bad=el=>{if(el.querySelector('script,img,svg,iframe,object,embed,style,form,math,link,meta,base'))return true;
  for(const n of el.querySelectorAll('*')){for(const a of n.attributes){if(/^on/i.test(a.name))return true;if(/^(href|src|xlink:href|action|formaction)$/i.test(a.name)&&/^\s*javascript:/i.test(a.value))return true}}return false};
 let leaks=[];
 for(const p of payloads){
  for(const [name,f] of [['esc',E('esc')],['md',E('md')],['qHtml',E('qHtml')]]){
   const d=D.createElement('div');d.innerHTML=f(p);if(bad(d))leaks.push(name+':'+p.slice(0,30));
  }
 }
 ok(leaks.length===0,'esc, md and qHtml neutralise '+payloads.length+' XSS payloads'+(leaks.length?' LEAKS: '+leaks.join(' | '):''));
 // ---- malicious pack: parsed text must still render safely
 const pk=JSON.stringify({format:'cert-terminal-pack',version:1,name:'<img src=x onerror=1>',questions:[{type:'mcq',domain:'Concepts',question:payloads[1]+' Which is right?',options:[payloads[0],payloads[2],payloads[3],payloads[4]],correctIndex:0,explanation:payloads[5]}]});
 let parsed=null,err='';try{parsed=E('packParse')(pk,{track:'Security+'})}catch(e){err=e.message}
 ok(parsed!==null||/invalid|unknown|format|domain|track/i.test(err),'malicious pack is parsed or rejected, never executed ('+(err||'parsed')+')');
 if(parsed){const q=(parsed.mcq||parsed.questions||[])[0];if(q){const d=D.createElement('div');d.innerHTML=E('qHtml')(q.q||q.question)+(q.o||q.options||[]).map(o=>'<i>'+E('esc')(o)+'</i>').join('');ok(!bad(d),'rendered pack question contains no active HTML')}}
 // ---- CSP still strict on script sources
 const csp=(html.match(/Content-Security-Policy"\s+content="([^"]*)"/)||[])[1]||'';
 ok(!/script-src[^;]*'unsafe-inline'/.test(csp)&&!/'unsafe-eval'/.test(csp),'CSP has no unsafe-inline or unsafe-eval for scripts');
 ok(/object-src 'none'/.test(csp)&&/base-uri 'none'/.test(csp)&&/form-action 'none'/.test(csp),'object-src, base-uri and form-action locked');
 console.log(fails?'FAILED':'ALL PASS');process.exit(fails?1:0)},500);
