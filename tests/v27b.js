const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
setTimeout(async()=>{const w=dom.window,a=w.eval('app'),s=a.state;
 const V=x=>{try{return{ok:a.dsValidate(JSON.parse(JSON.stringify(x)))}}catch(e){return{err:e.message}}};
 const good=a.snapshot();
 ok(!!V(good).ok,'a current snapshot validates');
 const rt=V(good).ok;ok(JSON.stringify(rt.sr)===JSON.stringify(good.sr)&&rt.xp===good.xp&&rt.track===good.track,'valid data round-trips unchanged');
 ok(/newer version/.test(V({...good,v:4}).err||''),'future version rejected with a clear message');
 ok(/too old/.test(V({...good,v:2}).err||''),'unsupported old version rejected');
 ok(/unknown track/.test(V({...good,track:'Bogus+'}).err||''),'unknown track rejected');
 ok(/not a CERT/.test(V([]).err||'')&&/not a CERT/.test(V(null).err||'')&&/not a CERT/.test(V({v:3,xp:'9'}).err||''),'non-objects and missing xp rejected');
 ok(/"sr"/.test(V({...good,sr:[]}).err||'')&&/"exams"/.test(V({...good,exams:{}}).err||''),'wrong-typed collections rejected by name');
 const n=V({...good,sr:null,log:null,exams:null,done:null}).ok;ok(n&&Array.isArray(n.log)&&Array.isArray(n.exams)&&n.sr&&typeof n.sr==='object'&&!Array.isArray(n.sr),'null collections become empty ones');
 const dirty=V({...good,sr:{a:null,b:{id:'b',due:'2026-01-01',data:{question:'q'}},c:{id:'c'}},exams:[null,{track:'CCNA',pct:70,n:10,secs:5},{track:5,pct:'x'}]}).ok;
 ok(Object.keys(dirty.sr).join()==='b'&&dirty.exams.length===1,'rows that would crash later code are dropped, good rows kept');
 // rejected restore leaves live progress untouched
 s.xp=777;a.dsBlocked=false;let msg='';try{a.applySnapshot({...good,v:9,xp:1})}catch(e){msg=e.message}
 ok(/newer version/.test(msg)&&s.xp===777&&a.state.xp===777,'applySnapshot (sync/restore path) rejects and keeps current progress');
 msg='';try{a.applySnapshot({...good,track:'Nope'})}catch(e){msg=e.message}ok(/unknown track/.test(msg)&&a.state.xp===777,'bad track via restore rejected');
 a.applySnapshot({...good,xp:55,sr:null});ok(a.state.xp===55&&a.state.sr&&typeof a.state.sr==='object','valid-after-normalising restore applies');
 // local load of a damaged save keeps the original and does not run on it
 const key=w.eval('DS_KEY');w.localStorage.setItem(key,JSON.stringify({...good,v:3,track:'Bogus+',xp:123}));
 w.localStorage.removeItem(key+'.prev');a.loadState();ok(w.localStorage.getItem(key+'.corrupt')!==null&&a.dsBlocked===true,'damaged local save: original kept as .corrupt and saving blocked');
 console.log(fails?'FAILS '+fails:'ALL PASS');
},1500);
