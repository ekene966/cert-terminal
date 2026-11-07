// Runs every test file. Builds the single-file copy first (tools/single.py) because the jsdom tests load that.
// Usage: npm test   (needs: node 20+, python3, npm i for jsdom; the browser test also needs playwright and is skipped without it)
const {spawnSync}=require('child_process'),fs=require('fs'),path=require('path'),os=require('os');
const root=path.join(__dirname,'..');
const out=fs.mkdtempSync(path.join(os.tmpdir(),'ct-single-'));
let r=spawnSync('python3',[path.join(root,'tools','single.py'),root,out],{stdio:'inherit'});
if(r.status!==0){console.error('single-file build failed');process.exit(1)}
const env={...process.env,CT_SINGLE:out};
const files=fs.readdirSync(__dirname).filter(f=>/^(r11_|v\d\d|content11|soak|ios-sim|pbq-secplus).*\.js$/.test(f)).sort();
let bad=0;
spawnSync('node',[path.join(root,'tools','check_globals.js')],{stdio:'inherit'}).status&&bad++;
for(const f of files){
  const p=spawnSync('node',[path.join(__dirname,f)],{env,encoding:'utf8',timeout:300000});
  const lines=(p.stdout||'').split('\n'),pass=lines.filter(l=>l.startsWith('PASS')).length,fail=lines.filter(l=>l.startsWith('FAIL'));
  const failed=p.status!==0||fail.length>0;
  console.log((failed?'FAIL ':'ok   ')+f+'  ('+pass+' passed'+(fail.length?', '+fail.length+' failed':'')+')');
  if(failed){bad++;fail.slice(0,5).forEach(l=>console.log('   '+l));if(!fail.length)console.log('   '+((p.stderr||'')+'').split('\n').slice(0,3).join('\n   '))}
}
{ // proxy Worker (sync conflict handling, Durable Object path); plain node, no browser
  const p=spawnSync('node',[path.join(root,'proxy','test-proxy.mjs')],{encoding:'utf8',timeout:120000}),l=(p.stdout||'').split('\n'),f=l.filter(x=>x.startsWith('FAIL'));
  console.log((f.length||p.status?'FAIL ':'ok   ')+'proxy/test-proxy.mjs  ('+l.filter(x=>x.startsWith('PASS')).length+' passed)');if(f.length||p.status){bad++;f.forEach(x=>console.log('   '+x))}
}
let hasPw=true;try{require.resolve('playwright')}catch(e){hasPw=false}
if(hasPw){
  for(const name of ['e2e-csp.cjs','e2e-ios.cjs','e2e-offline.cjs','e2e-responsive.cjs','e2e-icons.cjs','e2e-a11y.cjs','e2e-multi.cjs','e2e-profiles.cjs']){
    const p=spawnSync('node',[path.join(__dirname,name)],{encoding:'utf8',timeout:180000});
    const l=(p.stdout||'').split('\n');const f=l.filter(x=>x.startsWith('FAIL'));
    console.log((f.length||p.status?'FAIL ':'ok   ')+name+'  (real browser, CSP enforced: '+l.filter(x=>x.startsWith('PASS')).length+' passed)');
    if(f.length||p.status){bad++;f.forEach(x=>console.log('   '+x))}
  }
}else console.log('skip browser tests (playwright not installed)');
console.log(bad?'\n'+bad+' FAILED':'\nall passed');process.exit(bad?1:0);
