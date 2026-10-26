const {JSDOM}=require('jsdom');
const html=require('fs').readFileSync(''+process.env.CT_SINGLE+'/index.html','utf8');
let handler=null;const calls=[];
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u,o)=>{const b=JSON.parse(o.body);const c={u,h:o.headers,b};calls.push(c);return handler(c)}}});
const w=dom.window;let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
const R=(j,status=200)=>({ok:status<400,status,json:async()=>j});
const SCHEMA={type:'OBJECT',properties:{a:{type:'STRING'},n:{type:'ARRAY',items:{type:'INTEGER'}}},required:['a']};
setTimeout(async()=>{try{const app=w.eval('app'),llm=w.eval('llm'),s=app.state;
 const use=(p,key,model,base='')=>{s.provider=p;s.apiKey=key;s.model=model;s.baseUrl=base};
 // Gemini
 use('gemini','K1','gemini-x');calls.length=0;
 handler=c=>R({candidates:[{content:{parts:[{text:'{"a":"hi"}'}]}}]});
 let r=await llm({prompt:'p',schema:SCHEMA,system:'sys'});
 ok(r.a==='hi'&&calls[0].u.includes('/models/gemini-x:generateContent')&&calls[0].h['x-goog-api-key']==='K1'&&calls[0].b.generationConfig.responseSchema.type==='OBJECT'&&calls[0].b.systemInstruction,'gemini adapter');
 // Gemini root array no wrap
 handler=c=>R({candidates:[{content:{parts:[{text:'[1,2]'}]}}]});
 r=await llm({prompt:'p',schema:{type:'ARRAY',items:{type:'INTEGER'}}});ok(Array.isArray(r)&&r.length===2,'gemini root array unwrapped');
 // OpenAI json_schema
 use('openai','sk-1','gpt-x');calls.length=0;
 handler=c=>R({choices:[{message:{content:'```json\n{"a":"yo"}\n```'}}]});
 r=await llm({prompt:'p',schema:SCHEMA,system:'sys'});
 ok(r.a==='yo'&&calls[0].u==='https://api.openai.com/v1/chat/completions'&&calls[0].h.Authorization==='Bearer sk-1'&&calls[0].b.response_format.type==='json_schema'&&calls[0].b.response_format.json_schema.schema.type==='object'&&calls[0].b.messages[0].role==='system'&&calls[0].b.messages[0].content.includes('JSON Schema'),'openai adapter, fenced json parsed, lowercase schema');
 // downgrade json_schema->json_object, temperature drop
 calls.length=0;let n=0;
 handler=c=>{n++;if(c.b.temperature!==undefined)return R({error:{message:"Unsupported value: 'temperature' does not support 0.8"}},400);
  if(c.b.response_format&&c.b.response_format.type==='json_schema')return R({error:{message:'response_format json_schema not supported'}},400);
  return R({choices:[{message:{content:'{"a":"z"}'}}]})};
 r=await llm({prompt:'p',schema:SCHEMA});
 ok(r.a==='z'&&calls.length===3&&calls[2].b.response_format.type==='json_object'&&calls[2].b.temperature===undefined,'temperature dropped + json_schema downgraded to json_object');
 // root array wrapped for openai
 handler=c=>R({choices:[{message:{content:'{"value":[1,2,3]}'}}]});
 r=await llm({prompt:'p',schema:{type:'ARRAY',items:{type:'INTEGER'}}});ok(r.length===3,'openai root array wrapped/unwrapped');
 // repair retry
 calls.length=0;let k=0;handler=c=>R({choices:[{message:{content:k++?'{"a":"ok"}':'sorry I cannot'}}]});
 r=await llm({prompt:'p',schema:SCHEMA});ok(r.a==='ok'&&calls.length===2&&calls[1].b.messages.some(m=>/not valid JSON/.test(m.content)),'repair retry after bad JSON');
 // missing required -> error after retries
 handler=c=>R({choices:[{message:{content:'{"zzz":1}'}}]});
 let e;try{await llm({prompt:'p',schema:SCHEMA})}catch(x){e=x}ok(e&&/structure/.test(e.message),'missing fields gives clear error');
 // Anthropic
 use('anthropic','sk-ant','claude-x');calls.length=0;
 handler=c=>R({content:[{type:'tool_use',name:'respond',input:{a:'cl'}}]});
 r=await llm({prompt:'p',schema:SCHEMA,system:'S',temperature:1.5});
 ok(r.a==='cl'&&calls[0].u==='https://api.anthropic.com/v1/messages'&&calls[0].h['x-api-key']==='sk-ant'&&calls[0].h['anthropic-dangerous-direct-browser-access']==='true'&&calls[0].b.tool_choice.name==='respond'&&calls[0].b.tools[0].input_schema.type==='object'&&calls[0].b.temperature===1&&calls[0].b.system.includes('S'),'anthropic tool_use adapter');
 // plain text + multi-turn contents (tutor)
 handler=c=>R({content:[{type:'text',text:'answer'}]});
 r=await llm({contents:[{role:'user',parts:[{text:'q1'}]},{role:'model',parts:[{text:'a1'}]},{role:'user',parts:[{text:'q2'}]}],system:'tutor'});
 ok(r==='answer'&&calls.at(-1).b.messages.map(m=>m.role).join()==='user,assistant,user'&&!calls.at(-1).b.tools,'anthropic plain text with chat history');
 // Ollama keyless
 use('ollama','(none)','llama3.1','http://localhost:11434/v1/');calls.length=0;
 handler=c=>R({choices:[{message:{content:'{"a":"l"}'}}]});
 r=await llm({prompt:'p',schema:SCHEMA});
 ok(r.a==='l'&&calls[0].u==='http://localhost:11434/v1/chat/completions'&&!calls[0].h.Authorization&&calls[0].b.response_format.type==='json_object','ollama keyless, trailing slash trimmed');
 // proxy
 use('proxy','code123','gpt-x','https://p.example.workers.dev/v1');calls.length=0;
 r=await llm({prompt:'p',schema:SCHEMA});ok(calls[0].u==='https://p.example.workers.dev/v1/chat/completions'&&calls[0].h.Authorization==='Bearer code123','proxy uses access code as bearer');
 handler=c=>R({error:{message:'nope'}},401);e=null;try{await llm({prompt:'p'})}catch(x){e=x}ok(/proxy rejected/.test(e.message),'proxy 401 message');
 use('openai','bad','m');e=null;try{await llm({prompt:'p'})}catch(x){e=x}ok(/API key rejected/.test(e.message),'401 message');
 handler=c=>R({error:{message:'x'}},429);e=null;try{await llm({prompt:'p'})}catch(x){e=x}ok(/Rate limit/.test(e.message),'429 message');
 handler=async()=>{throw new w.TypeError('Failed to fetch')};e=null;try{await llm({prompt:'p'})}catch(x){e=x}ok(e&&/CORS|Could not reach/.test(e.message),'network/CORS message');
 use('ollama','(none)','m','http://localhost:11434/v1');e=null;try{await llm({prompt:'p'})}catch(x){e=x}ok(e&&/OLLAMA_ORIGINS/.test(e.message),'ollama CORS hint');
 // missing config
 use('custom','k','m','');e=null;try{await llm({prompt:'p'})}catch(x){e=x}ok(/base URL/i.test(e.message),'custom needs base URL');
 use('gemini','','m');e=null;try{await llm({prompt:'p'})}catch(x){e=x}ok(/No API key/.test(e.message),'no key error');
 // settings UI: switching providers keeps per-provider keys
 const d=w.document;app.state.provs={};use('gemini','GKEY','gemini-x');app.fillSettings?.();app.provFill();
 d.getElementById('cfg-prov').value='openai';app.provChange();
 ok(s.provider==='openai'&&s.apiKey===''&&s.provs.gemini.key==='GKEY','switch gemini->openai saves gemini key, empties active');
 d.getElementById('cfg-key').value='OKEY';d.getElementById('cfg-model').value='gpt-4o';app.readProvider();
 d.getElementById('cfg-prov').value='ollama';app.provChange();
 ok(s.provider==='ollama'&&s.apiKey==='(none)'&&d.getElementById('cfg-key').disabled&&!d.getElementById('cfg-base-wrap').classList.contains('h'),'ollama: keyless, base URL shown');
 d.getElementById('cfg-prov').value='gemini';app.provChange();ok(s.apiKey==='GKEY'&&d.getElementById('cfg-key').value==='GKEY','back to gemini restores its key');
 d.getElementById('cfg-prov').value='openai';app.provChange();ok(s.apiKey==='OKEY'&&s.model==='gpt-4o','back to openai restores key+model');
 ok(/localStorage/.test(d.getElementById('cfg-key-note').textContent),'key risk note shown');
 // export strips every key; import preserves
 let exported='';const orig=w.Blob;w.Blob=function(parts){exported=parts.join('');return new orig(parts)};
 w.URL.createObjectURL=()=>'blob:x';try{app.exportData()}catch(x){}
 ok(exported&&!exported.includes('GKEY')&&!exported.includes('OKEY')&&exported.includes('"provider"'),'export contains no API keys: '+(exported?'':'(no export captured)'));
 console.log(fails?'PROV FAILS '+fails:'PROV OK');
}catch(x){console.log('FAIL exception',x.stack);}process.exit(0)},500);
