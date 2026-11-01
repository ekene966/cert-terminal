// Added certs (A+): content loads on demand, offline daily works from loaded file content, setup groups by vendor
const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';
const html=fs.readFileSync(B+'index.html','utf8');
const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)process.exitCode=1};
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u)=>{const p=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(p))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(p,'utf8'))}}}});
const w=dom.window;
setTimeout(async()=>{try{
 const app=w.eval('app');
 for(const tr of ['A+ Core 1','A+ Core 2','Network+','AZ-900','AWS SAA','CySA+','CCNA Cyber','CCNP ENCOR','CCNA Auto','CCST Net','AWS DVA','AWS CloudOps','AWS AIF','AZ-104','SC-900','SC-300','AZ-305']){
  app.state.track=tr;app.state.cached=null;app.state.completed=0;app.state.lastActive='';
  await app.ensureContent();
  const n=w.eval(`MCQ_BANK.filter(m=>SHORT2CERT[m.d]===${JSON.stringify(tr)}).length`);
  const mq=JSON.parse(fs.readFileSync(B+'content/manifest.json','utf8')).files.find(f=>f.cert===tr).q;ok(n===mq&&n>=500,tr+' every built question loads (no hash-collision rejects): '+n+'/'+mq);
  const units=w.eval(`unitsFor(${JSON.stringify(tr)})`);ok(units.length>=4,tr+' units '+units.length);
  let bad=0;for(const u of units){const st=w.eval(`offlineDaily(${JSON.stringify(u)},[])`);if(st.length!==6||st[5].type!=='write'||st.some(x=>!x))bad++}
  ok(bad===0,tr+' offline daily builds for every unit');
  await app.startDaily();ok(app.session&&app.session.active&&app.session.steps.length===6,tr+' daily starts');
  if(app.session&&app.session.active)app.pauseSession();
 }
 app.openSetup();const d=w.document;
 const vendors=[...d.querySelectorAll('#welcome-box details.su-v summary b')].map(x=>x.textContent).filter(x=>/^(CompTIA|Cisco|AWS|Microsoft|ISC2)$/.test(x));
 ok(vendors.join()==='CompTIA,Cisco,AWS,Microsoft,ISC2','setup groups certs by vendor: '+vendors.join());
 ok(d.querySelectorAll('.su-cert').length===JSON.parse(fs.readFileSync(B+'content/manifest.json','utf8')).files.length,'every cert listed');
}catch(e){ok(false,'exception '+e.stack)}process.exit(process.exitCode||0)},800);
