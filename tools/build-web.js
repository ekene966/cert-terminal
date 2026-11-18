'use strict';
/* Copies ONLY the deploy files into www/. Never includes proxy/, packs/, content-src/, tests/, tools/, .github/. */
const fs=require('fs'),path=require('path');
const root=path.join(__dirname,'..'),out=path.join(root,'www');
const files=['index.html','sw.js','manifest.webmanifest','icon-192.png','icon-512.png','icon-maskable-512.png','apple-touch-icon.png','og-preview.png'],dirs=['css','js','content'];
fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(out,{recursive:true});
for(const f of files)fs.copyFileSync(path.join(root,f),path.join(out,f));
for(const d of dirs)fs.cpSync(path.join(root,d),path.join(out,d),{recursive:true});
/* verify every SW SHELL entry exists in www/ */
const sw=fs.readFileSync(path.join(root,'sw.js'),'utf8');
const miss=[...sw.matchAll(/'(\.\/[^']+)'/g)].map(m=>m[1]).filter(p=>p!=='./'&&!fs.existsSync(path.join(out,p)));
if(miss.length){console.error('MISSING in www/:',miss.join(', '));process.exit(1)}
console.log('www/ ready:',fs.readdirSync(out).join(' '));
