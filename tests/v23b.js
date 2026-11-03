// Project records must stay valid: features.json parses, has unique ids, allowed statuses, and every "passing" feature names a verification.
const fs=require('fs'),path=require('path');
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
let f=null,err='';try{f=JSON.parse(fs.readFileSync(path.join(__dirname,'..','features.json'),'utf8'))}catch(e){err=e.message}
ok(!!f,'features.json is valid JSON'+(err?': '+err:''));
if(f){
 const ids=f.features.map(x=>x.id);
 ok(new Set(ids).size===ids.length,'feature ids are unique ('+ids.length+')');
 ok(f.features.every(x=>x.id&&x.name&&['passing','untested','todo','in-progress'].includes(x.status)),'every feature has an id, a name and a status of passing, untested, in-progress or todo');
 ok(f.features.filter(x=>x.status==='passing').every(x=>x.verify&&x.verify.length>8),'every passing feature says how it was verified');
 ok(/^\d+\.\d+\.\d+$/.test(f.version),'version is semver-like ('+f.version+')');
}
ok(fs.existsSync(path.join(__dirname,'..','PROGRESS.md'))&&fs.readFileSync(path.join(__dirname,'..','PROGRESS.md'),'utf8').length>2000,'PROGRESS.md exists');
console.log(fails?'FAILED':'ALL PASS');process.exit(fails?1:0);
