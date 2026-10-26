'use strict';
/* CERT//TERMINAL — question packs, exam versions, content files. Classic script: shares one global scope with the other js/*.js files (load order in index.html). */
/* ============ QUESTION PACKS ============ */
function parseCSV(t){
  const rows=[];let row=[],f='',q=false;t=String(t).replace(/^﻿/,'');
  for(let i=0;i<t.length;i++){
    const c=t[i];
    if(q){if(c==='"'){if(t[i+1]==='"'){f+='"';i++}else q=false}else f+=c}
    else if(c==='"')q=true;
    else if(c===','){row.push(f);f=''}
    else if(c==='\n'||c==='\r'){if(c==='\r'&&t[i+1]==='\n')i++;row.push(f);f='';if(row.some(x=>x.trim()))rows.push(row);row=[]}
    else f+=c;
  }
  row.push(f);if(row.some(x=>x.trim()))rows.push(row);
  return rows;
}
function resolveDomain(dom,track){
  const k=String(dom||'').trim().toLowerCase();if(!k)return null;
  const hits=DOMAINS.filter(d=>(!track||d.cert===track)&&(d.short.toLowerCase()===k||d.id.toLowerCase()===k||d.title.toLowerCase()===k));
  return hits.length===1?hits[0]:null;
}
function packMcq(r,track0,seen){
  const track=String(r.track||track0||'').trim();
  if(track&&!TRACK_META[track])throw new Error('unknown track "'+track+'"');
  const d=resolveDomain(r.domain,track);
  if(!d)throw new Error('unknown domain "'+(r.domain||'')+'" (valid: '+DOMAINS.filter(x=>!track||x.cert===track).map(x=>x.short).join(', ')+')');
  const q=String(r.question||'').trim();if(q.length<10||q.length>500)throw new Error('question must be 10-500 characters');
  const o=(Array.isArray(r.options)?r.options:[]).map(x=>String(x??'').trim());
  if(o.length!==4||o.some(x=>!x||x.length>300))throw new Error('needs exactly 4 non-empty options (max 300 characters each)');
  if(new Set(o.map(x=>x.toLowerCase())).size!==4)throw new Error('the 4 options must be different');
  let a=r.correctIndex;
  if(a===undefined&&r.correct!==undefined){const c=String(r.correct).trim().toUpperCase();a='ABCD'.includes(c)&&c.length===1?'ABCD'.indexOf(c):(/^[1-4]$/.test(c)?+c-1:-1)}
  if(!Number.isInteger(a)||a<0||a>3)throw new Error('correct answer must be A, B, C or D');
  const why=String(r.explanation||'').trim();if(!why)throw new Error('explanation is required');if(why.length>800)throw new Error('explanation is over 800 characters');
  const id=bankId(q);if(seen.has(id))throw new Error('duplicate of an existing question');seen.add(id);
  const wr=Array.isArray(r.wrong)?r.wrong:[];
  const ob=/^\d{1,2}\.\d{1,2}$/.test(String(r.objective||'').trim())?String(r.objective).trim():'',rf=/^https:\/\/[^\s"'<>]{4,200}$/.test(String(r.ref||'').trim())?String(r.ref).trim():'';
  const out={d:d.short,q,o,a,why,w:o.map((_,i)=>i===a?'':String(wr[i]||'').slice(0,400))};
  if(ob)out.ob=ob;if(rf)out.rf=rf;
  return out;
}
// text -> {name, reviewed, mcq:[], pbq:[], errors:[{row,msg}]}
function packParse(text,fname,existingQ){
  const out={name:String(fname||'Pack').replace(/\.[a-z0-9]+$/i,'').slice(0,60),reviewed:false,mcq:[],pbq:[],errors:[]};
  const seen=new Set([...MCQ_BANK.map(m=>bankId(m.q)),...(existingQ||[])]);
  const seenP=new Set(PBQ_BANK.map(p=>p.title));
  const t=String(text||'').trim();
  if(!t)throw new Error('the file is empty');
  let items=[],track0='';
  if(t[0]==='{'||t[0]==='['){
    let j;try{j=JSON.parse(t)}catch(e){throw new Error('invalid JSON ('+e.message+')')}
    const list=Array.isArray(j)?j:j.questions;
    if(!Array.isArray(list))throw new Error('expected a "questions" array');
    if(!Array.isArray(j)){if(j.name)out.name=String(j.name).slice(0,60);out.reviewed=j.reviewed===true;track0=j.track||''}
    items=list;
  }else{
    const rows=parseCSV(t);if(rows.length<2)throw new Error('CSV needs a header row and at least one question');
    const norm=h=>String(h).toLowerCase().replace(/[^a-z0-9]/g,''),H=rows[0].map(norm);
    const col=(...names)=>H.findIndex(h=>names.includes(h));
    const ix={track:col('track','cert'),domain:col('domain'),question:col('question','q'),a:col('a','optiona','option1'),b:col('b','optionb','option2'),c:col('c','optionc','option3'),d:col('d','optiond','option4'),correct:col('correct','answer','correctanswer'),expl:col('explanation','why','rationale')};
    const miss=['domain','question','a','b','c','d','correct','expl'].filter(k=>ix[k]<0);
    if(miss.length)throw new Error('CSV is missing column(s): '+miss.join(', ')+'. Expected: track,domain,question,a,b,c,d,correct,explanation');
    items=rows.slice(1).map(r=>({type:'mcq',track:ix.track>=0?r[ix.track]:'',domain:r[ix.domain],question:r[ix.question],options:[r[ix.a],r[ix.b],r[ix.c],r[ix.d]],correct:r[ix.correct],explanation:r[ix.expl]}));
  }
  if(items.length>2000)throw new Error('too many questions in one pack (max 2000)');
  items.forEach((it,n)=>{
    const row=n+1;
    try{
      if(!it||typeof it!=='object')throw new Error('not an object');
      const type=String(it.type||'mcq').toLowerCase();
      if(type==='mcq')out.mcq.push(packMcq(it,track0,seen));
      else{
        const track=String(it.track||track0||'').trim(),d=resolveDomain(it.domain,track);
        if(!d)throw new Error('unknown domain "'+(it.domain||'')+'"');
        const p=validatePbq({...it,kind:type==='pbq'?it.kind:type,domain:d.short});
        if(seenP.has(p.title))throw new Error('duplicate title "'+p.title+'"');seenP.add(p.title);
        out.pbq.push(p);
      }
    }catch(e){out.errors.push({row,msg:e.message})}
  });
  return out;
}
function packExample(){
  return{format:'cert-terminal-pack',version:1,name:'Example pack',reviewed:false,track:'Security+',questions:[
    {type:'mcq',domain:'Threats',question:'A user receives an email that appears to come from the CEO asking for an urgent gift-card purchase. Which attack is this?',options:['Business email compromise','Watering hole','Rootkit','Credential stuffing'],correctIndex:0,explanation:'Impersonating an executive by email to trick staff into paying money is business email compromise, a form of phishing.',wrong:['','The attacker compromises a site the victim visits, not an email.','A rootkit hides malware on a host.','Credential stuffing replays leaked passwords against logins.']},
    {type:'match',domain:'Concepts',title:'CIA triad',scenario:'Match each property to the control that protects it.',items:['Confidentiality','Integrity','Availability'],choices:['Encryption','Hashing','Redundant power and failover'],answer:[0,1,2],why:'Encryption hides data, hashes detect change, redundancy keeps services up.'},
    {type:'order',domain:'Operations',title:'Patch rollout',scenario:'Order a safe patch rollout.',items:['Test the patch in a lab','Back up affected systems','Deploy to a pilot group','Deploy to everyone'],why:'Test first, keep a way back, pilot, then roll out widely.'},
  ]};
}

/* ============ EXAM VERSIONS & CONTENT FILES ============ */
const SEC_VERS={V8:{code:'SY0-801',w:[16,24,19,27,14],t2:'Threats, Vulnerabilities & Attacks',objectives:true},V7:{code:'SY0-701',w:[12,22,18,28,20],t2:'Threats, Vulnerabilities & Mitigations',objectives:true}};
function secCode(){return(SEC_VERS[(typeof app!=='undefined'&&app.state&&app.state.secVer)||'V8']||SEC_VERS.V8).code}
function applySecVer(v){
  const sv=SEC_VERS[v]||SEC_VERS.V8;
  ['S1','S2','S3','S4','S5'].forEach((id,i)=>{const d=DOMAINS.find(x=>x.id===id);if(d){d.w=sv.w[i];if(id==='S2')d.title=sv.t2}});
  const t='CompTIA Security+ '+sv.code;TRACK_META['Security+'].full=t;TRACK_META['Security+'].yt=t;CERT_FULL['Security+']=t;
}
