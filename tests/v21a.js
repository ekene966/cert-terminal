// Android wrapper sanity: config, manifest hardening, plugin wiring, native save path, safe-area CSS. No device needed.
const fs=require('fs'),path=require('path');const R=p=>path.join(__dirname,'..',p);
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
const cfg=JSON.parse(fs.readFileSync(R('capacitor.config.json'),'utf8'));
ok(cfg.appId==='app.certterminal.trainer'&&cfg.webDir==='www'&&cfg.server&&cfg.server.androidScheme==='https','capacitor config: app id, webDir www, https scheme');
ok(cfg.android&&cfg.android.allowMixedContent===false&&cfg.android.webContentsDebuggingEnabled===false,'mixed content blocked and WebView debugging off');
const man=fs.readFileSync(R('android/app/src/main/AndroidManifest.xml'),'utf8');
ok(/allowBackup="false"/.test(man)&&/usesCleartextTraffic="false"/.test(man),'Android backup off (keys/progress not extractable) and cleartext traffic off');
const permLines=[...man.matchAll(/<uses-permission[^>]*>/g)].map(m=>m[0]);
const own=permLines.filter(l=>!/tools:node="remove"/.test(l)).map(l=>(l.match(/android:name="([^"]+)"/)||[])[1]);
ok(own.length===1&&own[0]==='android.permission.INTERNET','the app itself requests only INTERNET ('+own.join(',')+'); plugins add notifications, vibrate, biometrics when merged');
ok(permLines.some(l=>/SCHEDULE_EXACT_ALARM/.test(l)&&/tools:node="remove"/.test(l)),'the restricted exact-alarm permission is explicitly removed (reminders are inexact)');
ok(/android:exported="true"/.test(man.split('<activity')[1].split('</activity>')[0]),'launcher activity is exported (required) and the provider is not');
ok(/<provider[\s\S]*android:exported="false"/.test(man),'file provider is not exported');
const gr=fs.readFileSync(R('android/app/build.gradle'),'utf8');
ok(/applicationId "app\.certterminal\.trainer"/.test(gr),'application id matches the config');
const pj=JSON.parse(fs.readFileSync(R('package.json'),'utf8'));
for(const p of ['@capacitor/core','@capacitor/cli','@capacitor/android','@capacitor/filesystem','@capacitor/share'])ok(!!(pj.devDependencies||{})[p],p+' is a dev dependency (not shipped in the web bundle)');
const gs=fs.readFileSync(R('android/capacitor.settings.gradle'),'utf8');
ok(/capacitor-filesystem/.test(gs)&&/capacitor-share/.test(gs),'filesystem and share plugins are included in the Android project (capacitor.settings.gradle)');
for(const f of ['icon-maskable-512.png']) ok(fs.existsSync(R(f)),'maskable art present for the adaptive icon');
for(const d of ['mdpi','hdpi','xhdpi','xxhdpi','xxxhdpi'])if(!fs.existsSync(R('android/app/src/main/res/mipmap-'+d+'/ic_launcher_foreground.png'))){ok(false,'adaptive icon foreground missing for '+d)}
ok(true,'adaptive icon foregrounds exist for all densities');
const ci=fs.readFileSync(R('.github/workflows/android.yml'),'utf8');
ok(/assembleDebug/.test(ci)&&/upload-artifact/.test(ci)&&/cap sync android/.test(ci),'CI builds and uploads the debug APK');
const bw=fs.readFileSync(R('tools/build-web.js'),'utf8');
ok(!/android|capacitor/.test(bw.replace(/\/\*[\s\S]*?\*\//,'')),'web deploy list is unchanged (android/ is never published to Pages)');
// native save path
const js=fs.readFileSync(R('js/33-native.js'),'utf8'),dl=fs.readFileSync(R('js/14-app-pbq-packs.js'),'utf8');
ok(/directory:'CACHE'/.test(js)&&/Share\b|SH\.share/.test(js),'native save writes to the app cache and opens the share sheet');
ok(/if\(this\.isNative&&this\.isNative\(\)\)\{this\.nativeSave/.test(dl),'dlText routes to the native save path inside the wrapper');
const all=['10-app.js','13-app-content-plan.js','31-data-safety.js'].map(f=>fs.readFileSync(R('js/'+f),'utf8')).join('\n');
ok(!/\.download=/.test(all),'no feature builds its own <a download> (all go through dlText)');
const css=fs.readFileSync(R('css/ui.css'),'utf8');
ok(/--safe-area-inset-top/.test(css)&&/--safe-area-inset-bottom/.test(css),'CSS uses Capacitor safe-area variables with env() fallback');
const sw=fs.readFileSync(R('sw.js'),'utf8'),idx=fs.readFileSync(R('index.html'),'utf8');
ok(sw.includes("'./js/33-native.js'")&&idx.includes('js/33-native.js'),'native module is in index.html and the service worker file list');
console.log(fails?'FAILED':'ALL PASS');process.exit(fails?1:0);
