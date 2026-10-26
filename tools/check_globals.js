// Fails if two js/*.js files declare the same top-level name or app method, or if sw.js SHELL misses a js file.
const fs=require('fs'),path=require('path');
const root=path.join(__dirname,'..'),dir=path.join(root,'js');
const files=fs.readdirSync(dir).filter(f=>f.endsWith('.js')).sort();
const seen={},dups=[];
for(const f of files){
  const src=fs.readFileSync(path.join(dir,f),'utf8');let depth=0;
  for(const l of src.split('\n')){
    if(depth===0){const m=l.match(/^(?:async\s+)?(?:function\*?|const|let|var|class)\s+([A-Za-z_$][\w$]*)/);
      if(m){if(seen[m[1]]&&seen[m[1]]!==f)dups.push(`${m[1]}: ${seen[m[1]]} and ${f}`);seen[m[1]]=f}}
    for(const c of l.replace(/'(?:[^'\\]|\\.)*'|"(?:[^"\\]|\\.)*"|`(?:[^`\\]|\\.)*`|\/\/.*$/g,'')){if(c==='{')depth++;else if(c==='}')depth--}
  }
}
const meth={};
for(const f of files.filter(f=>/^1[0-8]-app/.test(f))){
  const src=fs.readFileSync(path.join(dir,f),'utf8');
  for(const m of src.matchAll(/^  (?:async\s+)?([A-Za-z_]\w*)\([^)]*\)\s*\{/gm)){
    if(meth[m[1]]&&meth[m[1]]!==f)dups.push(`app.${m[1]}: ${meth[m[1]]} and ${f}`);meth[m[1]]=f}
}
const sw=fs.readFileSync(path.join(root,'sw.js'),'utf8');
for(const f of files)if(!sw.includes('./js/'+f))dups.push('sw.js SHELL missing '+f);
console.log(dups.length?'FAIL\n'+dups.join('\n'):'OK: no duplicate globals or app methods; sw.js lists every js file');
process.exit(dups.length?1:0);
