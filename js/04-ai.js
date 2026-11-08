'use strict';
/* ============ AI PROVIDERS ============ */
/* ============ AI PROVIDERS ============ */
const PROVIDERS={
  gemini:{label:'Google Gemini',kind:'gemini',base:'https://generativelanguage.googleapis.com/v1beta',models:['gemini-3-flash-preview','gemini-2.5-flash','gemini-2.5-pro'],ph:'AIza…',keyUrl:'Google AI Studio'},
  openai:{label:'OpenAI',kind:'openai',base:'https://api.openai.com/v1',models:['gpt-4o-mini','gpt-4o','gpt-4.1-mini'],ph:'sk-…',json:'json_schema',keyUrl:'platform.openai.com'},
  anthropic:{label:'Anthropic (Claude)',kind:'anthropic',base:'https://api.anthropic.com/v1',models:['claude-sonnet-5-5','claude-haiku-5-5','claude-opus-5-5'],ph:'sk-ant-…',keyUrl:'console.anthropic.com'},
  openrouter:{label:'OpenRouter (hundreds of models)',kind:'openai',base:'https://openrouter.ai/api/v1',models:['openai/gpt-4o-mini','google/gemini-2.5-flash','anthropic/claude-sonnet-5-5'],ph:'sk-or-…',json:'json_object',keyUrl:'openrouter.ai'},
  groq:{label:'Groq',kind:'openai',base:'https://api.groq.com/openai/v1',models:['openai/gpt-oss-120b','openai/gpt-oss-20b','qwen/qwen3.8-27b'],ph:'gsk_…',json:'json_object',keyUrl:'console.groq.com'},
  deepseek:{label:'DeepSeek',kind:'openai',base:'https://api.deepseek.com/v1',models:['deepseek-chat'],ph:'sk-…',json:'json_object',keyUrl:'platform.deepseek.com'},
  mistral:{label:'Mistral',kind:'openai',base:'https://api.mistral.ai/v1',models:['mistral-small-latest','mistral-large-latest'],ph:'',json:'json_object',keyUrl:'console.mistral.ai'},
  together:{label:'Together AI',kind:'openai',base:'https://api.together.xyz/v1',models:['meta-llama/Llama-3.3-70B-Instruct-Turbo'],ph:'',json:'json_object',keyUrl:'api.together.ai'},
  ollama:{label:'Ollama (local, no key)',kind:'openai',base:'http://localhost:11434/v1',models:['llama3.1','qwen2.5'],noKey:true,local:true,editBase:true,json:'json_object'},
  lmstudio:{label:'LM Studio (local, no key)',kind:'openai',base:'http://localhost:1234/v1',models:[],noKey:true,local:true,editBase:true,json:'json_object'},
  proxy:{label:'My own proxy (key stays on the server)',kind:'openai',base:'',models:[],editBase:true,json:'json_object',ph:'access code',isProxy:true},
  custom:{label:'Custom OpenAI-compatible URL',kind:'openai',base:'',models:[],editBase:true,json:'json_object',ph:'API key'}
};
const NO_KEY='(none)';

