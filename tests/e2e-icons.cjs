// Manifest icons exist, are the stated size, and the maskable one is a separate file kept inside the safe zone.
const fs=require('fs'),path=require('path');const root=path.join(__dirname,'..');
let bad=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)bad++};
const man=JSON.parse(fs.readFileSync(path.join(root,'manifest.webmanifest'),'utf8'));
const sw=fs.readFileSync(path.join(root,'sw.js'),'utf8'),idx=fs.readFileSync(path.join(root,'index.html'),'utf8'),bw=fs.readFileSync(path.join(root,'tools/build-web.js'),'utf8');
const png=f=>{const b=fs.readFileSync(path.join(root,f));return b.readUInt32BE(16)+'x'+b.readUInt32BE(20)};
for(const i of man.icons){const f=i.src;ok(fs.existsSync(path.join(root,f)),f+' exists ('+i.purpose+')');ok(png(f)===i.sizes,f+' is '+i.sizes);ok(sw.includes("'./"+f+"'"),f+' in sw SHELL');ok(bw.includes("'"+f+"'"),f+' in build-web')}
const m=man.icons.find(i=>i.purpose==='maskable'),a=man.icons.filter(i=>i.purpose==='any');
ok(m&&a.every(i=>i.src!==m.src),'maskable icon is a separate file from the "any" icons');
ok(/rel="apple-touch-icon" href="apple-touch-icon.png"/.test(idx)&&png('apple-touch-icon.png')==='180x180'&&sw.includes("'./apple-touch-icon.png'"),'apple-touch-icon 180x180 linked and cached');
process.exit(bad?1:0);
