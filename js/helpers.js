'use strict';
/* CERT//TERMINAL — sound, confetti, achievements, learning links, speech, drills. Classic script: shares one global scope with the other js/*.js files (load order in index.html). */
/* ============ SOUND + CONFETTI ============ */
const sfx={ctx:null,tone(f,d,t='square',v=.04,delay=0){if(!app.state.sound)return;try{this.ctx=this.ctx||new(window.AudioContext||window.webkitAudioContext)();const c=this.ctx,o=c.createOscillator(),g=c.createGain(),t0=c.currentTime+delay;o.type=t;o.frequency.value=f;g.gain.setValueAtTime(v,t0);g.gain.exponentialRampToValueAtTime(.0001,t0+d);o.connect(g);g.connect(c.destination);o.start(t0);o.stop(t0+d)}catch(e){}},ok(){this.tone(660,.1);this.tone(880,.12,'square',.04,.09)},bad(){this.tone(170,.25,'sawtooth')},done(){[523,659,784,1047].forEach((f,i)=>this.tone(f,.16,'square',.04,i*.1))}};
function confetti(){
  if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  const cv=$('confetti'),x=cv.getContext('2d');if(!x)return;cv.width=innerWidth;cv.height=innerHeight;
  const cols=['#00ff41','#00ffff','#ffb000','#c084fc','#ff3b5c'];
  const P=Array.from({length:140},()=>({x:Math.random()*cv.width,y:-20-Math.random()*cv.height*.5,vx:(Math.random()-.5)*4,vy:2+Math.random()*4,s:4+Math.random()*5,c:cols[Math.random()*cols.length|0]}));
  let f=0;(function t(){x.clearRect(0,0,cv.width,cv.height);P.forEach(p=>{p.x+=p.vx;p.y+=p.vy;x.fillStyle=p.c;x.fillRect(p.x,p.y,p.s,p.s*.6)});if(++f<180)requestAnimationFrame(t);else x.clearRect(0,0,cv.width,cv.height)})();
}

/* ============ ACHIEVEMENTS ============ */
const ACH=[
 {id:'first',n:'First Blood',d:'Complete a session',t:(s)=>s.log.length>=1},
 {id:'s3',n:'Warm Up',d:'3-day streak',t:s=>s.streak>=3},{id:'s7',n:'Week One',d:'7-day streak',t:s=>s.streak>=7},{id:'s30',n:'Uptime 30',d:'30-day streak',t:s=>s.streak>=30},
 {id:'perfect',n:'Flawless',d:'100% on a session',t:(s,r)=>r.perfect},
 {id:'subnet',n:'Subnet Savant',d:'25 subnet drills right',t:s=>s.subnetCorrect>=25},
 {id:'boss',n:'Boss Slayer',d:'Win a Boss Battle',t:s=>s.bossBeaten>=1},
 {id:'labs',n:'Shell Shocked',d:'3 flawless labs',t:s=>s.labsPerfect>=3},
 {id:'grad',n:'Retention',d:'Graduate 10 review items',t:s=>s.graduated>=10},
 {id:'ir',n:'Incident Commander',d:'≥80% in an incident scenario',t:(s,r)=>r.mode==='incident'&&r.pct>=80},
 {id:'xp1k',n:'Four-Digit',d:'Reach 1,000 XP',t:s=>s.xp>=1000},
 {id:'owl',n:'Night Owl',d:'Finish a session between midnight and 5am',t:(s,r)=>r.hour<5},
];

