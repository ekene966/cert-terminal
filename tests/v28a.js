// js/39-pbq-more.js: every added performance-based question must validate, be solvable, and score correctly.
const fs=require('fs'),vm=require('vm'),path=require('path');
const dir=path.join(__dirname,'..','js');
const ctx={window:{},document:{},console,localStorage:{getItem(){return null},setItem(){}}};vm.createContext(ctx);
const load=f=>vm.runInContext(fs.readFileSync(path.join(dir,f),'utf8'),ctx,{filename:f});
let f=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)f++};
try{['01-util.js','02-syllabus.js','08-pbq.js','24-pbq-secplus.js'].forEach(load)}catch(e){ok(false,'could not load engine: '+e.message);process.exit(1)}
const before=vm.runInContext('PBQ_BANK.length',ctx);load('39-pbq-more.js');
const E=x=>vm.runInContext(x,ctx),all=E('PBQ_BANK.slice(0)'),added=all.slice(before);
const certOf=d=>E(`(DOMAINS.find(x=>x.short===${JSON.stringify(d)})||{}).cert`);
const byCert={};added.forEach(p=>{const c=certOf(p.domain);byCert[c]=(byCert[c]||0)+1});
ok(added.length>=40,added.length+' PBQs added ('+JSON.stringify(byCert)+')');
ok((byCert['CCNA']||0)>=20&&(byCert['CISSP']||0)>=8&&(byCert['Linux+']||0)>=8&&(byCert['AWS CCP']||0)>=6,'CCNA 20+, CISSP 8+, Linux+ 8+, AWS CCP 6+');
const titles=new Set(all.slice(0,before).map(p=>p.title)),V=E('validatePbq'),score=E('pbqScore'),init=E('pbqInit');
for(const p of added){
  let err=null;try{V(p)}catch(e){err=e.message}
  ok(!err,'valid: '+p.title+(err?' ('+err+')':''));
  ok(!!certOf(p.domain),'known domain '+p.domain+' for '+p.title);
  ok(!titles.has(p.title),'unique title: '+p.title);titles.add(p.title);
  ok(p.why&&p.why.length>=30&&p.why.length<=600,'explanation present and short: '+p.title);
  if(p.kind==='match'){
    ok(score(p,p.answer).score===1,'perfect match scores 100%: '+p.title);
    ok(score(p,p.items.map(()=>-1)).score<1,'blank match is not full marks: '+p.title);
    const rot=p.answer.map((a,i)=>(a+1)%p.choices.length);ok(score(p,rot).score<1,'wrong match is not full marks: '+p.title);
    ok(new Set(p.answer).size===p.answer.length,'each item has its own choice: '+p.title);
    ok(p.choices.length>=p.items.length,'enough choices: '+p.title);
  }else if(p.kind==='order'){
    const right=p.items.map((_,i)=>i);ok(score(p,right).score===1,'correct order scores 100%: '+p.title);
    ok(score(p,[...right].reverse()).score<1,'reversed order is not full marks: '+p.title);
    let solvedAtStart=0;for(let i=0;i<50;i++){const v=init(p).v;if(v.every((x,k)=>x===k))solvedAtStart++}ok(solvedAtStart===0,'never starts already solved: '+p.title);
  }else if(p.kind==='fw'){
    const ref=p.packets.filter(x=>x.expect==='allow').map(x=>({act:'allow',src:x.src,dst:x.dst,proto:x.proto,port:x.port}));
    ok(ref.length<=p.maxRules&&score(p,ref).score===1,'reference ruleset ('+ref.length+' of '+p.maxRules+' rules) scores 100%: '+p.title);
    ok(score(p,[{act:'allow',src:'any',dst:'any',proto:'any',port:'any'}]).score<1,'allow-everything is not full marks: '+p.title);
    ok(score(p,[]).score<1,'empty list is not full marks: '+p.title);
    ok(p.packets.filter(x=>x.hidden).length>=2,'has hidden test packets: '+p.title);
  }
  let r='';try{r=E('pbqBody')(p,{v:init(p).v,t:false},false)}catch(e){r='threw '+e.message}ok(typeof r==='string'&&r.length>20,'renders: '+p.title);
}
// the practice pool for each cert grew, and CCNA exams can draw the new items
const pool=t=>E(`pbqPoolFor(${JSON.stringify(t)},[]).length`),pre=t=>all.slice(0,before).filter(p=>certOf(p.domain)===t).length;
for(const t of ['CCNA','CISSP','Linux+','AWS CCP'])ok(pool(t)===pre(t)+byCert[t],t+' practice pool grew from '+pre(t)+' to '+pool(t));
console.log(f?'FAILS '+f:'ALL PASS');process.exit(f?1:0);
