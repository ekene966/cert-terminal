const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
setTimeout(()=>{const w=dom.window,a=w.eval('app'),s=a.state;let err=0;
 const bank=w.eval("MCQ_BANK.filter(m=>m.cp)");
 bank.forEach((m,i)=>{try{a.recQ(m.q,i%3?1:0)}catch(e){err++}});
 for(const t of ['Mixed','Security+','CCNA','AWS CCP','Linux+','CISSP']){s.track=t;try{a.showView('cov');a.showView('dash')}catch(e){err++;console.log(t,e.message)}}
 a.save();console.log('answered',bank.length,'errors',err,'state KB',Math.round(w.localStorage.getItem('certTerminalState').length/1024),'misses',a.missedIds().length);
 process.exit(0)},900);