function toJsonSchema(s){
  if(Array.isArray(s))return s.map(toJsonSchema);
  if(s&&typeof s==='object'){
    const o={};
    for(const k of Object.keys(s)){
      if(k==='type'&&typeof s[k]==='string')o[k]=s[k].toLowerCase();
      else if(k==='properties'){o[k]={};for(const p of Object.keys(s[k]))o[k][p]=toJsonSchema(s[k][p])}
      else o[k]=toJsonSchema(s[k]);
    }
    return o;
  }
  return s;
}
function parseJsonLoose(text){
  let t=String(text||'').trim().replace(/^```(?:json)?\s*|\s*```$/g,'');
  try{return JSON.parse(t)}catch(e){}
  const a=t.search(/[\[{]/),b=Math.max(t.lastIndexOf('}'),t.lastIndexOf(']'));
  if(a>=0&&b>a){try{return JSON.parse(t.slice(a,b+1))}catch(e){}}
  throw new Error('The model did not return valid JSON.');
}
function toMessages(contents,prompt){
  const raw=contents?contents.map(c=>({role:c.role==='model'?'assistant':'user',text:(c.parts||[]).map(p=>p.text||'').join('')})):[{role:'user',text:prompt}];
  const out=[];for(const m of raw){const l=out[out.length-1];if(l&&l.role===m.role)l.text+='\n\n'+m.text;else out.push({...m})}
  return out;
}
function provErr(P,status,msg){
  const m=String(msg||'').slice(0,240);
  if(status===400)return `Bad request (check the model name and key). ${m}`;
  if(status===401||status===403)return P.isProxy?'The proxy rejected your access code (or your origin is not allowed).':'API key rejected. Check it in Settings.';
  if(status===404)return 'Not found (404)'+(m?': '+m:'')+'. Check the model name and base URL, or press LOAD MODELS to see the names this provider accepts.';
  if(status===413)return 'Request too large for this provider or proxy.';
  if(status===429)return 'Rate limit or quota hit. Wait a minute, check your plan, or switch to a lighter model.';
  return `${P.label} service error (${status}). ${m}`;
}
function netErr(P,s){
  if(P.local)return `Could not reach ${s.baseUrl||P.base}. Is the server running? Browsers also need permission: for Ollama start it with OLLAMA_ORIGINS=* (or your page's origin).`;
  if(P.isProxy)return 'Could not reach your proxy. Check the URL and that the proxy allows this page\'s origin.';
  return `Could not reach ${P.label}. Check your connection. If this provider blocks browser requests (CORS), use the "My own proxy" option.`;
}
async function httpJson(url,headers,body,timeoutMs,P,s){
  const ctl=new AbortController(),to=setTimeout(()=>ctl.abort(),timeoutMs);
  try{
    const res=await fetch(url,{method:'POST',headers,body:JSON.stringify(body),signal:ctl.signal});
    if(!res.ok){let m='';try{const j=await res.json();m=(j.error&&(j.error.message||j.error))||j.message||JSON.stringify(j)}catch(e){}const er=new Error(provErr(P,res.status,typeof m==='string'?m:JSON.stringify(m)));er.status=res.status;er.raw=String(m);throw er}
    return await res.json();
  }catch(e){
    if(e.name==='AbortError')throw new Error('Request timed out.');
    if(e instanceof TypeError)throw new Error(netErr(P,s));
    throw e;
  }finally{clearTimeout(to)}
}
async function callGemini(P,s,base,msgs,system,schema,temperature,timeoutMs){
  const body={contents:msgs.map(m=>({role:m.role==='assistant'?'model':'user',parts:[{text:m.text}]})),generationConfig:{temperature}};
  if(system)body.systemInstruction={parts:[{text:system}]};
  if(schema){body.generationConfig.responseMimeType='application/json';body.generationConfig.responseSchema=schema.gemini}
  const j=await httpJson(`${base}/models/${encodeURIComponent(s.model)}:generateContent`,{'Content-Type':'application/json','x-goog-api-key':s.apiKey},body,timeoutMs,P,s);
  const text=(j.candidates?.[0]?.content?.parts||[]).map(p=>p.text||'').join('');
  if(!text)throw new Error('Empty response (possibly blocked by safety filters).');
  return text;
}
async function callOpenAI(P,s,base,msgs,system,schema,temperature,timeoutMs){
  let mode=schema?(P.json||'json_object'):'none',noTemp=false,lastErr;
  for(let t=0;t<4;t++){
    const messages=[];if(system)messages.push({role:'system',content:system});
    msgs.forEach(m=>messages.push({role:m.role,content:m.text}));
    const body={model:s.model,messages};if(!noTemp)body.temperature=temperature;
    if(mode==='json_schema')body.response_format={type:'json_schema',json_schema:{name:'response',schema:schema.json}};
    else if(mode==='json_object')body.response_format={type:'json_object'};
    const headers={'Content-Type':'application/json'};if(s.apiKey&&s.apiKey!==NO_KEY)headers.Authorization='Bearer '+s.apiKey;
    try{
      const j=await httpJson(base+'/chat/completions',headers,body,timeoutMs,P,s);
      const c=j.choices?.[0]?.message?.content,text=Array.isArray(c)?c.map(x=>x.text||'').join(''):c;
      if(!text)throw new Error('Empty response from the model.');
      return text;
    }catch(e){
      lastErr=e;if(e.status!==400)throw e;
      const raw=e.raw||'';
      if(/temperature/i.test(raw)&&!noTemp){noTemp=true;continue}
      if(/response_format|json_schema|json_object|schema|format/i.test(raw)&&mode!=='none'){mode=mode==='json_schema'?'json_object':'none';continue}
      throw e;
    }
  }
  throw lastErr;
}
async function callAnthropic(P,s,base,msgs,system,schema,temperature,timeoutMs){
  const body={model:s.model,max_tokens:8192,temperature:Math.min(1,temperature),messages:msgs.map(m=>({role:m.role,content:m.text}))};
  if(system)body.system=system;
  if(schema){body.tools=[{name:'respond',description:'Return the answer as structured data.',input_schema:schema.json}];body.tool_choice={type:'tool',name:'respond'}}
  const j=await httpJson(base+'/messages',{'Content-Type':'application/json','x-api-key':s.apiKey,'anthropic-version':'2023-06-01','anthropic-dangerous-direct-browser-access':'true'},body,timeoutMs,P,s);
  const blocks=j.content||[],tool=blocks.find(b=>b.type==='tool_use');
  if(tool)return JSON.stringify(tool.input);
  const text=blocks.map(b=>b.text||'').join('');
  if(!text)throw new Error('Empty response from the model.');
  return text;
}
async function listModels(P,s,base){
  const get=async(url,headers)=>{
    const ctl=new AbortController(),to=setTimeout(()=>ctl.abort(),20000);
    try{
      const r=await fetch(url,{headers,signal:ctl.signal});
      if(!r.ok){let m='';try{const j=await r.json();m=(j.error&&(j.error.message||j.error))||j.message||''}catch(e){}const er=new Error(provErr(P,r.status,typeof m==='string'?m:JSON.stringify(m)));er.status=r.status;throw er}
      return await r.json();
    }catch(e){if(e.name==='AbortError')throw new Error('Request timed out.');if(e instanceof TypeError)throw new Error(netErr(P,s));throw e}
    finally{clearTimeout(to)}
  };
  let ids=[];
  if(P.kind==='gemini'){const j=await get(base+'/models?pageSize=200',{'x-goog-api-key':s.apiKey});ids=(j.models||[]).filter(m=>(m.supportedGenerationMethods||[]).includes('generateContent')).map(m=>String(m.name||'').replace(/^models\//,''))}
  else if(P.kind==='anthropic'){const j=await get(base+'/models?limit=100',{'x-api-key':s.apiKey,'anthropic-version':'2023-06-01','anthropic-dangerous-direct-browser-access':'true'});ids=(j.data||[]).map(m=>m.id)}
  else{const h={};if(s.apiKey&&s.apiKey!==NO_KEY)h.Authorization='Bearer '+s.apiKey;const j=await get(base+'/models',h);ids=(j.data||j.models||[]).map(m=>typeof m==='string'?m:(m.id||m.name))}
  return[...new Set(ids.filter(Boolean))].filter(id=>!/whisper|tts|embed|moderation|dall-e|transcribe|image|rerank|guard/i.test(id)).sort();
}
// models providers have retired (checked against their deprecation pages); swapped once so saved settings do not break
const RETIRED_MODELS={'groq:llama-3.3-70b-versatile':'openai/gpt-oss-120b','groq:llama-3.1-8b-instant':'openai/gpt-oss-20b'};
async function llm({prompt,contents,system,schema,temperature=0.8,timeoutMs=60000}){
  const s=app.state,P=PROVIDERS[s.provider]||PROVIDERS.gemini;
  if(!s.apiKey)throw new Error('No API key set. Add one in Settings.');
  const base=String(s.baseUrl||P.base||'').replace(/\/+$/,'');
  if(!base)throw new Error('Enter the base URL in Settings.');
  if(!s.model)throw new Error('Enter a model name in Settings.');
  let msgs=toMessages(contents,prompt),sys=system||'',sch=null,wrapped=false;
  if(schema){
    let js=toJsonSchema(schema);
    if(js.type!=='object'&&P.kind!=='gemini'){js={type:'object',properties:{value:js},required:['value']};wrapped=true}
    sch={gemini:schema,json:js};
    if(P.kind!=='gemini')sys=(sys?sys+'\n\n':'')+'Respond with ONLY a single JSON object (no markdown, no commentary) that conforms to this JSON Schema:\n'+JSON.stringify(js);
  }
  const call=P.kind==='gemini'?callGemini:P.kind==='anthropic'?callAnthropic:callOpenAI;
  let last='';
  for(let attempt=0;attempt<(schema?2:1);attempt++){
    const m=attempt?[...msgs,{role:'assistant',text:last.slice(0,4000)},{role:'user',text:'That was not valid JSON for the requested schema. Reply again with ONLY the JSON object.'}]:msgs;
    const text=await call(P,s,base,m,sys,sch,temperature,timeoutMs);
    if(!schema)return text;
    try{
      let v=parseJsonLoose(text);
      if(wrapped){if(v&&typeof v==='object'&&'value' in v)v=v.value;else throw new Error('missing value')}
      const req=(schema.required||[]);
      if(!wrapped&&v&&typeof v==='object'&&req.some(k=>!(k in v)))throw new Error('missing fields');
      return v;
    }catch(e){last=text}
  }
  throw new Error('The model did not return the requested JSON structure. Try a more capable model.');
}
function gemini(o){return llm(o)}

async function withRetry(fn,tries=2){let last;for(let i=0;i<tries;i++){try{return await fn()}catch(e){last=e;if(e.status&&e.status<500&&e.status!==429)break}}throw last}
const S_STR={type:'STRING'},S_ARR=(items,min,max)=>({type:'ARRAY',items,...(min?{minItems:min}:{}),...(max?{maxItems:max}:{})});
const MCQ_SCHEMA={type:'OBJECT',properties:{question:S_STR,options:S_ARR(S_STR,4,4),correctIndex:{type:'INTEGER'},correctExplanation:S_STR,wrongExplanations:S_ARR(S_STR,4,4),domain:S_STR,searchTerms:S_STR,learnMore:S_ARR(S_STR,1,2)},required:['question','options','correctIndex','correctExplanation','wrongExplanations','learnMore']};
const LAB_SCHEMA={type:'OBJECT',properties:{scenario:S_STR,environment:S_STR,hostname:S_STR,startMode:S_STR,steps:S_ARR({type:'OBJECT',properties:{command:S_STR,alternates:S_ARR(S_STR),hint:S_STR},required:['command','hint']},1,4),explanation:S_STR},required:['scenario','environment','steps','explanation']};
const FLASH_SCHEMA=S_ARR({type:'OBJECT',properties:{front:S_STR,back:S_STR,speak:S_STR,searchTerms:S_STR,learnMore:S_ARR(S_STR,1,2)},required:['front','back','learnMore']},2,2);
const SESSION_SCHEMA={type:'OBJECT',properties:{flashcards:FLASH_SCHEMA,mcqs:S_ARR(MCQ_SCHEMA,3,3),lab:LAB_SCHEMA},required:['flashcards','mcqs','lab']};
const TESTCASES_SCHEMA=S_ARR({type:'OBJECT',properties:{args:S_STR,expected:S_STR},required:['args','expected']},4,8);
const WRITING_SCHEMA={type:'OBJECT',properties:{entryPoint:S_STR,testCases:TESTCASES_SCHEMA,ticket:S_STR,language:S_STR,prompt:S_STR,instructions:S_STR,modelAnswer:S_STR,rubric:S_STR},required:['prompt','modelAnswer','rubric']};
const SESSION_SCHEMA_W={type:'OBJECT',properties:{flashcards:FLASH_SCHEMA,mcqs:S_ARR(MCQ_SCHEMA,3,3),writing:WRITING_SCHEMA},required:['flashcards','mcqs','writing']};

/* ---- payload validation / normalisation ---- */
function shuffleMCQ(q){
  const idx=shuffle(q.options.map((_,i)=>i)),o=idx.map(i=>q.options[i]),w=idx.map(i=>(q.wrongExplanations||[])[i]||''),cr=q.credits?idx.map(i=>q.credits[i]):undefined;
  return{...q,options:o,wrongExplanations:w,credits:cr,correctIndex:idx.indexOf(q.correctIndex),...(q.correctIndexes?{correctIndexes:q.correctIndexes.map(i=>idx.indexOf(i)).sort((a,b)=>a-b)}:{})};
}
function cleanMCQ(q,domain){
  if(!q||typeof q.question!=='string'||!Array.isArray(q.options)||q.options.length<2||!Number.isInteger(q.correctIndex)||q.correctIndex<0||q.correctIndex>=q.options.length||typeof q.correctExplanation!=='string')throw new Error('Malformed question from AI.');
  const w=q.options.map((_,i)=>String((q.wrongExplanations||[])[i]||''));
  return shuffleMCQ({type:'mcq',question:q.question,options:q.options.map(String),correctIndex:q.correctIndex,correctExplanation:q.correctExplanation,wrongExplanations:w,domain:domain||q.domain||'Concepts',kw:String(q.searchTerms||'').slice(0,80),learn:safeLearn(q.learnMore)});
}
function cleanWrite(w,unit,meta){
  if(!w||typeof w.prompt!=='string'||typeof w.modelAnswer!=='string')throw new Error('Malformed writing task from AI.');
  const o={type:'write',prompt:w.prompt,instr:String(w.instructions||''),model:w.modelAnswer,rubric:String(w.rubric||'Accept any correct, natural answer.'),domain:unit.domain};
  if(meta&&meta.kind==='code'){const dl={'AU-CLI':'bash','AU-PS':'powershell','AU-Py':'python'}[unit.domain]||'bash',cl=String(w.language||'').toLowerCase();o.code=true;o.cl=['bash','cmd','powershell','python'].includes(cl)?cl:dl;o.ticket=String(w.ticket||'');if(o.cl==='python'){const t=parseTests(w.entryPoint,w.testCases);if(t){o.entry=w.entryPoint;o.tests=t;o.aiTests=true}}}
  return o;
}
function cleanLab(l,domain){
  if(!l||!Array.isArray(l.steps)||!l.steps.length||typeof l.scenario!=='string')throw new Error('Malformed lab from AI.');
  const env=/cisco|ios/i.test(l.environment)?'cisco':'linux';
  const steps=l.steps.slice(0,4).map(s=>{if(!s||typeof s.command!=='string'||!s.command.trim())throw new Error('Malformed lab step.');return{command:s.command.trim(),alternates:Array.isArray(s.alternates)?s.alternates.filter(x=>typeof x==='string'&&x.trim()):[],hint:String(s.hint||'')}});
  const start=['user','priv','config'].includes(l.startMode)?l.startMode:(env==='cisco'?(iosNorm(steps[0].command)==='enable'?'user':'priv'):'');
  return{scenario:l.scenario,env,host:(l.hostname||'').replace(/[^\w.-]/g,'')||(env==='cisco'?'Router':'sec-lab'),start,steps,why:String(l.explanation||''),domain};
}
function normalizeDaily(d,unit){
  if(!d||!Array.isArray(d.flashcards)||d.flashcards.length<2||!Array.isArray(d.mcqs)||d.mcqs.length<3)throw new Error('Incomplete session from AI.');
  const meta=TRACK_META[unit.cert];
  const fl=d.flashcards.slice(0,2).map(f=>{if(typeof f.front!=='string'||typeof f.back!=='string')throw new Error('Malformed flashcard.');return{type:'flash',front:f.front,back:f.back,say:String(f.speak||''),kw:String(f.searchTerms||'').slice(0,80),learn:safeLearn(f.learnMore),domain:unit.domain}});
  const last=(meta.kind==='write'||meta.kind==='code')?cleanWrite(d.writing,unit,meta):{type:'cli',lab:cleanLab(d.lab,unit.domain)};
  const steps=[...fl,...d.mcqs.slice(0,3).map(q=>cleanMCQ(q,unit.domain)),last];
  if(meta.lang)steps.forEach(x=>{x.lang=meta.lang});
  steps.forEach(x=>{x.src='ai'});
  return steps;
}
const bankId=t=>hash('n'+t);
const hiddenSet=()=>new Set((typeof app!=='undefined'&&app.state&&app.state.hidden)||[]);
function mkFlashStep(f){return{type:'flash',front:f.f,back:f.b,say:f.s||'',domain:f.d,src:'bank'}}
function mkMcqStep(m){return shuffleMCQ({type:'mcq',question:m.q,options:m.o,correctIndex:m.a,...(m.ax?{correctIndexes:m.ax}:{}),correctExplanation:m.why,wrongExplanations:m.w,domain:m.d,src:'bank',...(m.ob?{ob:m.ob,cp:m.cp}:{})})}
function offlineDaily(unit,seen){
  const meta=TRACK_META[unit.cert],ofCert=x=>SHORT2CERT[x.d]===unit.cert;
  const lv=d=>(DOMAINS.find(z=>z.short===d)||{}).lvl||0,maxLv=lv(unit.domain),okLv=x=>!meta.ordered||lv(x.d)<=maxLv;
  const notSeen=(arr,key)=>{const a=arr.filter(x=>!seen.includes(hash(key(x))));return a.length?a:arr};
  const hid=hiddenSet(),take=(pool,key,n)=>{pool=pool.filter(ofCert).filter(okLv);const vis=pool.filter(x=>!hid.has(bankId(key(x))));if(vis.length>=n)pool=vis;const m=notSeen(pool.filter(x=>x.d===unit.domain),key),rest=notSeen(pool.filter(x=>x.d!==unit.domain),key);return[...shuffle(m),...shuffle(rest)].slice(0,n)};
  let fl=take(FLASH_BANK,x=>x.f,2).map(f=>({type:'flash',front:f.f,back:f.b,say:f.s||'',domain:f.d}));
  if(fl.length<2)fl=fl.concat(take(MCQ_BANK,x=>x.q,2-fl.length).map(m=>({type:'flash',front:m.q,back:`${m.o[m.a]}. ${m.why||''}`.trim(),say:'',domain:m.d})));
  const mq=take(MCQ_BANK.filter(m=>!m.ax),x=>x.q,3).map(m=>shuffleMCQ({type:'mcq',question:m.q,options:m.o,correctIndex:m.a,correctExplanation:m.why,wrongExplanations:m.w,domain:m.d}));
  let last;
  if(meta.kind==='write'||meta.kind==='code'){const w=take(WRITE_BANK,x=>x.prompt,1)[0]||{prompt:'In your own words, explain the most important idea you studied today and give one example.',instr:'3-5 sentences.',model:'A strong answer states the concept precisely, explains why it matters, and gives a concrete example from a real system.',rubric:'Accurate concept; clear reasoning; one concrete example.',d:unit.domain};last={type:'write',prompt:w.prompt,instr:w.instr,model:w.model,rubric:w.rubric,domain:w.d};if(w.code){last.code=true;last.cl=w.cl;last.ticket=w.ticket;if(w.tests){last.entry=w.entry;last.tests=w.tests;last.setup=w.setup}}}
  else{const lb=take(LAB_BANK,x=>x.scenario,1)[0];last={type:'cli',lab:{scenario:lb.scenario,env:lb.env,host:lb.host,start:lb.start,steps:lb.steps,why:lb.why,domain:lb.d}}}
  const steps=[...fl,...mq,last];
  if(meta.lang)steps.forEach(x=>{x.lang=meta.lang});
  steps.forEach(x=>{x.src='bank'});
  return steps;
}
function incidentToSteps(inc){
  if(!inc||!Array.isArray(inc.decisions)||inc.decisions.length<3)throw new Error('Incomplete scenario.');
  return inc.decisions.slice(0,5).map((d,i)=>{
    if(!Array.isArray(d.options)||d.options.length<2||!Number.isInteger(d.best)||d.best<0||d.best>=d.options.length)throw new Error('Malformed scenario.');
    const q={type:'mcq',incident:true,story:i===0?inc.intro:'',time:d.time||'',question:d.situation,options:d.options.map(o=>String(o.text)),correctIndex:d.best,correctExplanation:`${d.options[d.best].consequence||''} ${d.lesson||''}`.trim(),wrongExplanations:d.options.map(o=>String(o.consequence||'')),credits:d.credits||d.options.map((_,k)=>k===d.best?1:0),domain:'Operations'};
    return shuffleMCQ(q);
  });
}