/* ============ LEARNING RESOURCES / SPEECH / NOTES HELPERS ============ */
function resLinks(kw,cert){
  const q=encodeURIComponent(kw),m=TRACK_META[cert]||TRACK_META['Security+'];
  const yt=t=>['▶','YouTube lessons','https://www.youtube.com/results?search_query='+encodeURIComponent(t)];
  const gh=['💻','GitHub repositories','https://github.com/search?type=repositories&q='+q];
  const gs=(label,site)=>['📘',label,'https://www.google.com/search?q='+encodeURIComponent('site:'+site+' '+kw)];
  const wiki=['🌐','Wikipedia','https://en.wikipedia.org/w/index.php?search='+q];
  const web=['🔎','Web search: explained','https://www.google.com/search?q='+encodeURIComponent(kw+' explained '+m.yt)];
  switch(cert){
    case 'Security+':return[yt(kw+' '+m.yt),gs('Professor Messer','professormesser.com'),gs('NIST','nist.gov'),gs('OWASP','owasp.org'),gh,wiki];
    case 'CCNA':return[yt(kw+' CCNA 200-301'),gs('Cisco Learning Network','learningnetwork.cisco.com'),gs('Cisco documentation','cisco.com'),gh,wiki,web];
    case 'Cloud':return[yt(kw+' cloud tutorial'),gs('AWS documentation','docs.aws.amazon.com'),['📘','Microsoft Learn','https://learn.microsoft.com/en-us/search/?terms='+q],gs('Google Cloud docs','cloud.google.com'),gh,wiki];
    case 'Software Eng':return[yt(kw+' tutorial'),['📘','MDN Web Docs','https://developer.mozilla.org/en-US/search?q='+q],gs('Stack Overflow','stackoverflow.com'),gh,wiki,web];
    case 'English Tech':return[yt('English for IT professionals '+kw),gs('Cambridge Dictionary','dictionary.cambridge.org'),gs('BBC Learning English','bbc.co.uk/learningenglish'),gs('Google developer style guide','developers.google.com/style'),web];
    case 'French Tech':return[yt('learn French IT vocabulary '+kw),['📖','WordReference EN→FR','https://www.wordreference.com/enfr/'+q],['📖','Linguee EN-FR','https://www.linguee.com/english-french/search?source=auto&query='+q],web];
    case 'AWS CCP':return[yt(kw+' AWS Cloud Practitioner'),gs('AWS documentation','docs.aws.amazon.com'),gs('AWS whitepapers','aws.amazon.com/whitepapers'),gs('AWS Skill Builder','skillbuilder.aws'),gh,wiki];
    case 'Linux+':return[yt(kw+' Linux'),gs('Linux man pages','man7.org'),gs('Red Hat docs','docs.redhat.com'),gs('Ubuntu docs','ubuntu.com'),gh,wiki];
    case 'CISSP':return[yt(kw+' CISSP'),gs('ISC2','isc2.org'),gs('NIST','nist.gov'),wiki,web];
    case 'Automation':return[yt(kw+' tutorial'),gs('Microsoft Learn (PowerShell)','learn.microsoft.com/powershell'),gs('Python docs','docs.python.org'),gs('GNU Bash manual','gnu.org/software/bash'),gh,gs('Stack Overflow','stackoverflow.com')];
    case 'Spanish Tech':return[yt('learn Spanish IT vocabulary '+kw),['📖','SpanishDict','https://www.spanishdict.com/translate/'+q],['📖','WordReference EN→ES','https://www.wordreference.com/es/translation.asp?tranword='+q],web];
  }
  return[yt(kw),gh,wiki,web];
}
function resBtn(kw,cert,down){
  const L=resLinks(kw,cert);
  return `<span class="res${down?' down':''}"><button class="btn sm cyan" data-click="app.toggleRes(this,event)" aria-haspopup="true">📚 Learn more</button><div class="res-pop"><div class="tiny dim">Live searches for: ${esc(kw)}</div>${L.map(l=>`<a href="${esc(l[2])}" target="_blank" rel="noopener noreferrer">${l[0]} ${esc(l[1])}</a>`).join('')}</div></span>`;
}
function learnInline(st){
  const a=Array.isArray(st.learn)?st.learn:[];if(!a.length)return'';
  return `<div class="learn"><span class="dim">AI-suggested, unverified:</span> ${a.map(l=>`<a href="${esc(l.url)}" target="_blank" rel="noopener noreferrer">↗ ${esc(l.label)}</a>`).join('')}</div>`;
}
function resIcons(kw,cert){return `<span class="ico">${resLinks(kw,cert).map(l=>`<a href="${esc(l[2])}" target="_blank" rel="noopener noreferrer" title="${esc(l[1])}">${l[0]}</a>`).join('')}</span>`}
function kwFor(st){
  const dom=st.domain||(st.lab&&st.lab.domain),meta=TRACK_META[SHORT2CERT[dom]]||{};let k='';
  const quoted=t=>{const m=String(t).match(/["'“‘]([^"'”’]+)["'”’]/);return m?m[1]:''};
  if(st.kw)k=st.kw;
  else if(st.type==='flash')k=st.front.replace(/\s*\(.*?\)\s*$/,'');
  else if(st.type==='mcq')k=meta.lang?(quoted(st.question)||st.question):st.options[st.correctIndex];
  else if(st.type==='write')k=quoted(st.prompt)||dom;
  else if(st.type==='cli')k=st.lab.scenario;
  else if(st.type==='type')k=st.prompt;
  return String(k||dom||'').replace(/\s+/g,' ').trim().slice(0,70);
}
function sayText(st){
  if(st.say)return st.say;
  if(st.type==='flash')return '';
  if(st.type==='mcq')return st.options[st.correctIndex];
  if(st.type==='write')return st.model;
  return '';
}
function noteFrom(st){
  const base={kw:kwFor(st),domain:st.domain||(st.lab&&st.lab.domain)||''};
  if(st.type==='flash')return{...base,id:hash('n'+st.front),text:st.front,answer:st.back};
  if(st.type==='mcq')return{...base,id:hash('n'+st.question),text:st.question,answer:`${st.options[st.correctIndex]}: ${st.correctExplanation}`};
  if(st.type==='write')return{...base,id:hash('n'+st.prompt),text:st.prompt,answer:st.model};
  if(st.type==='type')return{...base,id:hash('n'+st.prompt),text:st.prompt,answer:`${st.accept[0]}. ${st.explain}`};
  if(st.type==='cli')return{...base,id:hash('n'+st.lab.scenario),text:st.lab.scenario,answer:st.lab.steps.map(x=>x.command).join(' → ')};
  return null;
}
function speak(text,lang){
  try{
    if(!('speechSynthesis' in window)){toast('Speech is not supported in this browser.','amber');return}
    speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(text);u.lang=lang||'en-US';u.rate=.9;speechSynthesis.speak(u);
  }catch(e){}
}
const RESOURCE_HUBS=[
 ['AWS CCP','AWS Cloud Practitioner exam page','https://aws.amazon.com/certification/certified-cloud-practitioner/','Official exam guide and sample questions'],
 ['AWS CCP','AWS Skill Builder','https://skillbuilder.aws','Free digital training and practice'],
 ['Linux+','CompTIA Linux+ page','https://www.comptia.org/certifications/linux','Official exam objectives'],
 ['Linux+','Linux Journey','https://linuxjourney.com','Free guided Linux lessons'],
 ['Linux+','OverTheWire: Bandit','https://overthewire.org/wargames/bandit/','Command-line practice game'],
 ['CISSP','ISC2 CISSP page','https://www.isc2.org/certifications/cissp','Official exam outline and requirements'],
 ['CISSP','NIST Computer Security Resource Center','https://csrc.nist.gov','Standards referenced in risk and controls'],
 ['Automation','PowerShell documentation','https://learn.microsoft.com/powershell/','Official guides and cmdlet reference'],
 ['Automation','Python tutorial','https://docs.python.org/3/tutorial/','Official Python tutorial'],
 ['Automation','Automate the Boring Stuff','https://automatetheboringstuff.com','Free book on practical Python automation'],
 ['Automation','Bash reference manual','https://www.gnu.org/software/bash/manual/','Official Bash documentation'],
 ['Automation','Netmiko on GitHub','https://github.com/ktbyers/netmiko','Python library for network device SSH'],
 ['Security+','Professor Messer','https://www.professormesser.com','Free video course following the exam objectives'],
 ['Security+','CompTIA Security+ page','https://www.comptia.org/certifications/security','Official exam objectives and details'],
 ['Security+','NIST Cybersecurity Framework','https://www.nist.gov/cyberframework','Risk and control frameworks'],
 ['Security+','OWASP Top 10','https://owasp.org/www-project-top-ten/','Web application attack categories'],
 ['Security+','TryHackMe','https://tryhackme.com','Hands-on security labs'],
 ['CCNA','Cisco Learning Network','https://learningnetwork.cisco.com','Official study resources and community'],
 ['CCNA','Cisco Networking Academy','https://www.netacad.com','Courses and Packet Tracer'],
 ['CCNA','Jeremy\'s IT Lab','https://www.jeremysitlab.com','Free CCNA video course and labs'],
 ['CCNA','GNS3','https://www.gns3.com','Network emulator for practice'],
 ['Cloud','AWS Skill Builder','https://skillbuilder.aws','Free and paid AWS training'],
 ['Cloud','Microsoft Learn','https://learn.microsoft.com/training/','Azure learning paths'],
 ['Cloud','Google Cloud Skills Boost','https://www.cloudskillsboost.google','Hands-on Google Cloud labs'],
 ['Cloud','Terraform documentation','https://developer.hashicorp.com/terraform','Infrastructure as Code tutorials'],
 ['Software Eng','freeCodeCamp','https://www.freecodecamp.org','Free coding curriculum'],
 ['Software Eng','CS50 (Harvard)','https://cs50.harvard.edu','Computer science fundamentals'],
 ['Software Eng','Pro Git book','https://git-scm.com/book','Free book on Git'],
 ['Software Eng','MDN Web Docs','https://developer.mozilla.org','Web platform reference'],
 ['Software Eng','NeetCode','https://neetcode.io','Algorithm practice with explanations'],
 ['Software Eng','roadmap.sh','https://roadmap.sh','Learning roadmaps by role'],
 ['English Tech','BBC Learning English','https://www.bbc.co.uk/learningenglish','Lessons, vocabulary and pronunciation'],
 ['English Tech','Cambridge Dictionary','https://dictionary.cambridge.org','Definitions with example sentences and audio'],
 ['English Tech','Google developer style guide','https://developers.google.com/style','Clear technical writing'],
 ['English Tech','Plain Language','https://www.plainlanguage.gov','Writing clearly'],
 ['French Tech','TV5Monde: Apprendre le français','https://apprendre.tv5monde.com','Video-based French lessons'],
 ['French Tech','WordReference','https://www.wordreference.com','Dictionary and forums'],
 ['French Tech','Linguee','https://www.linguee.com','Translations in real context'],
 ['Spanish Tech','SpanishDict','https://www.spanishdict.com','Dictionary, conjugations and lessons'],
 ['Spanish Tech','Language Transfer','https://www.languagetransfer.org','Free audio Spanish course'],
 ['Spanish Tech','RAE Diccionario','https://dle.rae.es','Official Spanish dictionary'],
];

