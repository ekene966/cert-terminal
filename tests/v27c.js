const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
setTimeout(async()=>{const w=dom.window,a=w.eval('app'),s=a.state;
 const E=w.eval,txt=()=>w.document.getElementById('off-status').textContent,files=['a.json','b.json','c.json'];
 Object.defineProperty(w.navigator,'serviceWorker',{value:{controller:{}},configurable:true});
 const have=new Set(['a.json','b.json','c.json']),got=[];
 w.caches={match:async u=>have.has(String(u).replace('./content/',''))?{}:undefined};
 w.fetch=async u=>{u=String(u);if(u.endsWith('manifest.json'))return{ok:true,json:async()=>({files:files.concat(['../evil.json'])})};got.push(u);return{ok:u!=='./content/c.json'||have.has('c.json'),status:200}};
 await a.renderOffline();ok(/All 3 question files are stored/.test(txt())&&!w.document.querySelector('#off-status [data-click="app.offRetry()"]'),'all content cached: confirms offline study, no retry button (unsafe manifest names ignored)');
 have.delete('b.json');have.delete('c.json');await a.renderOffline();
 ok(/NOT fully stored/.test(txt())&&/1 of 3/.test(txt()),'missing content is reported separately from the app shell');
 ok(!!w.document.querySelector('#off-status [data-click="app.offRetry()"]'),'retry button shown');
 await a.offRetry();ok(got.includes('./content/b.json')&&got.includes('./content/c.json')&&!got.includes('./content/a.json'),'retry fetches only the missing files');
 ok(/NOT fully stored/.test(txt()),'status still shows missing after a failed retry (c.json 404s, nothing cached)');
 have.add('b.json');have.add('c.json');await a.renderOffline();ok(/All 3/.test(txt()),'status clears once the files are cached');
 w.fetch=async()=>{throw new Error('offline')};await a.renderOffline();ok(/Could not check/.test(txt()),'unknown state (no manifest reachable) is stated, not shown as success');
 // manifest formats: v2 objects (the real one), empty, garbage; same parser in the service worker

 let MAN;w.fetch=async u=>String(u).endsWith('manifest.json')?{ok:true,json:async()=>MAN}:{ok:true,status:200};
 MAN={v:2,files:files.map(f=>({file:f,cert:'X',core:false,q:1})).concat([{file:'../x.json'},null,{cert:'no file'}])};
 have.clear();files.forEach(f=>have.add(f));let oc=await a.offContent();ok(oc&&oc.total===3&&oc.missing.length===0,'v2 object manifest: 3 valid entries counted, unsafe/blank ones ignored');
 have.delete('c.json');oc=await a.offContent();ok(oc.total===3&&oc.missing.join()==='c.json','v2 manifest: a missing file is detected');
 for(const [n,m] of [['empty files list',{v:2,files:[]}],['no files field',{v:2}],['garbage',{files:'nope'}],['only unsafe names',{files:[{file:'../a.json'},'x/y.json']}],['null',null]]){MAN=m;ok(await a.offContent()===null,'invalid manifest ('+n+') is unknown, not ready');}
 MAN={files:[]};await a.renderOffline();ok(!/stored: study works offline/.test(txt())&&/Could not check/.test(txt()),'empty manifest never shows the offline-ready line');
 const swSrc=fs.readFileSync(require('path').join(__dirname,'..','sw.js'),'utf8'),mf=new Function(swSrc.slice(swSrc.indexOf('function manifestFiles'),swSrc.indexOf("self.addEventListener('install'"))+';return manifestFiles')();
 ok(mf({files:['a.json','../b.json']}).join()==='a.json'&&mf({v:2,files:[{file:'a.json'},{file:'b.json'},{file:'../c.json'},null,{}]}).join()==='a.json,b.json'&&mf({}).length===0&&mf(null).length===0&&mf({files:{}}).length===0,'service worker precache list: v1 strings, v2 objects, junk all handled');
 console.log(fails?'FAILS '+fails:'ALL PASS');
},1500);
