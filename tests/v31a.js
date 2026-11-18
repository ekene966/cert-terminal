// Link-preview image: tags present with an absolute URL, the PNG is 1200x630 and ships in the web build, marketing/ does not.
const fs=require('fs'),path=require('path');const root=path.join(__dirname,'..');
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
const html=fs.readFileSync(path.join(root,'index.html'),'utf8'),build=fs.readFileSync(path.join(root,'tools','build-web.js'),'utf8');
const png=fs.readFileSync(path.join(root,'og-preview.png'));
ok(png.slice(1,4).toString()==='PNG'&&png.readUInt32BE(16)===1200&&png.readUInt32BE(20)===630,'og-preview.png is a 1200x630 PNG');
ok(png.length<400000,'og-preview.png is under 400 KB ('+Math.round(png.length/1024)+' KB)');
ok(/property="og:image" content="https:\/\/[^"]+\/og-preview\.png"/.test(html)&&/name="twitter:image" content="https:\/\/[^"]+\/og-preview\.png"/.test(html),'og:image and twitter:image use an absolute URL');
ok(/name="twitter:card" content="summary_large_image"/.test(html)&&/property="og:title"/.test(html)&&/property="og:description"/.test(html)&&/name="description"/.test(html),'title, description and card tags are present');
ok(/og-preview\.png/.test(build),'the web build copies og-preview.png');
ok(!/marketing/.test(build),'marketing/ is not deployed');
console.log(fails?'FAILS '+fails:'ALL PASS');process.exit(fails?1:0);