/* ============ DRILL ARCADE ============ */
const uniqBy=(a,f)=>{const s=new Set();return a.filter(x=>{const k=f(x);if(s.has(k))return false;s.add(k);return true})};
const HTTP=[[200,'OK','the request succeeded'],[201,'Created','a new resource was created'],[204,'No Content','success with no response body'],[301,'Moved Permanently','the resource has a new permanent URL'],[302,'Found','a temporary redirect'],[304,'Not Modified','the cached copy is still valid'],[400,'Bad Request','the server cannot process a malformed request'],[401,'Unauthorized','authentication is missing or invalid'],[403,'Forbidden','the user is authenticated but not permitted'],[404,'Not Found','the resource does not exist'],[405,'Method Not Allowed','the HTTP method is not supported for this resource'],[409,'Conflict','the request conflicts with the current state of the resource'],[429,'Too Many Requests','the client is being rate limited'],[500,'Internal Server Error','an unexpected server-side failure'],[502,'Bad Gateway','an upstream server returned an invalid response'],[503,'Service Unavailable','the server is overloaded or down for maintenance'],[504,'Gateway Timeout','an upstream server did not respond in time']];
function httpQuestion(){
  const c=pick(HTTP),o=shuffle([c,...shuffle(HTTP.filter(x=>x!==c)).slice(0,3)]),ex={drill:true,kw:`HTTP ${c[0]} ${c[1]}`};
  if(Math.random()<.5)return mkMCQ(`Which HTTP status code means that ${c[2]}?`,o.map(x=>`${x[0]} ${x[1]}`),o.indexOf(c),`${c[0]} ${c[1]}: ${c[2]}.`,o.map(x=>x===c?'':`${x[0]} ${x[1]} means ${x[2]}.`),'Web',ex);
  return mkMCQ(`What does HTTP status ${c[0]} mean?`,o.map(x=>x[2]),o.indexOf(c),`${c[0]} ${c[1]}: ${c[2]}.`,o.map(x=>x===c?'':`That describes ${x[0]} ${x[1]}.`),'Web',ex);
}
const CLOUD_MAP=[['Virtual machines','EC2','Virtual Machines','Compute Engine'],['Object storage','S3','Blob Storage','Cloud Storage'],['Serverless functions','Lambda','Azure Functions','Cloud Functions'],['Managed Kubernetes','EKS','AKS','GKE'],['Managed relational database','RDS','Azure SQL Database','Cloud SQL'],['Message queue / pub-sub','SQS / SNS','Service Bus','Pub/Sub'],['Key management','KMS','Key Vault','Cloud KMS'],['Audit logging','CloudTrail','Activity Log','Cloud Audit Logs'],['Monitoring','CloudWatch','Azure Monitor','Cloud Monitoring'],['Content delivery network','CloudFront','Azure Front Door / CDN','Cloud CDN'],['Load balancer','Elastic Load Balancing','Azure Load Balancer','Cloud Load Balancing'],['Identity and access','IAM','Microsoft Entra ID + Azure RBAC','Cloud IAM']];
function cloudQuestion(){
  const P=['AWS','Azure','Google Cloud'],c=pick(CLOUD_MAP),si=Math.floor(Math.random()*3);let ti;do{ti=Math.floor(Math.random()*3)}while(ti===si);
  const others=uniqBy(shuffle(CLOUD_MAP.filter(r=>r!==c&&r[ti+1]!==c[ti+1])),r=>r[ti+1]).slice(0,3),o=shuffle([c,...others]);
  return mkMCQ(`Which ${P[ti]} service is the closest equivalent of ${P[si]} ${c[si+1]} (${c[0].toLowerCase()})?`,o.map(r=>r[ti+1]),o.indexOf(c),`${c[0]}: AWS ${c[1]} ≈ Azure ${c[2]} ≈ Google Cloud ${c[3]}.`,o.map(r=>r===c?'':`${r[ti+1]} is the ${P[ti]} option for ${r[0].toLowerCase()}.`),'CloudBasics',{drill:true,kw:`${c[0]} AWS Azure Google Cloud equivalent`});
}
const PHR=[['roll back','revert to a previous version','We rolled back the release.'],['roll out','release gradually to users','We will roll out the feature next week.'],['spin up','start or provision (a server or environment)','Spin up a test environment.'],['tear down','remove or destroy (an environment)','Tear down the staging cluster after testing.'],['rule out','eliminate as a possible cause','We ruled out a network issue.'],['circle back','return to a topic later','Let\'s circle back after the demo.'],['loop in','include someone in a conversation','Please loop in the security team.'],['hand off','transfer responsibility to someone else','I\'ll hand off the ticket to the night shift.'],['sign off','give final approval','The manager signed off on the change.'],['ramp up','increase activity, or get up to speed','New hires ramp up in two weeks.'],['fall back','use an alternative when the main option fails','The system falls back to the backup server.'],['dig into','investigate in detail','Let me dig into the logs.'],['follow up','contact again to check progress','I\'ll follow up with the vendor tomorrow.'],['scale out','add more machines or instances to handle load','We scale out during peak hours.']];
function phrasalQuestion(){
  const c=pick(PHR),o=shuffle([c,...shuffle(PHR.filter(x=>x!==c)).slice(0,3)]);
  return mkMCQ(`In a tech workplace, what does "${c[0]}" mean?`,o.map(x=>x[1]),o.indexOf(c),`"${c[0]}" = ${c[1]}. Example: "${c[2]}"`,o.map(x=>x===c?'':`That is the meaning of "${x[0]}".`),'Vocab',{drill:true,lang:'en-US',say:c[2],kw:c[0]+' phrasal verb meaning'});
}
const VOC=[['network','réseau','red'],['password','mot de passe','contraseña'],['server','serveur','servidor'],['firewall','pare-feu','cortafuegos'],['database','base de données','base de datos'],['backup','sauvegarde','copia de seguridad'],['update','mise à jour','actualización'],['patch (fix)','correctif','parche'],['encryption','chiffrement','cifrado'],['vulnerability','vulnérabilité','vulnerabilidad'],['to log in','se connecter','iniciar sesión'],['to deploy','déployer','desplegar'],['phishing','hameçonnage','suplantación de identidad'],['data breach','violation de données','filtración de datos'],['two-factor authentication','authentification à deux facteurs','autenticación de dos factores'],['bandwidth','bande passante','ancho de banda'],['router','routeur','enrutador'],['to download','télécharger','descargar'],['screen','écran','pantalla'],['file','fichier','archivo'],['folder','dossier','carpeta'],['user account','compte utilisateur','cuenta de usuario'],['outage','panne','caída del servicio'],['bug','bogue','error']];
function vocabQuestion(code){
  const ix=code==='fr'?1:2,name=code==='fr'?'French':'Spanish',lang=code==='fr'?'fr-FR':'es-ES',dom=code==='fr'?'FR-Vocab':'ES-Vocab';
  const c=pick(VOC),others=uniqBy(shuffle(VOC.filter(v=>v!==c&&v[ix]!==c[ix])),v=>v[ix]).slice(0,3),o=shuffle([c,...others]),ex={drill:true,lang,say:c[ix],kw:c[0]};
  if(Math.random()<.5)return mkMCQ(`How do you say "${c[0]}" in ${name} (IT context)?`,o.map(v=>v[ix]),o.indexOf(c),`"${c[0]}" = ${c[ix]}.`,o.map(v=>v===c?'':`"${v[ix]}" means "${v[0]}".`),dom,ex);
  return mkMCQ(`What does the ${name} term "${c[ix]}" mean?`,o.map(v=>v[0]),o.indexOf(c),`${c[ix]} = ${c[0]}.`,o.map(v=>v===c?'':`That is the ${name} for "${v[0]}", not "${c[ix]}".`),dom,ex);
}
const DRILLS=[
 {id:'subnet',name:'Subnet Gym',desc:'IP math · 8 drills',n:8,gen:subnetQuestion},
 {id:'ports',name:'Port Drill',desc:'ports & protocols · 10',n:10,gen:portQuestion},
 {id:'http',name:'HTTP Status Drill',desc:'200 to 504 · 10',n:10,gen:httpQuestion},
 {id:'cloudmap',name:'Cloud Rosetta',desc:'AWS ↔ Azure ↔ GCP · 10',n:10,gen:cloudQuestion},
 {id:'phrasal',name:'Tech English',desc:'phrasal verbs at work · 10',n:10,gen:phrasalQuestion},
 {id:'frvocab',name:'French Blitz',desc:'IT vocabulary + 🔊 · 10',n:10,gen:()=>vocabQuestion('fr')},
 {id:'esvocab',name:'Spanish Blitz',desc:'IT vocabulary + 🔊 · 10',n:10,gen:()=>vocabQuestion('es')},
];
const DRILL_MODES=DRILLS.map(d=>d.id);
