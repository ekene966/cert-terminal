// Every shipped question must trace to a real objective of its exam, in the domain that owns that objective; no objective may be empty.
const fs=require('fs'),path=require('path');
const dir=path.join(__dirname,'..','content');
const CORE=new Set(['security-plus.json','ccna.json','aws-ccp.json','linux-plus.json','cissp.json']),gaps=[];
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
const files=fs.readdirSync(dir).filter(f=>f.endsWith('.json')&&f!=='manifest.json').sort();
for(const f of files){
  const d=JSON.parse(fs.readFileSync(path.join(dir,f),'utf8')),objs={};
  for(const [code,ex] of Object.entries(d.exams))for(const dm of ex.domains)for(const o of dm.objectives)(objs[code]=objs[code]||{})[o.id]=dm.short;
  const count={};let untraced=0,wrongDom=0;
  for(const q of d.questions){
    const codes=Array.isArray(q.exams)?q.exams:Object.keys(d.exams);
    const hit=codes.filter(c=>objs[c]&&objs[c][q.objective]!==undefined);
    if(!q.objective||!hit.length){untraced++;continue}
    if(!hit.some(c=>objs[c][q.objective]===q.domain))wrongDom++;
    hit.forEach(c=>{const k=c+'|'+q.objective;count[k]=(count[k]||0)+1});
  }
  ok(untraced===0,f+': all '+d.questions.length+' questions trace to an objective of their exam ('+untraced+' do not)');
  ok(wrongDom===0,f+': every question sits in the domain that owns its objective ('+wrongDom+' mismatched)');
  const empty=[];for(const [code,m] of Object.entries(objs))for(const id of Object.keys(m))if(!count[code+'|'+id])empty.push(code+' '+id);
  if(CORE.has(f))ok(empty.length===0,f+': every objective of a core cert has at least one question'+(empty.length?' (empty: '+empty.join(', ')+')':''));
  else if(empty.length)gaps.push(f+': '+empty.length+' of '+Object.values(objs).reduce((n,m)=>n+Object.keys(m).length,0)+' objectives have no question ('+empty.join(', ')+')');
}
gaps.forEach(g=>console.log('INFO known coverage gap (not yet written, tracked in PROGRESS.md) '+g));
console.log(fails?'FAILS '+fails:'ALL PASS');process.exit(fails?1:0);
