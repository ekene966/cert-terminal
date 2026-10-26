const {JSDOM}=require('jsdom');
const html=require('fs').readFileSync(''+process.env.CT_SINGLE+'/index.html','utf8');
let handler=null;const calls=[];
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u,o={})=>{const c={u,h:o.headers||{},m:o.method||'GET',b:o.body?JSON.parse(o.body):null};calls.push(c);return handler(c)}}});
const w=dom.window;let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
const R=(j,status=200)=>({ok:status<400,status,json:async()=>j});
setTimeout(async()=>{try{const app=w.eval('app'),d=w.document,s=app.state,PROV=w.eval('PROVIDERS'),llm=w.eval('llm');
 const set=(p,key,model)=>{s.provider=p;s.apiKey=key;s.model=model;s.baseUrl='';s.provs[p]={key,model,base:''};app.provFill()};
 ok(PROV.groq.models[0]==='openai/gpt-oss-120b'&&!PROV.groq.models.includes('llama-3.3-70b-versatile'),'Groq preset no longer suggests the retired model');
 // the exact failure from the screenshot: Groq 404 with the provider's message
 set('groq','gsk_x','llama-3.3-70b-versatile');
 handler=c=>R({error:{message:'The model `llama-3.3-70b-versatile` does not exist or you do not have access to it.',type:'invalid_request_error',code:'model_not_found'}},404);
 let e;try{await llm({prompt:'hi'})}catch(x){e=x}
 ok(e&&/does not exist/.test(e.message)&&/LOAD MODELS/.test(e.message),'404 now shows the provider\'s own reason: '+(e&&e.message.slice(0,90)));
 // auto-migration of retired models
 s.provs.groq={key:'k',model:'llama-3.3-70b-versatile',base:''};s.provider='groq';s.model='llama-3.3-70b-versatile';
 ok(app.migrateModels()>=1&&s.model==='openai/gpt-oss-120b'&&s.provs.groq.model==='openai/gpt-oss-120b','retired Groq model is swapped for its replacement');
 s.provs.groq.model='llama-3.1-8b-instant';s.provider='openai';ok(app.migrateModels()===1&&s.provs.groq.model==='openai/gpt-oss-20b','swap also applies to a non-active saved provider');
 s.provs.groq.model='openai/gpt-oss-120b';ok(app.migrateModels()===0,'valid models are left alone');
 // LOAD MODELS: OpenAI-compatible (Groq)
 set('groq','gsk_x','llama-3.3-70b-versatile');app.showView('settings');d.getElementById('cfg-key').value='gsk_x';d.getElementById('cfg-model').value='llama-3.3-70b-versatile';
 calls.length=0;handler=c=>R({object:'list',data:[{id:'openai/gpt-oss-120b'},{id:'openai/gpt-oss-20b'},{id:'whisper-large-v3'},{id:'llama-guard-4'},{id:'qwen/qwen3.8-27b'},{id:'playai-tts'}]});
 await app.loadModels();
 const opts=[...d.querySelectorAll('#models option')].map(o=>o.value);
 ok(calls[0].u==='https://api.groq.com/openai/v1/models'&&calls[0].m==='GET'&&calls[0].h.Authorization==='Bearer gsk_x','list request goes to /models with the key');
 ok(opts.join()==='openai/gpt-oss-120b,openai/gpt-oss-20b,qwen/qwen3.8-27b','speech/guard models filtered out, list shown in the Model box');
 const msg=d.getElementById('cfg-test');ok(/not in the list/.test(msg.textContent)&&msg.className.includes('a'),'warns that the typed model is not in the provider\'s list: '+msg.textContent.slice(0,100));
 d.getElementById('cfg-model').value='openai/gpt-oss-120b';await app.loadModels();ok(/3 models available/.test(msg.textContent)&&!/not in the list/.test(msg.textContent),'valid model: no warning');
 // Gemini
 set('gemini','AIza_x','gemini-x');d.getElementById('cfg-key').value='AIza_x';d.getElementById('cfg-model').value='gemini-x';
 calls.length=0;handler=c=>R({models:[{name:'models/gemini-2.5-flash',supportedGenerationMethods:['generateContent']},{name:'models/text-embedding-004',supportedGenerationMethods:['embedContent']},{name:'models/gemini-2.5-pro',supportedGenerationMethods:['generateContent','countTokens']}]});
 await app.loadModels();ok(calls[0].u.startsWith('https://generativelanguage.googleapis.com/v1beta/models')&&calls[0].h['x-goog-api-key']==='AIza_x'&&[...d.querySelectorAll('#models option')].map(o=>o.value).join()==='gemini-2.5-flash,gemini-2.5-pro','Gemini list: header key, only generateContent models');
 // Anthropic
 set('anthropic','sk-ant','claude-x');d.getElementById('cfg-key').value='sk-ant';d.getElementById('cfg-model').value='claude-x';
 calls.length=0;handler=c=>R({data:[{id:'claude-sonnet-5-5'},{id:'claude-haiku-5-5'}]});await app.loadModels();
 ok(calls[0].u.startsWith('https://api.anthropic.com/v1/models')&&calls[0].h['x-api-key']==='sk-ant'&&calls[0].h['anthropic-dangerous-direct-browser-access']==='true','Anthropic list uses its headers');
 // errors
 set('openai','bad','m');d.getElementById('cfg-key').value='bad';handler=c=>R({error:{message:'bad key'}},401);await app.loadModels();ok(/API key rejected/.test(msg.textContent)&&msg.className.includes('r'),'bad key explained');
 d.getElementById('cfg-key').value='';await app.loadModels();ok(/key first/.test(msg.textContent),'no key: asks for it');
 set('ollama','(none)','llama3.1');s.baseUrl='http://localhost:11434/v1';d.getElementById('cfg-base').value='http://localhost:11434/v1';handler=async()=>{throw new w.TypeError('Failed to fetch')};await app.loadModels();ok(/OLLAMA_ORIGINS/.test(msg.textContent),'local server unreachable explained');
 handler=c=>R({data:[]});set('openai','k','m');d.getElementById('cfg-key').value='k';await app.loadModels();ok(/no models/.test(msg.textContent),'empty list reported');
 // switching provider drops the loaded list for the new provider
 set('mistral','k','mistral-small-latest');ok([...d.querySelectorAll('#models option')].map(o=>o.value).includes('mistral-large-latest'),'other providers keep their built-in suggestions');
 ok(d.body.innerHTML.includes('LOAD MODELS')&&d.querySelector('footer').textContent.includes('v13'),'button present and version shows v12');
 console.log(fails?'PROV101 FAILS '+fails:'PROV101 OK');
}catch(x){console.log('FAIL exception',x.stack)}process.exit(0)},500);
