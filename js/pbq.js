'use strict';
/* CERT//TERMINAL — performance-based question engine. Classic script: shares one global scope with the other js/*.js files (load order in index.html). */
/* ============ PBQ ENGINE (performance-based questions) ============ */
const f1=x=>Math.round(x*10)/10;
const ansDone=a=>typeof a==='number'?a>=0:!!(a&&a.t);
const ipToInt=s=>{const p=String(s).trim().split('.');if(p.length!==4)return null;let n=0;for(const x of p){if(!/^\d{1,3}$/.test(x)||+x>255)return null;n=n*256+ +x}return n};
const intToIp=n=>[24,16,8,0].map(b=>Math.floor(n/2**b)%256).join('.');
function subnetInfo(ip,prefix){
  const a=ipToInt(ip);if(a===null||!Number.isInteger(prefix)||prefix<0||prefix>32)return null;
  const size=2**(32-prefix),net=Math.floor(a/size)*size,bc=net+size-1,mask=2**32-size;
  return{network:intToIp(net),broadcast:intToIp(bc),first:intToIp(prefix>=31?net:net+1),last:intToIp(prefix>=31?bc:bc-1),mask:intToIp(mask),wildcard:intToIp(size-1),hosts:String(prefix===32?1:prefix===31?2:size-2)};
}
const SUBNET_LABELS={network:'Network address',broadcast:'Broadcast address',first:'First usable host',last:'Last usable host',mask:'Subnet mask',wildcard:'Wildcard mask (ACL)',hosts:'Usable hosts'};
function genSubnet(rng=Math.random){
  const pick=a=>a[Math.floor(rng()*a.length)],prefix=20+Math.floor(rng()*11); // /20 .. /30
  const base=pick([[10,Math.floor(rng()*256)],[172,16+Math.floor(rng()*16)],[192,168]]);
  const ip=[base[0],base[1],Math.floor(rng()*256),1+Math.floor(rng()*254)].join('.');
  const others=['broadcast','first','last','mask','wildcard','hosts'].map(v=>[rng(),v]).sort((a,b)=>a[0]-b[0]).slice(0,3).map(x=>x[1]);
  const order=['network','broadcast','first','last','mask','wildcard','hosts'],fields=order.filter(f=>f==='network'||others.includes(f));
  return{kind:'subnet',domain:'Fundamentals',title:`Subnet ${ip}/${prefix}`,scenario:`A host has the address ${ip}/${prefix}. Work out the values below.`,ip,prefix,fields,why:'Block size = 2^(32 - prefix). The network address is the host address rounded down to a multiple of the block size; the broadcast is the last address of the block; usable hosts = block size - 2.',src:'gen'};
}
function fwEval(rules,p){
  for(const r of rules){
    if(!r)continue;
    if((r.src==='any'||r.src===p.src)&&(r.dst==='any'||r.dst===p.dst)&&(r.proto==='any'||r.proto===p.proto)&&(r.port==='any'||r.port===p.port))return r.act;
  }
  return 'deny';
}
const fwPortStr=p=>p.proto==='icmp'?'ICMP':p.proto.toUpperCase()+' '+p.port;
function pbqInit(q){
  if(q.kind==='match')return{v:q.items.map(()=>-1),t:false};
  if(q.kind==='order'){let v=q.items.map((_,i)=>i),n=0;do{v=shuffle(v);n++}while(n<20&&v.every((x,i)=>x===i)&&v.length>1);return{v,t:false}}
  if(q.kind==='fw')return{v:[],t:false};
  return{v:{},t:false};
}
// Returns {score:0..1, rows:[{label,ok,given,expected}]}
function pbqScore(q,v){
  const rows=[];
  if(q.kind==='match'){
    q.items.forEach((it,i)=>{const g=v&&v[i]>=0?q.choices[v[i]]:'(none)',e=q.choices[q.answer[i]];rows.push({label:it,ok:v&&v[i]===q.answer[i],given:g,expected:e})});
  }else if(q.kind==='order'){
    const cur=(v&&Array.isArray(v))?v:[];
    q.items.forEach((it,pos)=>{rows.push({label:'Step '+(pos+1),ok:cur[pos]===pos,given:cur[pos]!==undefined?q.items[cur[pos]]:'(none)',expected:it})});
  }else if(q.kind==='fw'){
    const rules=Array.isArray(v)?v:[];
    q.packets.forEach(p=>{const got=fwEval(rules,p);rows.push({label:`${p.src} → ${p.dst} · ${fwPortStr(p)}`,ok:got===p.expect,given:got.toUpperCase(),expected:p.expect.toUpperCase()})});
  }else if(q.kind==='subnet'){
    const info=subnetInfo(q.ip,q.prefix),val=v||{};
    q.fields.forEach(f=>{
      const given=String(val[f]||'').trim(),exp=info[f];
      let ok;if(f==='hosts')ok=/^\d+$/.test(given.replace(/,/g,''))&&given.replace(/,/g,'')===exp;else{const a=ipToInt(given),b=ipToInt(exp);ok=a!==null&&a===b}
      rows.push({label:SUBNET_LABELS[f],ok,given:given||'(blank)',expected:exp});
    });
  }
  const score=rows.length?rows.filter(r=>r.ok).length/rows.length:0;
  return{score:rows.length&&rows.every(r=>r.ok)?1:Math.min(.99,score),rows};
}
function pbqRowsHTML(res){
  return `<div class="tbl-wrap"><table><thead><tr><th></th><th>Item</th><th>Yours</th><th>Correct</th></tr></thead><tbody>${res.rows.map(r=>`<tr><td class="${r.ok?'g':'r'}">${r.ok?'✓':'✗'}</td><td>${esc(r.label)}</td><td class="${r.ok?'':'r'}">${esc(r.given)}</td><td class="g">${esc(r.expected)}</td></tr>`).join('')}</tbody></table></div>`;
}
function pbqReviewHTML(q,st,k){
  const res=pbqScore(q,ansDone(st)?st.v:null);
  return`<details class="mt"><summary>Q${k+1}. [Performance] ${esc(q.title)} · ${Math.round(res.score*100)}%</summary><div class="small" style="padding:6px 0"><p>${esc(q.scenario)}</p>${ansDone(st)?'':'<p class="r">(not attempted)</p>'}${pbqRowsHTML(res)}${q.why?`<p class="dim">${esc(q.why)}</p>`:''}</div></details>`;
}
function pbqBody(q,st,locked){
  const dis=locked?'disabled':'';
  if(q.kind==='match'){
    return`<div class="box mb"><div class="tbl-wrap"><table><tbody>${q.items.map((it,i)=>`<tr><td style="width:46%">${esc(it)}</td><td><select ${dis} aria-label="Match for ${esc(it)}" data-change="app.pbqPick(${i},this.value)"><option value="-1">— choose —</option>${q.choices.map((c,j)=>`<option value="${j}" ${st.v[i]===j?'selected':''}>${esc(c)}</option>`).join('')}</select></td></tr>`).join('')}</tbody></table></div><p class="tiny dim">Each choice can be used once, more than once, or not at all.</p></div>`;
  }
  if(q.kind==='order'){
    return`<div class="box mb"><p class="tiny dim">Put the steps in the correct order (first at the top).</p><ol class="md" style="padding-left:0;list-style:none">${st.v.map((idx,pos)=>`<li class="row" style="margin:4px 0;gap:6px"><span class="dim" style="width:22px">${pos+1}.</span><span class="grow">${esc(q.items[idx])}</span><button class="btn sm" ${dis} data-click="app.pbqMove(${pos},-1)" ${pos===0?'disabled':''} aria-label="Move up">▲</button><button class="btn sm" ${dis} data-click="app.pbqMove(${pos},1)" ${pos===st.v.length-1?'disabled':''} aria-label="Move down">▼</button></li>`).join('')}</ol></div>`;
  }
  if(q.kind==='fw'){
    const nodes=['any',...q.nodes],opt=(arr,cur)=>arr.map(x=>`<option value="${esc(x)}" ${x===cur?'selected':''}>${esc(x)}</option>`).join('');
    const req=q.packets.filter(p=>!p.hidden).map(p=>`<li>${esc(p.src)} → ${esc(p.dst)} · ${esc(fwPortStr(p))}: <b class="${p.expect==='allow'?'g':'r'}">${p.expect.toUpperCase()}</b></li>`).join('');
    const rules=st.v.map((r,i)=>`<tr><td class="dim">${i+1}</td><td><select ${dis} aria-label="Rule ${i+1} action" data-change="app.pbqRule(${i},'act',this.value)">${opt(['allow','deny'],r.act)}</select></td><td><select ${dis} aria-label="Rule ${i+1} source" data-change="app.pbqRule(${i},'src',this.value)">${opt(nodes,r.src)}</select></td><td><select ${dis} aria-label="Rule ${i+1} destination" data-change="app.pbqRule(${i},'dst',this.value)">${opt(nodes,r.dst)}</select></td><td><select ${dis} aria-label="Rule ${i+1} protocol" data-change="app.pbqRule(${i},'proto',this.value)">${opt(['any','tcp','udp','icmp'],r.proto)}</select></td><td><select ${dis} aria-label="Rule ${i+1} port" data-change="app.pbqRule(${i},'port',this.value)">${opt(['any',...q.ports],r.port)}</select></td><td><button class="btn sm" ${dis} data-click="app.pbqMove(${i},-1)" ${i===0?'disabled':''} aria-label="Move rule up">▲</button><button class="btn sm" ${dis} data-click="app.pbqMove(${i},1)" ${i===st.v.length-1?'disabled':''} aria-label="Move rule down">▼</button><button class="btn sm red" ${dis} data-click="app.pbqDelRule(${i})" aria-label="Delete rule">✕</button></td></tr>`).join('');
    return`<div class="box mb"><b class="c">Required behaviour</b><ul class="md small">${req}</ul><p class="tiny dim">Rules are checked top to bottom and the first match wins. Anything that matches no rule is denied. Everything not listed above must also end up blocked.</p></div>
    <div class="box mb"><div class="tbl-wrap"><table><thead><tr><th>#</th><th>Action</th><th>Source</th><th>Destination</th><th>Protocol</th><th>Port</th><th></th></tr></thead><tbody>${rules||'<tr><td colspan="7" class="dim">No rules yet: everything is denied.</td></tr>'}<tr><td class="dim">·</td><td colspan="6" class="dim">implicit: deny any any</td></tr></tbody></table></div>
    <div class="row mt"><button class="btn cyan sm" ${dis} data-click="app.pbqAddRule()" ${st.v.length>=q.maxRules?'disabled':''}>+ Add rule (${st.v.length}/${q.maxRules})</button></div></div>`;
  }
  // subnet
  return`<div class="box mb"><div class="tbl-wrap"><table><tbody>${q.fields.map(f=>`<tr><td style="width:46%"><label for="sn-${f}">${esc(SUBNET_LABELS[f])}</label></td><td><input id="sn-${f}" ${dis} class="grow" autocomplete="off" spellcheck="false" value="${esc((st.v||{})[f]||'')}" placeholder="${f==='hosts'?'number':'a.b.c.d'}" data-input="app.pbqField('${f}',this.value)"></td></tr>`).join('')}</tbody></table></div></div>`;
}

