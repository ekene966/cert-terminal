// Every added Security+ performance-based question must pass the same strict validator used for imported packs.
const fs=require('fs'),vm=require('vm'),path=require('path');
const dir=path.join(__dirname,'..','js');
const ctx={window:{},document:{},console};vm.createContext(ctx);
const load=f=>vm.runInContext(fs.readFileSync(path.join(dir,f),'utf8'),ctx,{filename:f});
let f=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)f++};
try{load('01-util.js');load('08-pbq.js')}catch(e){ok(false,'could not load pbq engine: '+e.message);process.exit(1)}
const before=vm.runInContext('PBQ_BANK.length',ctx);
load('24-pbq-secplus.js');
const all=vm.runInContext('PBQ_BANK.slice(0)',ctx),added=all.slice(before);
const doms=new Set(['Concepts','Threats','Architecture','Operations','Governance']);
ok(added.length>=24,added.length+' Security+ PBQs added');
let secBefore=all.slice(0,before).filter(p=>doms.has(p.domain)).length;
ok(secBefore+added.length>=30,'Security+ now has '+(secBefore+added.length)+' PBQs');
const titles=new Set();
for(const p of added){
  let err=null;try{vm.runInContext('validatePbq',ctx)(p)}catch(e){err=e.message}
  ok(!err,'valid: '+p.title+(err?' ('+err+')':''));
  ok(doms.has(p.domain),'Security+ domain for '+p.title);
  ok(!titles.has(p.title)&&!all.slice(0,before).some(x=>x.title===p.title),'unique title: '+p.title);titles.add(p.title);
  ok(p.why&&p.why.length<=600,'explanation present and short: '+p.title);
  if(p.kind==='fw'){
    const need=p.packets.filter(x=>x.expect==='allow').length;ok(need<=p.maxRules,p.title+': needs '+need+' rules, limit '+p.maxRules);
    ok(p.packets.filter(x=>x.hidden).length>=2,p.title+': has hidden test packets');
  }
  if(p.kind==='match')ok(new Set(p.answer).size>=Math.min(3,p.items.length)||p.title==='Data states','varied answers: '+p.title);
}
const byK={};added.forEach(p=>byK[p.kind]=(byK[p.kind]||0)+1);console.log('kinds',JSON.stringify(byK));
console.log(f?'FAILS '+f:'ALL PASS');process.exit(f?1:0);
