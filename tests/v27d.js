const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
setTimeout(async()=>{const w=dom.window,a=w.eval('app'),s=a.state;
 const E=w.eval,toasts=[];E('window.__t=[];toast=function(m){window.__t.push(m)}');
 s.track='Security+';s.xp=500;s.completed=7;a.save();
 const dump=()=>JSON.stringify(Object.keys(w.localStorage).sort().map(k=>[k,w.localStorage.getItem(k)]));
 const imp=async obj=>{const txt=typeof obj==='string'?obj:JSON.stringify(obj);E('window.__t.length=0');
   a.importData({target:{files:[new w.File([txt],'x.json')],value:''}});await new Promise(r=>setTimeout(r,150));return E('window.__t').slice()};
 const dash=()=>{try{a.renderDash();return w.document.getElementById('v-dash').textContent.length>20}catch(e){return 'threw: '+e.message}};
 const good=a.snapshot();
 // 1. hostile-but-recoverable save: null track, junk rows everywhere
 let t=await imp({...good,xp:900,track:null,myCerts:['Security+','Security+'],sr:{a:null,b:{due:'x',data:{}},ok:{id:'ok',kind:'mcq',box:'n',due:'2026-01-01',data:{question:'q',options:['a','b'],correctIndex:0}}},domains:{Threats:'x',Concepts:{correct:3,total:4}},hist:{'2026-01-01':{n:2,c:1},bad:null},exams:[null,{track:'Security+',pct:'high'}],lv:{a:'z',b:2},examDates:{'Security+':'someday'},log:[null,{d:'2026-01-01',m:'daily',p:80,x:5}]});
 ok(a.state.xp===900&&a.state.track==='Mixed'&&a.state.myCerts.join()==='Security+','null track becomes Mixed; duplicate myCerts collapsed; import applied ('+t.join('|')+')');
 ok(Object.keys(a.state.sr).join()==='ok'&&a.state.sr.ok.box===0&&Object.keys(a.state.domains).join()==='Concepts'&&Object.keys(a.state.hist).join()==='2026-01-01'&&a.state.exams.length===0&&Object.keys(a.state.examDates).length===0,'junk rows dropped, good rows kept');
 ok(dash()===true,'dashboard renders after importing it (no exception)');
 // other views that read the same data
 let v='';try{a.renderCov();a.showView('dash');v='ok'}catch(e){v=e.message}ok(v==='ok','coverage view renders after import ('+v+')');
 // 2. rejections leave memory AND storage untouched
 const before=JSON.stringify(a.state),stored=dump();
 for(const [n,obj,re] of [['unknown cert in myCerts',{...good,myCerts:['Fake+']},/unknown certification/],['non-string cert',{...good,myCerts:[5]},/unknown certification/],['myCerts not a list',{...good,myCerts:'Security+'},/myCerts/],['unknown track',{...good,track:'Nope'},/unknown track/],['future version',{...good,v:4},/newer version/],['sr is a list',{...good,sr:[]},/"sr"/],['not JSON','{oops',/not valid JSON/],['array',[1,2],/not a CERT/]]){
   t=await imp(obj);ok(t.some(m=>re.test(m)),'rejected: '+n+' ('+(t[0]||'no message')+')');
   ok(JSON.stringify(a.state)===before&&dump()===stored,'  state in memory and in storage unchanged after: '+n);
 }
 ok(dash()===true,'dashboard still renders after the rejections');
 console.log(fails?'FAILS '+fails:'ALL PASS');
},2500);