/* ---- built-in PBQs ---- */
const PBQ_BANK=[
 {kind:'match',domain:'Threats',title:'Name the attack',scenario:'Match each attack to the description that fits it best.',items:['Smishing','Vishing','Pharming','Whaling','Watering hole'],choices:['Phishing delivered by SMS text message','Phishing carried out over a phone call','Redirecting users to a fake site by tampering with name resolution','Phishing aimed at senior executives','Compromising a site the target group is known to visit','Flooding a service with traffic'],answer:[0,1,2,3,4],why:'Smishing = SMS, vishing = voice, pharming = DNS/hosts tampering, whaling = executives, watering hole = a trusted site the victims visit.'},
 {kind:'match',domain:'Concepts',title:'Classify the control',scenario:'Match each example to the control type that describes its function.',items:['A firewall rule that blocks inbound Telnet','A SIEM alert on repeated failed logins','Restoring from backup after ransomware','An "Authorized users only" warning banner','Extra monitoring because a legacy system cannot support MFA'],choices:['Preventive','Detective','Corrective','Deterrent','Compensating'],answer:[0,1,2,3,4],why:'Preventive stops it, detective notices it, corrective repairs the damage, deterrent discourages attempts, compensating substitutes when the normal control is not possible.'},
 {kind:'match',domain:'Governance',title:'Risk and recovery terms',scenario:'Match each term to its definition.',items:['SLE','ARO','ALE','RTO','RPO'],choices:['Asset value × exposure factor','Expected number of occurrences per year','SLE × ARO','Maximum acceptable time to restore a service','Maximum acceptable data loss measured in time','Cost of the control'],answer:[0,1,2,3,4],why:'ALE = SLE × ARO. RTO is about downtime; RPO is about how much data you can afford to lose.'},
 {kind:'order',domain:'Operations',title:'Incident response order',scenario:'Put the incident response phases in the correct order.',items:['Preparation','Detection','Analysis','Containment','Eradication','Recovery','Lessons learned'],why:'Prepare first, then detect and analyse, contain the spread, eradicate the cause, recover to normal service, and finish with lessons learned.'},
 {kind:'order',domain:'Operations',title:'Order of volatility',scenario:'When collecting evidence, capture the most volatile data first. Put these in order from most to least volatile.',items:['CPU registers and cache','RAM','Swap / page file','Disk','Remote logs and backups'],why:'Evidence that disappears fastest (registers, cache, RAM) is collected before slower storage such as disk and remote archives.'},
 {kind:'fw',domain:'Architecture',title:'Publish a web server safely',scenario:'Build the rule list for the edge firewall in front of a small web application.',nodes:['Internet','Web server','DB server','Admin PC'],ports:['22','80','443','3306'],maxRules:6,packets:[
   {src:'Internet',dst:'Web server',proto:'tcp',port:'80',expect:'allow'},{src:'Internet',dst:'Web server',proto:'tcp',port:'443',expect:'allow'},{src:'Admin PC',dst:'Web server',proto:'tcp',port:'22',expect:'allow'},{src:'Web server',dst:'DB server',proto:'tcp',port:'3306',expect:'allow'},
   {src:'Internet',dst:'Web server',proto:'tcp',port:'22',expect:'deny'},{src:'Internet',dst:'DB server',proto:'tcp',port:'3306',hidden:true,expect:'deny'},{src:'Admin PC',dst:'DB server',proto:'tcp',port:'3306',hidden:true,expect:'deny'},{src:'DB server',dst:'Internet',proto:'tcp',port:'443',hidden:true,expect:'deny'},{src:'Internet',dst:'Admin PC',proto:'tcp',port:'22',hidden:true,expect:'deny'},{src:'Internet',dst:'Web server',proto:'icmp',port:'',hidden:true,expect:'deny'}],
   why:'Allow only the four required flows and rely on the implicit deny for everything else. A broad "allow any" rule would expose the database and SSH.'},
 {kind:'fw',domain:'Architecture',title:'Management access only through the jump host',scenario:'Servers must be administered only through the jump host, while the branch network may use the application.',nodes:['Internet','Branch LAN','Jump host','Server'],ports:['22','443','3389'],maxRules:5,packets:[
   {src:'Jump host',dst:'Server',proto:'tcp',port:'22',expect:'allow'},{src:'Branch LAN',dst:'Server',proto:'tcp',port:'443',expect:'allow'},{src:'Branch LAN',dst:'Server',proto:'tcp',port:'22',expect:'deny'},{src:'Internet',dst:'Server',proto:'tcp',port:'443',expect:'deny'},
   {src:'Internet',dst:'Jump host',proto:'tcp',port:'22',hidden:true,expect:'deny'},{src:'Branch LAN',dst:'Server',proto:'tcp',port:'3389',hidden:true,expect:'deny'},{src:'Jump host',dst:'Server',proto:'tcp',port:'3389',hidden:true,expect:'deny'},{src:'Internet',dst:'Server',proto:'icmp',port:'',hidden:true,expect:'deny'}],
   why:'Allow SSH only from the jump host and HTTPS only from the branch. Unlisted flows (RDP, ICMP, internet access) fall to the implicit deny.'},
 {kind:'match',domain:'Fundamentals',title:'Match the protocol to its port',scenario:'Match each service to its well-known port.',items:['SSH','Telnet','DNS','HTTPS','SNMP agent queries','NTP','Syslog'],choices:['TCP 22','TCP 23','UDP/TCP 53','TCP 443','UDP 161','UDP 123','UDP 514'],answer:[0,1,2,3,4,5,6],why:'Learn these by heart: 22 SSH, 23 Telnet, 53 DNS, 443 HTTPS, 161 SNMP, 123 NTP, 514 Syslog.'},
 {kind:'match',domain:'Fundamentals',title:'OSI layer and data unit',scenario:'Match each layer to the name of its data unit.',items:['Layer 1 (Physical)','Layer 2 (Data Link)','Layer 3 (Network)','Layer 4 (Transport)'],choices:['Bits','Frames','Packets','Segments / datagrams'],answer:[0,1,2,3],why:'Bits, frames, packets, segments: from the bottom up.'},
 {kind:'match',domain:'Access',title:'Spanning Tree port roles',scenario:'Match each STP/RSTP port role to what it does.',items:['Root port','Designated port','Alternate port'],choices:['Best path toward the root bridge on a non-root switch','Forwarding port with the best path to the root on a segment','Blocking backup path to the root bridge (RSTP)','Port disabled by the administrator'],answer:[0,1,2],why:'Every non-root switch elects one root port; each segment gets one designated port; extra uplinks become alternate (blocking) ports in RSTP.'},
 {kind:'match',domain:'Net-Security',title:'Layer 2 security features',scenario:'Match each feature to the problem it solves.',items:['Port security','DHCP snooping','Dynamic ARP Inspection','802.1X'],choices:['Limits which and how many MAC addresses an access port may learn','Blocks rogue DHCP servers using trusted and untrusted ports','Validates ARP packets against the DHCP snooping binding table','Authenticates a device or user before the port is enabled'],answer:[0,1,2,3],why:'Port security limits MACs, DHCP snooping stops rogue servers, DAI stops ARP spoofing, 802.1X authenticates the endpoint.'},
 {kind:'order',domain:'Services',title:'DHCP: the four steps',scenario:'Put the DHCP exchange in order.',items:['Client broadcasts DISCOVER','Server sends OFFER','Client sends REQUEST','Server sends ACKNOWLEDGE'],why:'DORA: Discover, Offer, Request, Acknowledge.'},
 {kind:'order',domain:'Fundamentals',title:'TCP connection setup',scenario:'Put the TCP three-way handshake and first data in order.',items:['Client sends SYN','Server replies SYN-ACK','Client sends ACK','Application data is exchanged'],why:'SYN, SYN-ACK, ACK, then data.'},
 {kind:'order',domain:'Connectivity',title:'OSPF neighbour states',scenario:'Put the OSPF neighbour states in the order a healthy adjacency passes through them.',items:['Down','Init','2-Way','ExStart','Exchange','Loading','Full'],why:'Down → Init → 2-Way → ExStart → Exchange → Loading → Full.'},
 {kind:'fw',domain:'Net-Security',title:'ACL order matters: block the guest first',scenario:'Write the access list for the web server VLAN. Remember that the first matching entry wins.',nodes:['Guest PC','Staff PCs','Internet','Web server'],ports:['23','80','443'],maxRules:5,packets:[
   {src:'Staff PCs',dst:'Web server',proto:'tcp',port:'443',expect:'allow'},{src:'Internet',dst:'Web server',proto:'tcp',port:'443',expect:'allow'},{src:'Guest PC',dst:'Web server',proto:'tcp',port:'443',expect:'deny'},{src:'Staff PCs',dst:'Web server',proto:'tcp',port:'23',expect:'deny'},
   {src:'Guest PC',dst:'Web server',proto:'tcp',port:'80',hidden:true,expect:'deny'},{src:'Internet',dst:'Web server',proto:'tcp',port:'23',hidden:true,expect:'deny'},{src:'Staff PCs',dst:'Web server',proto:'tcp',port:'80',hidden:true,expect:'deny'}],
   why:'Put the specific "deny Guest PC" entry above the broader "permit any to the web server on 443". Otherwise the guest matches the permit first.'},
 {kind:'match',domain:'CCP-Tech',title:'Pick the AWS service',scenario:'Match each service to what it does.',items:['Amazon S3','Amazon EC2','AWS Lambda','Amazon RDS','Amazon CloudFront','Amazon Route 53','Amazon VPC'],choices:['Object storage','Resizable virtual servers','Run code without managing servers','Managed relational databases','Content delivery network','DNS and domain registration','Logically isolated virtual network'],answer:[0,1,2,3,4,5,6],why:'S3 stores objects, EC2 gives virtual servers, Lambda is serverless compute, RDS is managed SQL, CloudFront is the CDN, Route 53 is DNS, VPC is your private network.'},
 {kind:'match',domain:'CCP-Sec',title:'Shared responsibility: who owns it?',scenario:'For each task, decide who is responsible under the AWS shared responsibility model.',items:['Physical security of the data centres','Patching the guest OS on an EC2 instance','Configuring security group rules','The hypervisor and host virtualisation layer','Employee security awareness and training'],choices:['AWS','Customer','Shared'],answer:[0,1,1,0,2],why:'AWS secures the cloud itself (facilities, hypervisor); the customer secures what they put in it (guest OS, security groups). Awareness and training is a shared control.'},
 {kind:'match',domain:'CCP-Bill',title:'EC2 pricing options',scenario:'Match each pricing option to its description.',items:['On-Demand','Savings Plans / Reserved','Spot'],choices:['Pay per use with no commitment','Lower price in exchange for a 1 or 3 year usage commitment','Deep discount on spare capacity that can be interrupted'],answer:[0,1,2],why:'On-Demand is flexible, commitments save money for steady workloads, and Spot suits interruptible jobs.'},
 {kind:'match',domain:'LX-Sys',title:'Which command?',scenario:'Match each command to its purpose.',items:['chmod','chown','journalctl','ss','systemctl','grep','find','tar'],choices:['Change file permissions','Change file owner and group','Read systemd journal logs','List sockets and listening ports','Manage systemd services','Search text by pattern','Search for files by attributes','Create or extract archives'],answer:[0,1,2,3,4,5,6,7],why:'Standard administration tools: chmod/chown for access, journalctl/ss/systemctl for troubleshooting, grep/find for searching, tar for archives.'},
 {kind:'order',domain:'LX-Sys',title:'Linux boot sequence',scenario:'Put the boot process in order.',items:['Firmware (UEFI/BIOS) runs POST','Bootloader (GRUB2) loads','Kernel loads and mounts the initramfs','systemd starts as PID 1','Default target is reached and the login prompt appears'],why:'Firmware, bootloader, kernel, init system, then the target/login.'},
 {kind:'match',domain:'LX-Sec',title:'Octal permissions',scenario:'Match each octal mode to its symbolic form.',items:['755','644','600','700','777'],choices:['rwxr-xr-x','rw-r--r--','rw-------','rwx------','rwxrwxrwx'],answer:[0,1,2,3,4],why:'Read = 4, write = 2, execute = 1, summed for owner, group and others.'},
 {kind:'match',domain:'CS-Arch',title:'Security models',scenario:'Match each security model to its focus.',items:['Bell-LaPadula','Biba','Clark-Wilson','Brewer-Nash'],choices:['Confidentiality: no read up, no write down','Integrity: no read down, no write up','Integrity through well-formed transactions and separation of duties','Prevents conflicts of interest (Chinese Wall)'],answer:[0,1,2,3],why:'Bell-LaPadula protects confidentiality; Biba and Clark-Wilson protect integrity; Brewer-Nash separates competing clients.'},
 {kind:'match',domain:'CS-IAM',title:'Access control models',scenario:'Match each model to how access is decided.',items:['DAC','MAC','RBAC','ABAC'],choices:['The resource owner decides who gets access','The system enforces access using labels and clearances','Access follows the user\'s job role','A policy evaluates attributes of the user, resource and environment'],answer:[0,1,2,3],why:'Discretionary = owner, Mandatory = labels, Role-based = job function, Attribute-based = policy over attributes.'},
 {kind:'order',domain:'CS-Asset',title:'Data lifecycle',scenario:'Put the stages of the data lifecycle in order.',items:['Create','Store','Use','Share','Archive','Destroy'],why:'Create, store, use, share, archive, destroy.'},
 {kind:'order',domain:'Git',title:'Saving work with Git',scenario:'Put these steps in order to publish a change.',items:['Edit the files','git add the changed files','git commit with a message','git push to the remote'],why:'Changes are staged, committed locally, then pushed.'},
].map(e=>({...e,src:'bank'}));

