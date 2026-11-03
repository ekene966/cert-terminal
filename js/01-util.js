'use strict';
/* ============ UTILITIES ============ */
const $=id=>document.getElementById(id);
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const pad=n=>String(n).padStart(2,'0');
const localDate=(d=new Date())=>`${d.getFullYear()}-${pad(d.getMonth()+1)}-${pad(d.getDate())}`;
const dayNum=s=>{const [y,m,d]=s.split('-').map(Number);return Math.round(Date.UTC(y,m-1,d)/864e5)};
const addDays=(s,n)=>{const [y,m,d]=s.split('-').map(Number);return localDate(new Date(y,m-1,d+n))};
const shuffle=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const pick=a=>a[Math.floor(Math.random()*a.length)];
const hash=s=>{let h=5381;for(const c of String(s))h=((h<<5)+h+c.charCodeAt(0))|0;return 'q'+(h>>>0).toString(36)};
let toastT;
function toast(msg,kind='g'){const t=$('toast');t.className='toast '+kind;t.textContent=msg;clearTimeout(toastT);toastT=setTimeout(()=>t.classList.add('h'),4500)}

/* ---- tiny safe markdown for AI text ---- */
/* question text with optional fenced exhibits (``` ... ```) -> prose paragraphs and monospaced boxes */
function kwHi(h){return h.replace(/\b(not|except|least)\b/gi,'<b class="kw">$1</b>').replace(/\b(BEST|FIRST|MOST|ONLY|ALWAYS|NEVER)\b/g,'<b class="kw">$1</b>')}
function qHtml(src){
  return String(src??'').split(/```[^\n]*\n?([\s\S]*?)```/g).map((part,i)=>i%2?`<pre class="codebox exhibit">${esc(part.replace(/\n+$/,''))}</pre>`:(part.trim()?`<span style="display:block;white-space:pre-wrap">${kwHi(esc(part.trim()))}</span>`:'')).join('');
}
function md(src){
  return String(src??'').split(/(```[\s\S]*?```)/g).map(part=>{
    if(part.startsWith('```')) return '<pre>'+esc(part.replace(/^```\w*\n?/,'').replace(/```$/,''))+'</pre>';
    let t=esc(part);
    t=t.replace(/^#{1,3} (.+)$/gm,'<b class="c">$1</b>').replace(/`([^`\n]+)`/g,'<code>$1</code>').replace(/\*\*([^*\n]+)\*\*/g,'<b>$1</b>');
    t=t.replace(/^\s*[-*] (.+)$/gm,'<li>$1</li>').replace(/(?:<li>.*<\/li>\n?)+/g,m=>'<ul class="md">'+m.replace(/\n/g,'')+'</ul>');
    t=t.replace(/^\s*\d{1,2}[.)] (.+)$/gm,'<oli>$1</oli>').replace(/(?:<oli>.*<\/oli>\n?)+/g,m=>'<ol class="md">'+m.replace(/\n/g,'').replace(/<(\/?)oli>/g,'<$1li>')+'</ol>');
    t=t.replace(/^-{3,}$/gm,'<hr>');
    t=t.replace(/(?:^[ \t]*\|.+\|[ \t]*$\n?){2,}/gm,blk=>{const rows=blk.trim().split('\n').map(r=>r.trim().replace(/^\||\|$/g,'').split('|').map(c=>c.trim()));const sep=rows.length>1&&rows[1].every(c=>/^:?-{2,}:?$/.test(c));const head=sep?rows[0]:null,body=rows.filter((r,i)=>!(sep&&(i===0||i===1)));return '<div class="tbl-wrap"><table class="md-t">'+(head?'<thead><tr>'+head.map(c=>'<th>'+c+'</th>').join('')+'</tr></thead>':'')+'<tbody>'+body.map(r=>'<tr>'+r.map(c=>'<td>'+c+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>'});
    return t.replace(/\n/g,'<br>').replace(/<br>(<(?:ul|ol|div|hr)\b)/g,'$1').replace(/(<\/(?:ul|ol|div)>|<hr>)<br>/g,'$1');
  }).join('');
}

/* ---- subnet math (pure) ---- */
const ip2int=ip=>ip.split('.').reduce((a,o)=>a*256+(+o),0);
const int2ip=n=>[24,16,8,0].map(s=>Math.floor(n/2**s)%256).join('.');
const maskInt=c=>c===0?0:(0xFFFFFFFF<<(32-c))>>>0;
const cidr2mask=c=>int2ip(maskInt(c));
function subnetQuestion(){
  const kind=pick(['net','bcast','hosts','first','last','mask','subnets']);
  const c=17+Math.floor(Math.random()*14); // /17../30
  const a=pick([10,172,192]);
  const ip=a===192?`192.168.${Math.floor(Math.random()*256)}.${Math.floor(Math.random()*256)}`:a===172?`172.${16+Math.floor(Math.random()*16)}.${Math.floor(Math.random()*256)}.${Math.floor(Math.random()*256)}`:`10.${Math.floor(Math.random()*256)}.${Math.floor(Math.random()*256)}.${Math.floor(Math.random()*256)}`;
  const m=maskInt(c),n=(ip2int(ip)&m)>>>0,bc=(n|(~m>>>0))>>>0,hosts=2**(32-c)-2;
  const o=Math.floor((c-1)/8),mo=(m>>>(24-8*o))&255,blk=256-mo,io=(ip2int(ip)>>>(24-8*o))&255,no=Math.floor(io/blk)*blk;
  const work=`/${c} = mask ${cidr2mask(c)}. Interesting octet is #${o+1}: block size = 256 − ${mo} = ${blk}. ${io} falls in the block starting at ${no}, so network ${int2ip(n)}, broadcast ${int2ip(bc)}, usable ${int2ip(n+1)} – ${int2ip(bc-1)} (${hosts} hosts = 2^${32-c} − 2).`;
  const q={type:'type',drill:true,kind:'subnet',domain:'Fundamentals',kw:'subnetting',placeholder:'answer',explain:work};
  if(kind==='net')return{...q,prompt:`What is the NETWORK address of ${ip}/${c}?`,accept:[int2ip(n)]};
  if(kind==='bcast')return{...q,prompt:`What is the BROADCAST address of ${ip}/${c}?`,accept:[int2ip(bc)]};
  if(kind==='first')return{...q,prompt:`What is the FIRST usable host address in ${ip}/${c}?`,accept:[int2ip(n+1)]};
  if(kind==='last')return{...q,prompt:`What is the LAST usable host address in ${ip}/${c}?`,accept:[int2ip(bc-1)]};
  if(kind==='hosts')return{...q,prompt:`How many usable hosts are in a /${c} network?`,accept:[String(hosts)],explain:`2^(32−${c}) − 2 = 2^${32-c} − 2 = ${hosts}. Subtract 2 for the network and broadcast addresses.`};
  if(kind==='mask')return{...q,prompt:`What is the dotted-decimal subnet mask for /${c}?`,accept:[cidr2mask(c)],explain:`/${c} = ${c} one-bits: ${'1'.repeat(c)}${'0'.repeat(32-c)} → ${cidr2mask(c)}.`};
  const b=1+Math.floor(Math.random()*5);
  return{...q,prompt:`You subnet 192.168.1.0/24 into /${24+b} subnets. How many subnets do you get?`,accept:[String(2**b)],explain:`Borrowed bits = ${b}, so subnets = 2^${b} = ${2**b}. Each has ${2**(8-b)-2} usable hosts.`};
}

/* ---- Cisco IOS command normalisation (pure) ---- */
const IOS_KW=['enable','disable','configure','terminal','interface','exit','end','hostname','switchport','mode','access','trunk','vlan','allowed','native','ip','address','route','ospf','router','network','area','shutdown','no','description','password','secret','line','console','vty','login','local','service','banner','motd','show','running-config','startup-config','copy','write','access-list','access-group','permit','deny','any','host','standard','extended','nat','inside','outside','source','static','list','overload','dhcp','pool','default-router','dns-server','spanning-tree','portfast','port-security','maximum','violation','sticky','mac-address','ntp','server','domain-name','crypto','key','generate','rsa','transport','input','ssh','version','brief','channel-group','active','passive','standby','name','gigabitethernet','fastethernet','loopback','serial','exec-timeout','logging','snmp-server','community','clock','timezone'];
const IOS_ALIAS={sh:'show',en:'enable',wr:'write',int:'interface',conf:'configure'};
function iosTokens(cmd){
  const raw=String(cmd).trim().toLowerCase().split(/\s+/).filter(Boolean),out=[];
  const IF=/^(gigabitethernet|gigabit|gig|gi|g|fastethernet|fa|f|loopback|lo|serial|se|s)(\d[\d\/.]*)$/,IFT=/^(gigabitethernet|gigabit|gig|gi|fastethernet|fa|loopback|lo|serial)$/;
  const fix=t=>({gigabit:'gigabitethernet',gig:'gigabitethernet',gi:'gigabitethernet',g:'gigabitethernet',fa:'fastethernet',f:'fastethernet',lo:'loopback',se:'serial',s:'serial'}[t]||t);
  for(let i=0;i<raw.length;i++){
    let x=raw[i],m=x.match(IF);
    if(m){out.push(fix(m[1])+m[2]);continue}
    if(IFT.test(x)&&raw[i+1]&&/^\d/.test(raw[i+1])){out.push(fix(x)+raw[i+1]);i++;continue}
    if(x==='t'&&out[out.length-1]==='configure'){out.push('terminal');continue}
    if(IOS_ALIAS[x]){out.push(IOS_ALIAS[x]);continue}
    if(IOS_KW.includes(x)){out.push(x);continue}
    const c=IOS_KW.filter(k=>k.startsWith(x));
    out.push(x.length>=2&&c.length===1?c[0]:x);
  }
  return out;
}
const iosNorm=c=>iosTokens(c).join(' ');
function iosTransition(mode,n){
  const t=n.split(' ');
  if(n==='enable')return mode==='user'?'priv':mode;
  if(n==='disable')return mode==='priv'?'user':mode;
  if(n==='configure terminal')return mode==='priv'?'config':mode;
  if(n==='end')return mode.startsWith('config')?'priv':mode;
  if(n==='exit'){if(mode==='config')return'priv';if(mode.startsWith('config-'))return'config';if(mode==='priv')return'user';return mode}
  if(mode.startsWith('config')){
    if(t[0]==='interface')return'config-if';if(t[0]==='line')return'config-line';if(t[0]==='router')return'config-router';
    if(t[0]==='vlan')return'config-vlan';if(n.startsWith('ip dhcp pool'))return'config-dhcp';
  }
  return mode;
}
const IOS_SUFFIX={user:'>',priv:'#',config:'(config)#','config-if':'(config-if)#','config-line':'(config-line)#','config-router':'(config-router)#','config-vlan':'(config-vlan)#','config-dhcp':'(dhcp-config)#'};
const IOS_HELP={user:'enable  exit  ping  show',priv:'configure terminal  copy  disable  exit  ping  show  write',config:'access-list  banner  enable secret  hostname  interface  ip  line  no  router  service  spanning-tree  vlan  end  exit','config-if':'channel-group  description  ip  no  shutdown  standby  switchport  exit  end','config-line':'exec-timeout  login  password  transport  exit  end','config-router':'network  passive-interface  router-id  exit  end','config-vlan':'name  state  exit  end','config-dhcp':'default-router  dns-server  network  exit  end'};
function cmdMatches(env,input,step){
  const cands=[step.command,...(step.alternates||[])];
  if(env==='cisco'){const n=iosNorm(input);return cands.some(c=>iosNorm(c)===n)}
  const clean=s=>s.trim().replace(/\s+/g,' ');
  const strip=s=>clean(s).replace(/^sudo /,'');
  return cands.some(c=>clean(c)===clean(input)||strip(c)===strip(input));
}