/* ---- selection ---- */
function pbqPoolFor(track,extra){
  const doms=new Set(DOMAINS.filter(d=>d.cert===track).map(d=>d.short));
  return[...PBQ_BANK,...(extra||[])].filter(e=>doms.has(e.domain));
}
function pbqAllExtra(){const a=(typeof app!=='undefined'&&app.state&&app.state.packQ&&app.state.packQ.pbq)||[];return a}
function pbqSelect(track,count,rng){
  const hid=hiddenSet();
  const pool=pbqPoolFor(track,pbqAllExtra()).filter(e=>!hid.has(bankId(e.title)));
  const want=Math.min(Math.round(count*.12),pool.length+(track==='CCNA'?99:0));
  const out=[];
  if(track==='CCNA'){const nSub=Math.min(Math.max(1,Math.ceil(want/3)),want);for(let i=0;i<nSub;i++)out.push(genSubnet(rng))}
  const rest=shuffle(pool);
  while(out.length<want&&rest.length)out.push(rest.shift());
  return shuffle(out).map(mkPbq);
}
function mkPbq(e){
  const q={type:'pbq',src:e.src||'bank',kind:e.kind,domain:e.domain,title:e.title,scenario:e.scenario||'',why:e.why||''};
  if(e.kind==='match'){const ord=shuffle(e.choices.map((_,i)=>i));q.items=e.items;q.choices=ord.map(i=>e.choices[i]);q.answer=e.answer.map(a=>ord.indexOf(a))}
  else if(e.kind==='order'){q.items=e.items}
  else if(e.kind==='fw'){q.nodes=e.nodes;q.ports=e.ports;q.packets=e.packets;q.maxRules=e.maxRules||6}
  else{q.ip=e.ip;q.prefix=e.prefix;q.fields=e.fields}
  return q;
}
// strict validation for imported PBQs (used by the pack importer)
function validatePbq(e){
  const bad=m=>{throw new Error(m)};
  if(!e||typeof e!=='object')bad('not an object');
  const str=(v,n)=>{if(typeof v!=='string'||!v.trim()||v.length>300)bad(n+' must be a short non-empty string');return v.trim()};
  const out={kind:e.kind,domain:str(e.domain,'domain'),title:str(e.title,'title'),scenario:String(e.scenario||'').slice(0,500),why:String(e.why||'').slice(0,600)};
  if(e.kind==='match'){
    if(!Array.isArray(e.items)||e.items.length<2||e.items.length>10)bad('match needs 2-10 items');
    if(!Array.isArray(e.choices)||e.choices.length<2||e.choices.length>12)bad('match needs 2-12 choices');
    if(!Array.isArray(e.answer)||e.answer.length!==e.items.length||e.answer.some(a=>!Number.isInteger(a)||a<0||a>=e.choices.length))bad('answer must hold one valid choice index per item');
    out.items=e.items.map((x,i)=>str(x,'item '+(i+1)));out.choices=e.choices.map((x,i)=>str(x,'choice '+(i+1)));
    if(new Set(out.choices).size!==out.choices.length)bad('choices must be unique');out.answer=e.answer;
  }else if(e.kind==='order'){
    if(!Array.isArray(e.items)||e.items.length<3||e.items.length>10)bad('order needs 3-10 items (listed in the CORRECT order)');
    out.items=e.items.map((x,i)=>str(x,'item '+(i+1)));if(new Set(out.items).size!==out.items.length)bad('order items must be unique');
  }else if(e.kind==='fw'){
    if(!Array.isArray(e.nodes)||e.nodes.length<2||e.nodes.length>8||e.nodes.includes('any'))bad('fw needs 2-8 nodes (not named "any")');
    if(!Array.isArray(e.ports)||e.ports.length<1||e.ports.length>8||e.ports.some(p=>!/^\d{1,5}$/.test(String(p))))bad('fw ports must be numbers');
    if(!Array.isArray(e.packets)||e.packets.length<3||e.packets.length>20)bad('fw needs 3-20 packets');
    out.nodes=e.nodes.map(String);out.ports=e.ports.map(String);out.maxRules=Math.min(8,Math.max(2,+e.maxRules||6));
    out.packets=e.packets.map((p,i)=>{
      if(!out.nodes.includes(p.src)||!out.nodes.includes(p.dst))bad('packet '+(i+1)+' uses an unknown node');
      if(!['tcp','udp','icmp'].includes(p.proto))bad('packet '+(i+1)+' protocol must be tcp, udp or icmp');
      if(p.proto!=='icmp'&&!out.ports.includes(String(p.port)))bad('packet '+(i+1)+' port is not in ports');
      if(!['allow','deny'].includes(p.expect))bad('packet '+(i+1)+' expect must be allow or deny');
      return{src:p.src,dst:p.dst,proto:p.proto,port:p.proto==='icmp'?'':String(p.port),expect:p.expect,hidden:!!p.hidden};
    });
    if(!out.packets.some(p=>p.expect==='allow')||!out.packets.some(p=>p.expect==='deny'))bad('fw needs at least one allow and one deny packet');
    // the question must be solvable: the ideal rule list (one allow per allowed packet) must reproduce every expectation
    const ideal=out.packets.filter(p=>p.expect==='allow').map(p=>({act:'allow',src:p.src,dst:p.dst,proto:p.proto,port:p.proto==='icmp'?'any':p.port}));
    if(out.packets.some(p=>fwEval(ideal,p)!==p.expect))bad('fw is not solvable with explicit allow rules; check your expectations');
  }else bad('unknown kind "'+e.kind+'" (use match, order or fw)');
  return out;
}
