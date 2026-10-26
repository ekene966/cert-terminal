'use strict';
/* v13: Cisco IOS simulator engine (pure logic, no DOM) + CCNA hands-on labs.
   A small but real model: it keeps device state (VLANs, interfaces, routes, OSPF, ACLs, NAT, DHCP, SSH, port security),
   parses commands with IOS-style abbreviation, modes, "no" forms, "?" help and error carets, and builds show output from the state.
   It supports only a documented subset of IOS. Anything else answers "% Invalid input detected". It is practice, not a replacement for Packet Tracer. */

const IOS_TYPES=[['GigabitEthernet','g'],['FastEthernet','f'],['Ethernet','e'],['Loopback','l'],['Vlan','v'],['Serial','s']];
const IOS_SHORT={GigabitEthernet:'Gi',FastEthernet:'Fa',Ethernet:'Et',Loopback:'Lo',Vlan:'Vl',Serial:'Se'};
const IOS_PORTS={telnet:23,ssh:22,www:80,http:80,https:443,443:443,ftp:21,smtp:25,domain:53,dns:53,pop3:110,ntp:123,snmp:161,tftp:69};
const IOS_PROMPT={user:'>',priv:'#',config:'(config)#','config-if':'(config-if)#','config-subif':'(config-subif)#','config-line':'(config-line)#','config-router':'(config-router)#','config-vlan':'(config-vlan)#','config-std-nacl':'(config-std-nacl)#','config-ext-nacl':'(config-ext-nacl)#','dhcp-config':'(dhcp-config)#'};
const IOS_CFG_MODES=['config','config-if','config-subif','config-line','config-router','config-vlan','config-std-nacl','config-ext-nacl','dhcp-config'];

function iosIfName(raw){
  const m=String(raw).replace(/\s+/g,'').match(/^([A-Za-z]+)(\d[\d\/.]*)$/);if(!m)return null;
  const t=m[1].toLowerCase();
  const hit=IOS_TYPES.find(([full])=>full.toLowerCase().startsWith(t));
  return hit?hit[0]+m[2]:null;
}
const iosShort=n=>n.replace(/^([A-Za-z]+)/,(x)=>IOS_SHORT[x]||x);
const ipRe=/^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})$/;
const ipOk=s=>{const m=ipRe.exec(s||'');return !!m&&m.slice(1).every(x=>+x<=255)};
const ip2n=s=>s.split('.').reduce((a,o)=>a*256+(+o),0);
const n2ip=n=>[24,16,8,0].map(b=>Math.floor(n/2**b)%256).join('.');
const maskOk=s=>{if(!ipOk(s))return false;const n=ip2n(s);let seen0=false;for(let i=31;i>=0;i--){const b=Math.floor(n/2**i)%2;if(!b)seen0=true;else if(seen0)return false}return true};
const maskLen=s=>ip2n(s).toString(2).replace(/0/g,'').length;
const netOf=(ip,mask)=>n2ip(Math.floor(ip2n(ip)/2**(32-maskLen(mask)))*2**(32-maskLen(mask)));
const inNet=(ip,net,mask)=>maskLen(mask)===0||netOf(ip,mask)===net;
const wcInfo=(ip,wc)=>{const w=ip2n(wc);return n=>((ip2n(n)^ip2n(ip))&(~w>>>0))===0};   // address matches ip with wildcard bits ignored

class IosErr extends Error{constructor(msg,col){super(msg);this.col=col}}

class IosDevice{
  constructor(spec){
    this.spec=spec;this.kind=spec.type||'router';this.mode=spec.start||'priv';this.ctx=null;this.hist=[];this.canon=[];this.saved=false;
    this.cfg={hostname:spec.host||'Router',secret:null,enablePw:null,svcEnc:false,banner:null,domain:null,lookup:true,rsa:0,users:{},sshV:null,
      con:{pw:null,login:false},vty:{pw:null,login:false,loginLocal:false,transport:null,aclIn:null},vlans:{1:'default'},ifs:{},routes:[],ospf:null,
      acls:{},natPools:{},natRules:[],dhcpEx:[],dhcpPools:{},defGw:null};
    for(const [n,up] of (spec.interfaces||[]))this.mkIf(n,!!up);
    this.regs=IosDevice.registry();
    for(const v of Object.keys(spec.vlans||{}))this.cfg.vlans[v]=spec.vlans[v];
    const keep=this.mode;this.mode='config';
    for(const l of (spec.init||[]))this.run(l,true);
    this.mode=keep;this.ctx=null;this.hist=[];this.canon=[];this.saved=true;
  }
  mkIf(name,connected){
    if(this.cfg.ifs[name])return this.cfg.ifs[name];
    const sub=/\./.test(name),vl=/^Vlan/.test(name);
    const lo=/^Loopback/.test(name),shut=sub||lo?false:vl?name==='Vlan1':this.kind==='router';
    return this.cfg.ifs[name]={name,connected:sub||vl||lo?true:connected,shut,ip:null,mask:null,desc:null,
      sw:{mode:null,access:1,allowed:null,native:1},encap:null,natSide:null,aclIn:null,aclOut:null,helper:[],psec:null,ospfArea:null,ospfPid:null,sub};
  }
  host(){return this.cfg.hostname}
  prompt(){return this.host()+(IOS_PROMPT[this.mode]||'#')}
  isSwitchport(i){return this.kind==='switch'&&!/^Vlan|^Loopback/.test(i.name)}
  ifUp(i){
    if(i.shut||!i.connected)return false;
    if(i.sub){const p=this.cfg.ifs[i.name.split('.')[0]];if(!p||p.shut||!p.connected)return false}
    return true;
  }
  /* ---------- parsing ---------- */
  static registry(){
    if(IosDevice._reg)return IosDevice._reg;
    const R=[];const reg=(modes,pat,fn,only)=>R.push({modes:[].concat(modes),pat,toks:pat.split(' '),fn,only});
    IosDevice._def(reg);return IosDevice._reg=R;
  }
  /* try to match tokens against one pattern. returns {full,partial,upto} */
  static match(entry,tokens){
    let ti=0;
    for(const pt of entry.toks){
      if(pt.startsWith('<')){
        if(ti>=tokens.length)return {full:false,incomplete:true,upto:ti};
        if(pt.endsWith('...>')){ti=tokens.length;continue}
        ti++;continue;
      }
      if(ti>=tokens.length)return {full:false,incomplete:true,upto:ti};
      if(!pt.startsWith(tokens[ti].toLowerCase()))return {full:false,incomplete:false,upto:ti};
      ti++;
    }
    if(ti<tokens.length)return {full:false,incomplete:false,upto:ti};
    return {full:true,upto:ti};
  }
  candidates(mode,neg){
    return this.regs.filter(e=>e.modes.includes(mode)&&(!e.only||e.only===this.kind));
  }
  /* returns {entry,args} or throws IosErr */
  resolve(tokens,mode,cols){
    let best=null,furthest=0,incompl=false,ambiguous=null;
    const modesToTry=[mode];if(IOS_CFG_MODES.includes(mode)&&mode!=='config')modesToTry.push('config');
    for(const md of modesToTry){
      const full=[];
      for(const e of this.candidates(md)){
        const r=IosDevice.match(e,tokens);
        if(r.full)full.push(e);else{if(r.upto>furthest){furthest=r.upto;incompl=!!r.incomplete}else if(r.upto===furthest&&r.incomplete)incompl=true}
      }
      if(full.length){
        const exact=full.filter(e=>e.toks.every((p,i)=>p.startsWith('<')||p===tokens[i].toLowerCase()));
        let pick=exact.length===1?exact[0]:null;
        if(!pick){
          const lit=full.map(e=>e.toks.filter(p=>!p.startsWith('<')).join(' '));
          const uniq=[...new Set(full.map((e,i)=>e.pat))];
          if(full.length===1)pick=full[0];
          else{
            // prefer the pattern with the most literal tokens; same literal prefix across patterns = fine, pick the longest literal match
            const score=e=>e.toks.filter(p=>!p.startsWith('<')).length;
            const m=Math.max(...full.map(score)),top=full.filter(e=>score(e)===m);
            const heads=new Set(top.map(e=>e.toks.filter(p=>!p.startsWith('<')).join(' ')));
            if(top.length===1||heads.size===1)pick=top[0];else{ambiguous=tokens[0];}
          }
        }
        if(pick){best={entry:pick,mode:md};break}
        if(ambiguous)break;
      }
    }
    if(ambiguous)throw new IosErr('% Ambiguous command:  "'+tokens.join(' ')+'"',-1);
    if(!best){
      if(incompl&&furthest>=tokens.length)throw new IosErr('% Incomplete command.',-1);
      throw new IosErr("% Invalid input detected at '^' marker.",cols[Math.min(furthest,tokens.length-1)]);
    }
    const args=[];
    best.entry.toks.forEach((p,i)=>{
      if(p.startsWith('<')){if(p.endsWith('...>'))args.push(tokens.slice(i).join(' '));else args.push(tokens[i])}
    });
    return {entry:best.entry,args,mode:best.mode};
  }
  /* run one line. returns {out, err, col} where col is the caret column inside the typed line */
  run(raw,silent){
    let line=String(raw||'').replace(/\s+$/,'');
    const trimmedLead=line.length-line.trimStart().length;line=line.trimStart();
    if(!line)return {out:''};
    if(line.startsWith('!'))return {out:''};
    let filter=null;
    const pm=line.match(/^(.*?)\s*\|\s*(include|exclude|begin|section)\s+(.+)$/i);
    if(pm){line=pm[1];filter={t:pm[2].toLowerCase(),p:pm[3].trim()}}
    const cols=[];const tokens=[];const re=/\S+/g;let m;while((m=re.exec(line))){tokens.push(m[0]);cols.push(m.index+trimmedLead)}
    let neg=false,mode=this.mode,t=tokens.slice(),c=cols.slice();
    try{
      if(IOS_CFG_MODES.includes(this.mode)&&t[0].toLowerCase()==='do'){t.shift();c.shift();mode='priv';if(!t.length)throw new IosErr('% Incomplete command.',-1)}
      else if(IOS_CFG_MODES.includes(this.mode)&&t[0].toLowerCase()==='no'){neg=true;t.shift();c.shift();if(!t.length)throw new IosErr('% Incomplete command.',-1)}
      const r=this.resolve(t,mode,c);
      const out=r.entry.fn(this,r.args,neg,r.mode,t);
      if(!silent){this.hist.push(line);this.canon.push(r.entry.pat);if(IOS_CFG_MODES.includes(r.mode))this.saved=false}
      this.lastOk=true;
      return {out:this.applyFilter(typeof out==='string'?out:'',filter)};
    }catch(e){
      if(!(e instanceof IosErr))throw e;
      this.lastOk=false;
      return {out:'',err:e.message,col:e.col};
    }
  }
  applyFilter(out,f){
    if(!f||!out)return out;
    const L=out.split('\n'),p=f.p.toLowerCase(),has=l=>l.toLowerCase().includes(p);
    if(f.t==='include')return L.filter(has).join('\n');
    if(f.t==='exclude')return L.filter(l=>!has(l)).join('\n');
    if(f.t==='begin'){const i=L.findIndex(has);return i<0?'':L.slice(i).join('\n')}
    const res=[];let on=false;
    for(const l of L){if(has(l)&&!/^\s/.test(l)){on=true;res.push(l)}else if(on&&/^\s/.test(l))res.push(l);else if(on&&!/^\s/.test(l)){on=false;if(has(l)){on=true;res.push(l)}}}
    return res.join('\n');
  }
  /* "?" help: what can come next after the typed text (the text ends with a space for "next word" help) */
  help(text){
    const endsSpace=/\s$/.test(text),toks=text.trim()?text.trim().split(/\s+/):[];
    let mode=this.mode,t=toks;
    if(IOS_CFG_MODES.includes(mode)&&t[0]&&t[0].toLowerCase()==='no')t=t.slice(1);
    if(IOS_CFG_MODES.includes(mode)&&t[0]&&t[0].toLowerCase()==='do'){t=t.slice(1);mode='priv'}
    const typed=endsSpace?t:t.slice(0,-1),partial=endsSpace?'':(t[t.length-1]||'').toLowerCase();
    const modes=[mode];if(IOS_CFG_MODES.includes(mode)&&mode!=='config')modes.push('config');
    const nxt=new Set();
    for(const md of modes)for(const e of this.candidates(md)){
      let ok=true;
      for(let i=0;i<typed.length;i++){const pt=e.toks[i];if(pt===undefined){ok=false;break}if(pt.startsWith('<'))continue;if(!pt.startsWith(typed[i].toLowerCase())){ok=false;break}}
      if(!ok)continue;
      const pt=e.toks[typed.length];
      if(pt===undefined){nxt.add('<cr>');continue}
      if(pt.startsWith('<')){nxt.add(pt.replace('...',''));continue}
      if(pt.startsWith(partial))nxt.add(pt);
    }
    if(!typed.length&&IOS_CFG_MODES.includes(mode)){nxt.add('do');nxt.add('no')}
    return [...nxt].sort();
  }
  complete(text){
    const m=text.match(/^(.*?)(\S*)$/),head=m[1],part=m[2].toLowerCase();if(!part)return text;
    const opts=this.help(text).filter(x=>!x.startsWith('<')&&x.startsWith(part));
    if(opts.length===1)return head+opts[0]+' ';
    return text;
  }
  /* ---------- state helpers used by checks ---------- */
  rc(){return IosDevice.runningConfig(this)}
  ranShow(pat){return this.canon.includes(pat)}
  block(header){
    const L=this.rc().split('\n'),i=L.findIndex(l=>l===header||l.startsWith(header));if(i<0)return '';
    const out=[];for(let j=i+1;j<L.length&&/^ /.test(L[j]);j++)out.push(L[j].trim());return out.join('\n');
  }
  connectedNets(){
    return Object.values(this.cfg.ifs).filter(i=>i.ip&&this.ifUp(i)).map(i=>({net:netOf(i.ip,i.mask),mask:i.mask,ifn:i.name,ip:i.ip}));
  }
  ospfCovers(i){
    const o=this.cfg.ospf;if(!o||!i.ip)return null;
    if(i.ospfPid&&i.ospfPid===o.pid)return {area:i.ospfArea};
    for(const n of o.networks){if(wcInfo(n.ip,n.wc)(i.ip))return {area:n.area}}
    return null;
  }
  ospfNeighbors(){
    const o=this.cfg.ospf;if(!o)return [];
    const out=[];
    for(const nb of (this.spec.ospfNeighbors||[])){
      const i=this.cfg.ifs[nb.via];if(!i||!this.ifUp(i)||!i.ip)continue;
      const cov=this.ospfCovers(i);if(!cov||String(cov.area)!==String(nb.area))continue;
      if(o.passive.has(nb.via)||o.passiveDefault&&!o.nonPassive.has(nb.via))continue;
      out.push(nb);
    }
    return out;
  }
  allRoutes(){
    const r=[];
    for(const i of Object.values(this.cfg.ifs))if(i.ip&&this.ifUp(i)){
      r.push({code:'C',net:netOf(i.ip,i.mask),mask:i.mask,ifn:i.name,ad:0,metric:0});
      r.push({code:'L',net:i.ip,mask:'255.255.255.255',ifn:i.name,ad:0,metric:0});
    }
    for(const s of this.cfg.routes){
      const via=s.nh&&this.connectedNets().find(c=>inNet(s.nh,c.net,c.mask));
      const ok=s.nh?!!via:(this.cfg.ifs[s.ifn]&&this.ifUp(this.cfg.ifs[s.ifn]));
      if(ok)r.push({code:'S',net:s.net,mask:s.mask,nh:s.nh,ifn:via?via.ifn:s.ifn,ad:s.ad,metric:0,def:maskLen(s.mask)===0});
    }
    for(const nb of this.ospfNeighbors())for(const rt of nb.routes)r.push({code:'O',net:rt.net,mask:rt.mask,nh:nb.ip,ifn:nb.via,ad:110,metric:rt.metric});
    return r;
  }
  routeFor(ip){
    let best=null;
    for(const r of this.allRoutes()){
      if(r.code==='L')continue;
      if(!inNet(ip,r.net,r.mask))continue;
      const len=maskLen(r.mask);
      if(!best||len>maskLen(best.mask)||len===maskLen(best.mask)&&r.ad<best.ad)best=r;
    }
    return best;
  }
  canPing(ip){
    for(const i of Object.values(this.cfg.ifs))if(i.ip===ip&&this.ifUp(i))return true;
    const con=this.connectedNets().find(c=>inNet(ip,c.net,c.mask));
    if(con)return (this.spec.hosts||[]).includes(ip);
    const r=this.routeFor(ip);if(!r)return false;
    return (this.spec.remote||[]).includes(ip);
  }
  vlanPorts(v){
    return Object.values(this.cfg.ifs).filter(i=>this.isSwitchport(i)&&i.sw.mode!=='trunk'&&i.sw.access===v).map(i=>i.name);
  }
  aclHasMatch(name,pred){const a=this.cfg.acls[name];return !!a&&a.entries.some(pred)}

  /* ---------- running-config text ---------- */
  static runningConfig(d){
    const c=d.cfg,o=[];
    o.push('Building configuration...','','Current configuration : 1024 bytes','!','version 15.2');
    if(c.svcEnc)o.push('service password-encryption');
    o.push('!','hostname '+c.hostname,'!');
    if(c.secret)o.push('enable secret 5 $1$mERr$hx5rVt7rPNoS4wqbXKX7m0');
    if(c.enablePw)o.push('enable password '+(c.svcEnc?'7 0822455D0A16':c.enablePw));
    if(!c.lookup)o.push('no ip domain lookup');
    if(c.domain)o.push('ip domain name '+c.domain);
    for(const u of Object.keys(c.users)){const x=c.users[u];o.push('username '+u+(x.kind==='secret'?' secret 5 $1$kP2x$uQ9qS4mX1zP0vB7nT3cYd/':' password '+(c.svcEnc?'7 0822455D0A16':x.pw)))}
    if(c.sshV)o.push('ip ssh version '+c.sshV);
    if(c.rsa||c.domain||Object.keys(c.users).length||c.secret||c.enablePw||!c.lookup||c.sshV)o.push('!');
    for(const v of Object.keys(c.vlans).map(Number).sort((a,b)=>a-b)){if(v===1)continue;o.push('vlan '+v,' name '+c.vlans[v],'!')}
    const ifs=Object.values(c.ifs).sort((a,b)=>IosDevice.ifOrder(a.name)-IosDevice.ifOrder(b.name)||a.name.localeCompare(b.name,undefined,{numeric:true}));
    for(const i of ifs){
      o.push('interface '+i.name);
      if(i.encap)o.push(' encapsulation dot1Q '+i.encap.vlan+(i.encap.native?' native':''));
      if(i.desc)o.push(' description '+i.desc);
      if(d.isSwitchport(i)){
        if(i.sw.mode==='trunk'){
          if(i.sw.native!==1)o.push(' switchport trunk native vlan '+i.sw.native);
          if(i.sw.allowed)o.push(' switchport trunk allowed vlan '+IosDevice.vlanList(i.sw.allowed));
          o.push(' switchport mode trunk');
        }else{
          if(i.sw.access!==1)o.push(' switchport access vlan '+i.sw.access);
          if(i.sw.mode==='access')o.push(' switchport mode access');
        }
        if(i.psec){
          o.push(' switchport port-security');
          if(i.psec.max!==1)o.push(' switchport port-security maximum '+i.psec.max);
          if(i.psec.violation!=='shutdown')o.push(' switchport port-security violation '+i.psec.violation);
          if(i.psec.sticky)o.push(' switchport port-security mac-address sticky');
        }
      }else{
        if(i.ip)o.push(' ip address '+i.ip+' '+i.mask);else o.push(' no ip address');
      }
      if(i.helper.length)for(const h of i.helper)o.push(' ip helper-address '+h);
      if(i.aclIn)o.push(' ip access-group '+i.aclIn+' in');
      if(i.aclOut)o.push(' ip access-group '+i.aclOut+' out');
      if(i.natSide)o.push(' ip nat '+i.natSide);
      if(i.ospfPid)o.push(' ip ospf '+i.ospfPid+' area '+i.ospfArea);
      if(i.shut)o.push(' shutdown');
      o.push('!');
    }
    if(c.ospf){
      const x=c.ospf;o.push('router ospf '+x.pid);
      if(x.rid)o.push(' router-id '+x.rid);
      if(x.passiveDefault)o.push(' passive-interface default');
      for(const p of [...x.passive].sort())o.push(' passive-interface '+p);
      for(const p of [...x.nonPassive].sort())o.push(' no passive-interface '+p);
      for(const n of x.networks)o.push(' network '+n.ip+' '+n.wc+' area '+n.area);
      if(x.defOrig)o.push(' default-information originate');
      o.push('!');
    }
    for(const r of c.natRules)o.push(r.pool?'ip nat inside source list '+r.acl+' pool '+r.pool+(r.overload?' overload':''):r.static?'ip nat inside source static '+r.static.in+' '+r.static.out:'ip nat inside source list '+r.acl+' interface '+r.ifn+(r.overload?' overload':''));
    for(const p of Object.keys(c.natPools))o.push('ip nat pool '+p+' '+c.natPools[p].start+' '+c.natPools[p].end+' netmask '+c.natPools[p].mask);
    for(const r of c.routes)o.push('ip route '+r.net+' '+r.mask+' '+(r.nh||r.ifn)+(r.ad!==1?' '+r.ad:''));
    if(c.defGw)o.push('ip default-gateway '+c.defGw);
    if(c.natRules.length||c.routes.length||c.defGw||Object.keys(c.natPools).length)o.push('!');
    for(const e of c.dhcpEx)o.push('ip dhcp excluded-address '+e.a+(e.b?' '+e.b:''));
    for(const p of Object.keys(c.dhcpPools)){const x=c.dhcpPools[p];o.push('ip dhcp pool '+p);if(x.net)o.push(' network '+x.net+' '+x.mask);if(x.gw)o.push(' default-router '+x.gw);if(x.dns)o.push(' dns-server '+x.dns);if(x.domain)o.push(' domain-name '+x.domain);o.push('!')}
    for(const n of Object.keys(c.acls)){
      const a=c.acls[n];
      if(a.numbered){for(const e of a.entries)o.push('access-list '+n+' '+e.text)}
      else{o.push('ip access-list '+a.kind+' '+n);a.entries.forEach(e=>o.push(' '+(e.remark?'remark '+e.text:e.text)))}
    }
    if(Object.keys(c.acls).length)o.push('!');
    if(c.banner)o.push('banner motd ^C'+c.banner+'^C','!');
    o.push('line con 0');if(c.con.pw)o.push(' password '+(c.svcEnc?'7 0822455D0A16':c.con.pw));if(c.con.login)o.push(' login');o.push('!');
    o.push('line vty 0 4');if(c.vty.pw)o.push(' password '+(c.svcEnc?'7 0822455D0A16':c.vty.pw));if(c.vty.aclIn)o.push(' access-class '+c.vty.aclIn+' in');
    if(c.vty.loginLocal)o.push(' login local');else if(c.vty.login)o.push(' login');
    if(c.vty.transport)o.push(' transport input '+c.vty.transport);o.push('!','end');
    return o.join('\n');
  }
  static ifOrder(n){return /^Loopback/.test(n)?0:/^FastEthernet/.test(n)?1:/^GigabitEthernet/.test(n)?2:/^Vlan/.test(n)?3:4}
  static vlanList(a){
    const s=[...a].sort((x,y)=>x-y),out=[];let i=0;
    while(i<s.length){let j=i;while(j+1<s.length&&s[j+1]===s[j]+1)j++;out.push(j>i?s[i]+'-'+s[j]:''+s[i]);i=j+1}
    return out.join(',');
  }
  static parseVlanList(str){
    const set=new Set();
    for(const p of str.split(',')){
      const m=p.match(/^(\d+)(?:-(\d+))?$/);if(!m)return null;
      const a=+m[1],b=m[2]?+m[2]:a;if(a<1||b>4094||a>b)return null;for(let v=a;v<=b;v++)set.add(v);
    }
    return set;
  }
}

/* ---------- ACL entry parsing ---------- */
function iosAddrSpec(t,i,std){
  // returns {spec,next} or throws
  const w=t[i];
  if(w===undefined)throw new IosErr('% Incomplete command.',-1);
  if(w==='any')return {spec:{any:true,text:'any'},next:i+1};
  if(w==='host'){if(!ipOk(t[i+1]))throw new IosErr("% Invalid input detected at '^' marker.",-2);return {spec:{ip:t[i+1],wc:'0.0.0.0',text:(std?'':'host ')+t[i+1]},next:i+2}}
  if(!ipOk(w))throw new IosErr("% Invalid input detected at '^' marker.",-2);
  if(ipOk(t[i+1]))return {spec:{ip:w,wc:t[i+1],text:w+' '+t[i+1]},next:i+2};
  if(std)return {spec:{ip:w,wc:'0.0.0.0',text:w},next:i+1};
  throw new IosErr('% Incomplete command.',-1);
}
function iosParseAce(args,std){
  const t=args.trim().split(/\s+/),act=t[0].toLowerCase();
  if(act!=='permit'&&act!=='deny')throw new IosErr("% Invalid input detected at '^' marker.",-2);
  if(std){
    const a=iosAddrSpec(t,1,true);if(a.next<t.length&&!(t[a.next]==='log'))throw new IosErr("% Invalid input detected at '^' marker.",-2);
    return {action:act,proto:'ip',src:a.spec,dst:null,port:null,text:act+' '+a.spec.text};
  }
  const proto=(t[1]||'').toLowerCase();
  if(!['ip','tcp','udp','icmp'].includes(proto))throw new IosErr("% Invalid input detected at '^' marker.",-2);
  const s=iosAddrSpec(t,2,false),d=iosAddrSpec(t,s.next,false);let k=d.next,port=null,txt=act+' '+proto+' '+s.spec.text+' '+d.spec.text;
  if(t[k]==='eq'){
    const p=(t[k+1]||'').toLowerCase();if(!p)throw new IosErr('% Incomplete command.',-1);
    if(!(p in IOS_PORTS)&&!/^\d+$/.test(p))throw new IosErr("% Invalid input detected at '^' marker.",-2);
    if(proto==='ip'||proto==='icmp')throw new IosErr("% Invalid input detected at '^' marker.",-2);
    port=/^\d+$/.test(p)?+p:IOS_PORTS[p];txt+=' eq '+p;k+=2;
  }
  if(k<t.length&&t[k]!=='log')throw new IosErr("% Invalid input detected at '^' marker.",-2);
  return {action:act,proto,src:s.spec,dst:d.spec,port,text:txt};
}
const iosSpecMatches=(sp,ip)=>!sp||sp.any||wcInfo(sp.ip,sp.wc)(ip);

/* ---------- command definitions ---------- */
IosDevice._def=function(reg){
  const U=['user'],P=['priv'],UP=['user','priv'],CFG=['config'];
  const needIf=d=>{if(!d.ctx||!d.ctx.ifn)throw new IosErr('% No interface selected.',-1);return d.cfg.ifs[d.ctx.ifn]};
  const cur=d=>d.ctx&&d.ctx.list?d.ctx.list.map(n=>d.cfg.ifs[n]):[needIf(d)];
  const eachIf=(d,f)=>{const out=[];for(const i of cur(d)){const r=f(i);if(typeof r==='string'&&r)out.push(r)}return out.join('\n')};

  /* exec */
  reg(UP,'enable',d=>{d.mode='priv'});
  reg(P,'disable',d=>{d.mode='user'});
  reg(UP,'exit',d=>{d.mode='user';d.exited=true});
  reg(UP,'logout',d=>{d.mode='user';d.exited=true});
  reg(P,'configure terminal',d=>{d.mode='config';return 'Enter configuration commands, one per line.  End with CNTL/Z.'});
  reg(P,'write memory',d=>{d.saved=true;return 'Building configuration...\n[OK]'});
  reg(P,'write',d=>{d.saved=true;return 'Building configuration...\n[OK]'});
  reg(P,'copy running-config startup-config',d=>{d.saved=true;return 'Destination filename [startup-config]? \nBuilding configuration...\n[OK]'});
  reg(UP,'ping <dst>',(d,a)=>{
    if(!ipOk(a[0]))throw new IosErr('% Unrecognized host or address, or protocol not running.',-1);
    const ok=d.canPing(a[0]);
    return 'Type escape sequence to abort.\nSending 5, 100-byte ICMP Echos to '+a[0]+', timeout is 2 seconds:\n'+(ok?'!!!!!\nSuccess rate is 100 percent (5/5), round-trip min/avg/max = 1/2/4 ms':'.....\nSuccess rate is 0 percent (0/5)');
  });
  reg(UP,'show version',d=>'Cisco IOS Software, Simulator (CERT//TERMINAL), Version 15.2\n'+d.host()+' uptime is 1 hour, 12 minutes');
  reg(P,'show running-config',d=>d.rc());
  reg(P,'show startup-config',d=>d.saved?d.rc():'startup-config is not present');
  reg(UP,'show ip interface brief',d=>{
    const rows=['Interface              IP-Address      OK? Method Status                Protocol'];
    const L=Object.values(d.cfg.ifs).sort((a,b)=>IosDevice.ifOrder(a.name)-IosDevice.ifOrder(b.name)||a.name.localeCompare(b.name,undefined,{numeric:true}));
    for(const i of L){
      const up=d.ifUp(i),st=i.shut?'administratively down':up?'up':'down',pr=up?'up':'down';
      rows.push(i.name.padEnd(22)+(i.ip||'unassigned').padEnd(16)+'YES '+(i.ip?'manual':'unset ').padEnd(7)+st.padEnd(22)+pr);
    }
    return rows.join('\n');
  });
  reg(UP,'show interfaces <if...>',(d,a)=>{
    const n=iosIfName(a[0]);const i=n&&d.cfg.ifs[n];if(!i)throw new IosErr("% Invalid input detected at '^' marker.",-2);
    const up=d.ifUp(i);
    return i.name+' is '+(i.shut?'administratively down':up?'up':'down')+', line protocol is '+(up?'up':'down')+'\n  '+(i.desc?'Description: '+i.desc+'\n  ':'')+(i.ip?'Internet address is '+i.ip+'/'+maskLen(i.mask):'')+'\n  '+(i.encap?'Encapsulation 802.1Q Virtual LAN, Vlan ID '+i.encap.vlan:'');
  });
  reg(UP,'show vlan brief',d=>{
    if(d.kind!=='switch')throw new IosErr("% Invalid input detected at '^' marker.",-2);
    const rows=['VLAN Name                             Status    Ports','---- -------------------------------- --------- -------------------------------'];
    for(const v of Object.keys(d.cfg.vlans).map(Number).sort((a,b)=>a-b)){
      const ports=d.vlanPorts(v).map(iosShort);let first=true;
      const lines=[];for(let i=0;i<ports.length;i+=4)lines.push(ports.slice(i,i+4).join(', '));
      if(!lines.length)lines.push('');
      lines.forEach((l,k)=>rows.push(k===0?String(v).padEnd(5)+d.cfg.vlans[v].padEnd(33)+'active    '+l:' '.repeat(48)+l));
    }
    for(const [v,n] of [[1002,'fddi-default'],[1003,'token-ring-default'],[1004,'fddinet-default'],[1005,'trnet-default']])rows.push(String(v).padEnd(5)+n.padEnd(33)+'act/unsup');
    return rows.join('\n');
  });
  reg(UP,'show interfaces trunk',d=>{
    const tr=Object.values(d.cfg.ifs).filter(i=>d.isSwitchport(i)&&i.sw.mode==='trunk'&&d.ifUp(i));
    if(!tr.length)return '';
    const act=v=>[...(v||new Set(Array.from({length:4094},(_,k)=>k+1)))].filter(x=>d.cfg.vlans[x]);
    const al=i=>i.sw.allowed?IosDevice.vlanList(i.sw.allowed):'1-4094';
    const ac=i=>IosDevice.vlanList(new Set(act(i.sw.allowed)));
    const o=['Port        Mode             Encapsulation  Status        Native vlan'];
    tr.forEach(i=>o.push(iosShort(i.name).padEnd(12)+'on'.padEnd(17)+'802.1q'.padEnd(15)+'trunking'.padEnd(14)+i.sw.native));
    o.push('','Port        Vlans allowed on trunk');tr.forEach(i=>o.push(iosShort(i.name).padEnd(12)+al(i)));
    o.push('','Port        Vlans allowed and active in management domain');tr.forEach(i=>o.push(iosShort(i.name).padEnd(12)+ac(i)));
    o.push('','Port        Vlans in spanning tree forwarding state and not pruned');tr.forEach(i=>o.push(iosShort(i.name).padEnd(12)+ac(i)));
    return o.join('\n');
  });
  const CODES='Codes: L - local, C - connected, S - static, R - RIP, M - mobile, B - BGP\n       O - OSPF, IA - OSPF inter area, E1 - OSPF external type 1\n       * - candidate default';
  reg(UP,'show ip route',d=>{
    if(d.kind==='switch'&&!d.cfg.routes.length)return '% IP routing not enabled';
    const rs=d.allRoutes();
    const o=[CODES,''];
    const def=rs.find(r=>r.def);
    o.push('Gateway of last resort is '+(def?(def.nh||'0.0.0.0')+' to network 0.0.0.0':'not set'),'');
    const cls=ip=>{const f=+ip.split('.')[0];return f<128?{m:8,mask:'255.0.0.0'}:f<192?{m:16,mask:'255.255.0.0'}:{m:24,mask:'255.255.255.0'}};
    const line=(r,ind)=>{
      const code=(r.code+(r.def?'*':'')),pre=ind?code.padEnd(9):code.padEnd(6),net=r.net+'/'+maskLen(r.mask);
      if(r.code==='C'||r.code==='L')return pre+net+' is directly connected, '+r.ifn;
      if(r.code==='O')return pre+net+' ['+r.ad+'/'+r.metric+'] via '+r.nh+', 00:00:12, '+r.ifn;
      return pre+net+' ['+r.ad+'/'+r.metric+'] via '+(r.nh||r.ifn);
    };
    const groups={};
    for(const r of rs){if(r.def)continue;const c=cls(r.net),k=netOf(r.net,c.mask)+'/'+c.m;(groups[k]=groups[k]||[]).push(r)}
    if(def)o.push(line(def,false));
    for(const k of Object.keys(groups).sort((a,b)=>ip2n(a.split('/')[0])-ip2n(b.split('/')[0]))){
      const list=groups[k].sort((a,b)=>ip2n(a.net)-ip2n(b.net)||maskLen(a.mask)-maskLen(b.mask)),cm=+k.split('/')[1];
      if(list.length===1&&maskLen(list[0].mask)===cm){o.push(line(list[0],false));continue}
      const masks=new Set(list.map(r=>maskLen(r.mask)));
      o.push('      '+k+(masks.size>1?' is variably subnetted, '+list.length+' subnets, '+masks.size+' masks':' is subnetted, '+list.length+' subnets'));
      list.forEach(r=>o.push(line(r,true)));
    }
    return o.join('\n');
  });
  reg(UP,'show ip protocols',d=>{
    const o=d.cfg.ospf;if(!o)return '';
    const pas=[...o.passive];
    return '*** IP Routing is NSF aware ***\n\nRouting Protocol is "ospf '+o.pid+'"\n  Router ID '+(o.rid||(Object.values(d.cfg.ifs).filter(i=>i.ip).map(i=>i.ip).sort((a,b)=>ip2n(b)-ip2n(a))[0]||'0.0.0.0'))+'\n  Number of areas in this router is '+(new Set(o.networks.map(n=>n.area)).size)+'. '+(new Set(o.networks.map(n=>n.area)).size)+' normal 0 stub 0 nssa\n  Routing for Networks:\n'+o.networks.map(n=>'    '+n.ip+' '+n.wc+' area '+n.area).join('\n')+'\n  Passive Interface(s):\n'+(o.passiveDefault?'    (all interfaces except those listed with no passive-interface)':pas.map(p=>'    '+p).join('\n'))+'\n  Routing Information Sources:\n    Gateway         Distance      Last Update';
  });
  reg(UP,'show ip ospf neighbor',d=>{
    const nbs=d.ospfNeighbors();if(!nbs.length)return '';
    return 'Neighbor ID     Pri   State           Dead Time   Address         Interface\n'+nbs.map(n=>n.rid.padEnd(16)+'1'.padEnd(6)+'FULL/DR'.padEnd(16)+'00:00:34'.padEnd(12)+n.ip.padEnd(16)+n.via).join('\n');
  });
  reg(UP,'show access-lists',d=>{
    const o=[];for(const n of Object.keys(d.cfg.acls)){const a=d.cfg.acls[n];
      o.push((a.kind==='standard'?'Standard':'Extended')+' IP access list '+n);
      for(const e of a.entries){if(e.remark)continue;o.push('    '+e.seq+' '+e.text)}
    }return o.join('\n');
  });
  reg(UP,'show access-lists <name>',(d,a)=>{
    const x=d.cfg.acls[a[0]];if(!x)return '';
    return (x.kind==='standard'?'Standard':'Extended')+' IP access list '+a[0]+'\n'+x.entries.filter(e=>!e.remark).map(e=>'    '+e.seq+' '+e.text).join('\n');
  });
  reg(UP,'show ip access-lists',d=>{
    const o=[];for(const n of Object.keys(d.cfg.acls)){const a=d.cfg.acls[n];
      o.push((a.kind==='standard'?'Standard':'Extended')+' IP access list '+n);for(const e of a.entries){if(e.remark)continue;o.push('    '+e.seq+' '+e.text)}}
    return o.join('\n');
  });
  reg(UP,'show ip nat translations',d=>{
    const ok=d.natWorks();if(!ok)return '';
    const out=d.cfg.ifs[Object.keys(d.cfg.ifs).find(n=>d.cfg.ifs[n].natSide==='outside')];
    return 'Pro Inside global         Inside local          Outside local         Outside global\n'+(d.spec.natHosts||[]).map((h,i)=>'tcp '+(out.ip+':'+(1024+i)).padEnd(21)+(h+':'+(1024+i)).padEnd(22)+'8.8.8.8:80'.padEnd(22)+'8.8.8.8:80').join('\n');
  });
  reg(UP,'show ip nat statistics',d=>{
    const ins=Object.values(d.cfg.ifs).filter(i=>i.natSide==='inside').map(i=>i.name),outs=Object.values(d.cfg.ifs).filter(i=>i.natSide==='outside').map(i=>i.name);
    return 'Total active translations: '+(d.natWorks()?(d.spec.natHosts||[]).length:0)+'\nOutside interfaces:\n  '+outs.join(', ')+'\nInside interfaces:\n  '+ins.join(', ');
  });
  reg(UP,'show ip dhcp pool',d=>{
    return Object.keys(d.cfg.dhcpPools).map(n=>{const p=d.cfg.dhcpPools[n];
      const total=p.net?Math.pow(2,32-maskLen(p.mask))-2:0;
      return 'Pool '+n+' :\n Utilization mark (high/low)    : 100 / 0\n Subnet size (first/next)       : 0 / 0 \n Total addresses                : '+total+'\n Leased addresses               : 0\n Excluded addresses             : '+d.cfg.dhcpEx.reduce((s,e)=>s+(e.b?ip2n(e.b)-ip2n(e.a)+1:1),0)+'\n Network '+(p.net||'(not set)')+'  Default router '+(p.gw||'(not set)')+'  DNS '+(p.dns||'(not set)')}).join('\n\n');
  });
  reg(UP,'show ip ssh',d=>{
    const on=d.cfg.rsa>0&&!!d.cfg.domain;
    return (on?'SSH Enabled - version '+(d.cfg.sshV==='2'?'2.0':'1.99'):'SSH Disabled - version 1.99')+'\nAuthentication timeout: 120 secs; Authentication retries: 3';
  });
  reg(UP,'show port-security',d=>{
    if(d.kind!=='switch')throw new IosErr("% Invalid input detected at '^' marker.",-2);
    const L=Object.values(d.cfg.ifs).filter(i=>i.psec);
    return 'Secure Port  MaxSecureAddr  CurrentAddr  SecurityViolation  Security Action\n                (Count)       (Count)          (Count)\n---------------------------------------------------------------------------\n'+L.map(i=>iosShort(i.name).padEnd(13)+String(i.psec.max).padEnd(14)+'0'.padEnd(13)+'0'.padEnd(19)+i.psec.violation.replace(/^./,c=>c.toUpperCase())).join('\n');
  });
  reg(UP,'show port-security interface <if...>',(d,a)=>{
    const n=iosIfName(a[0]);const i=n&&d.cfg.ifs[n];if(!i)throw new IosErr("% Invalid input detected at '^' marker.",-2);
    const p=i.psec;
    return 'Port Security              : '+(p?'Enabled':'Disabled')+'\nPort Status                : '+(p?(d.ifUp(i)?'Secure-up':'Secure-down'):'Secure-down')+'\nViolation Mode             : '+(p?p.violation.replace(/^./,c=>c.toUpperCase()):'Shutdown')+'\nMaximum MAC Addresses      : '+(p?p.max:1)+'\nTotal MAC Addresses        : 0\nConfigured MAC Addresses   : 0\nSticky MAC Addresses       : 0\nSecurity Violation Count   : 0';
  });

  /* global config */
  reg(CFG,'hostname <n>',(d,a)=>{d.cfg.hostname=a[0]});
  reg(CFG,'enable secret <p...>',(d,a,neg)=>{d.cfg.secret=neg?null:a[0]});
  reg(CFG,'enable password <p...>',(d,a,neg)=>{d.cfg.enablePw=neg?null:a[0]});
  reg(CFG,'service password-encryption',(d,a,neg)=>{d.cfg.svcEnc=!neg});
  reg(CFG,'banner motd <text...>',(d,a,neg)=>{
    const s=a[0];const dl=s[0];const end=s.indexOf(dl,1);
    if(end<0)throw new IosErr('% Banner text must be enclosed in delimiters, for example: banner motd # Authorized access only #',-1);
    d.cfg.banner=neg?null:s.slice(1,end).trim();
  });
  reg(CFG,'ip domain-lookup',(d,a,neg)=>{d.cfg.lookup=!neg});
  reg(CFG,'ip domain-name <n>',(d,a,neg)=>{d.cfg.domain=neg?null:a[0]});
  reg(CFG,'ip domain name <n>',(d,a,neg)=>{d.cfg.domain=neg?null:a[0]});
  reg(CFG,'ip ssh version <v>',(d,a,neg)=>{if(!['1','2'].includes(a[0]))throw new IosErr("% Invalid input detected at '^' marker.",-2);d.cfg.sshV=neg?null:a[0]});
  reg(CFG,'crypto key generate rsa',d=>{
    if(!d.cfg.domain)throw new IosErr('% Please define a domain-name first.',-1);
    d.cfg.rsa=1024;return 'The name for the keys will be: '+d.host()+'.'+d.cfg.domain+'\n% The key modulus size is 1024 bits\n% Generating 1024 bit RSA keys, keys will be non-exportable...\n[OK] (elapsed time was 1 seconds)';
  });
  reg(CFG,'crypto key generate rsa modulus <bits>',(d,a)=>{
    if(!d.cfg.domain)throw new IosErr('% Please define a domain-name first.',-1);
    const b=+a[0];if(!(b>=360&&b<=4096))throw new IosErr("% Invalid input detected at '^' marker.",-2);
    d.cfg.rsa=b;return 'The name for the keys will be: '+d.host()+'.'+d.cfg.domain+'\n% The key modulus size is '+b+' bits\n% Generating '+b+' bit RSA keys, keys will be non-exportable...\n[OK] (elapsed time was 1 seconds)';
  });
  reg(CFG,'crypto key zeroize rsa',d=>{d.cfg.rsa=0});
  reg(CFG,'username <u> secret <p...>',(d,a,neg)=>{if(neg)delete d.cfg.users[a[0]];else d.cfg.users[a[0]]={kind:'secret',pw:a[1]}});
  reg(CFG,'username <u> password <p...>',(d,a,neg)=>{if(neg)delete d.cfg.users[a[0]];else d.cfg.users[a[0]]={kind:'password',pw:a[1]}});
  reg(CFG,'username <u> privilege <n> secret <p...>',(d,a,neg)=>{if(neg)delete d.cfg.users[a[0]];else d.cfg.users[a[0]]={kind:'secret',pw:a[2]}});
  reg(CFG,'spanning-tree <rest...>',()=>{});
  reg(CFG,'ip default-gateway <ip>',(d,a,neg)=>{if(!ipOk(a[0]))throw new IosErr("% Invalid input detected at '^' marker.",-2);d.cfg.defGw=neg?null:a[0]},'switch');
  reg(CFG,'ip routing',()=>{});
  reg(CFG,'end',d=>{d.mode='priv';d.ctx=null});
  reg(CFG.concat(IOS_CFG_MODES.slice(1)),'exit',(d,a,neg,md)=>{
    d.mode=['config-if','config-subif','config-line','config-router','config-vlan','config-std-nacl','config-ext-nacl','dhcp-config'].includes(d.mode)?'config':d.mode==='config'?'priv':d.mode;d.ctx=null;
  });
  reg(IOS_CFG_MODES.slice(1),'end',d=>{d.mode='priv';d.ctx=null});

  /* VLANs */
  reg(CFG,'vlan <id>',(d,a,neg)=>{
    const v=+a[0];if(!(v>=1&&v<=4094)||!/^\d+$/.test(a[0]))throw new IosErr("% Invalid input detected at '^' marker.",-2);
    if(neg){if(v===1)throw new IosErr('% Default VLAN 1 may not be deleted.',-1);delete d.cfg.vlans[v];return}
    if(!d.cfg.vlans[v])d.cfg.vlans[v]='VLAN'+String(v).padStart(4,'0');
    d.mode='config-vlan';d.ctx={vlan:v};
  },'switch');
  reg('config-vlan','name <n>',(d,a)=>{d.cfg.vlans[d.ctx.vlan]=a[0]});

  /* interfaces */
  reg(CFG.concat(IOS_CFG_MODES.slice(1)),'interface <if...>',(d,a)=>{
    const n=iosIfName(a[0]);if(!n)throw new IosErr("% Invalid input detected at '^' marker.",-2);
    let i=d.cfg.ifs[n];
    if(!i){
      if(/^Vlan/.test(n)||/^Loopback/.test(n)){i=d.mkIf(n,false)}
      else if(/\./.test(n)&&d.kind==='router'){const parent=n.split('.')[0];if(!d.cfg.ifs[parent])throw new IosErr("% Invalid input detected at '^' marker.",-2);i=d.mkIf(n,true)}
      else throw new IosErr("% Invalid input detected at '^' marker.",-2);
    }
    d.mode=i.sub?'config-subif':'config-if';d.ctx={ifn:n};
  });
  reg(CFG.concat(IOS_CFG_MODES.slice(1)),'interface range <if...>',(d,a)=>{
    const m=a[0].match(/^([A-Za-z]+\s*)([\d\/]*?)(\d+)\s*-\s*(\d+)$/);
    if(!m)throw new IosErr("% Invalid input detected at '^' marker.",-2);
    const base=iosIfName(m[1].trim()+m[2]+m[3]);if(!base)throw new IosErr("% Invalid input detected at '^' marker.",-2);
    const stem=base.replace(/\d+$/,''),lo=+m[3],hi=+m[4];if(hi<lo)throw new IosErr("% Invalid input detected at '^' marker.",-2);
    const list=[];for(let k=lo;k<=hi;k++){const n=stem+k;if(!d.cfg.ifs[n])throw new IosErr("% Invalid input detected at '^' marker.",-2);list.push(n)}
    d.mode='config-if';d.ctx={list};
  });
  const IFM=['config-if','config-subif'];
  reg(IFM,'description <t...>',(d,a,neg)=>eachIf(d,i=>{i.desc=neg?null:a[0]}));
  reg(IFM,'shutdown',(d,a,neg)=>eachIf(d,i=>{i.shut=!neg}));
  reg(IFM,'ip address <ip> <mask>',(d,a,neg)=>eachIf(d,i=>{
    if(d.isSwitchport(i))throw new IosErr("% Invalid input detected at '^' marker.",-2);
    if(neg){i.ip=null;i.mask=null;return}
    if(!ipOk(a[0])||!maskOk(a[1]))throw new IosErr("% Invalid input detected at '^' marker.",-2);
    if(i.sub&&!i.encap)throw new IosErr('% Configuring IP routing on a LAN subinterface is only allowed if that\n  subinterface is already configured as part of an IEEE 802.10, IEEE 802.1Q,\n  or ISL vLAN.',-1);
    for(const o of Object.values(d.cfg.ifs))if(o!==i&&o.ip&&o.mask&&inNet(a[0],netOf(o.ip,o.mask),o.mask)&&maskLen(o.mask)===maskLen(a[1])&&netOf(o.ip,o.mask)===netOf(a[0],a[1]))
      throw new IosErr('% '+a[0]+' overlaps with '+o.name,-1);
    i.ip=a[0];i.mask=a[1];
  }));
  reg(IFM,'ip address',(d,a,neg)=>{if(!neg)throw new IosErr('% Incomplete command.',-1);eachIf(d,i=>{i.ip=null;i.mask=null})});
  reg(IFM,'ip helper-address <ip>',(d,a,neg)=>eachIf(d,i=>{if(!ipOk(a[0]))throw new IosErr("% Invalid input detected at '^' marker.",-2);i.helper=neg?i.helper.filter(x=>x!==a[0]):[...new Set([...i.helper,a[0]])]}));
  reg(IFM,'ip access-group <acl> <dir>',(d,a,neg)=>eachIf(d,i=>{
    if(!['in','out'].includes(a[1].toLowerCase()))throw new IosErr("% Invalid input detected at '^' marker.",-2);
    const k=a[1].toLowerCase()==='in'?'aclIn':'aclOut';
    if(neg){if(i[k]===a[0])i[k]=null;return}
    i[k]=a[0];
    if(!d.cfg.acls[a[0]])return 'WARNING: access-list '+a[0]+' does not exist, no filtering will occur.';
  }));
  reg(IFM,'ip nat <side>',(d,a,neg)=>eachIf(d,i=>{
    if(!['inside','outside'].includes(a[0].toLowerCase()))throw new IosErr("% Invalid input detected at '^' marker.",-2);
    i.natSide=neg?null:a[0].toLowerCase();
  }));
  reg(IFM,'ip ospf <pid> area <a>',(d,a,neg)=>eachIf(d,i=>{i.ospfPid=neg?null:+a[0];i.ospfArea=neg?null:a[1]}));
  reg(IFM,'ip ospf cost <n>',()=>{});
  reg(IFM,'speed <v>',()=>{});reg(IFM,'duplex <v>',()=>{});
  reg(IFM,'encapsulation dot1q <vlan>',(d,a,neg)=>eachIf(d,i=>{
    if(!i.sub)throw new IosErr("% Invalid input detected at '^' marker.",-2);
    if(!/^\d+$/.test(a[0]))throw new IosErr("% Invalid input detected at '^' marker.",-2);
    i.encap=neg?null:{vlan:+a[0],native:false};
  }));
  reg(IFM,'encapsulation dot1q <vlan> native',(d,a,neg)=>eachIf(d,i=>{if(!i.sub)throw new IosErr("% Invalid input detected at '^' marker.",-2);i.encap=neg?null:{vlan:+a[0],native:true}}));
  /* switchports */
  const sw=(f)=>(d,a,neg)=>eachIf(d,i=>{if(!d.isSwitchport(i))throw new IosErr("% Invalid input detected at '^' marker.",-2);return f(i,a,neg,d)});
  reg('config-if','switchport mode <m>',sw((i,a,neg)=>{
    const m=a[0].toLowerCase();if(neg){i.sw.mode=null;return}
    if(!['access','trunk','dynamic'].some(x=>x.startsWith(m))||m==='d'&&false)throw new IosErr("% Invalid input detected at '^' marker.",-2);
    i.sw.mode='access'.startsWith(m)?'access':'trunk'.startsWith(m)?'trunk':'dynamic';
  }),'switch');
  reg('config-if','switchport access vlan <id>',sw((i,a,neg,d)=>{
    if(neg){i.sw.access=1;return}
    const v=+a[0];if(!/^\d+$/.test(a[0])||v<1||v>4094)throw new IosErr("% Invalid input detected at '^' marker.",-2);
    let msg;if(!d.cfg.vlans[v]){d.cfg.vlans[v]='VLAN'+String(v).padStart(4,'0');msg='% Access VLAN does not exist. Creating vlan '+v}
    i.sw.access=v;return msg;
  }),'switch');
  reg('config-if','switchport trunk allowed vlan <list>',sw((i,a,neg)=>{
    if(neg){i.sw.allowed=null;return}
    const s=IosDevice.parseVlanList(a[0]);if(!s)throw new IosErr("% Invalid input detected at '^' marker.",-2);i.sw.allowed=s;
  }),'switch');
  reg('config-if','switchport trunk allowed vlan add <list>',sw((i,a)=>{
    const s=IosDevice.parseVlanList(a[0]);if(!s)throw new IosErr("% Invalid input detected at '^' marker.",-2);
    const base=i.sw.allowed?new Set(i.sw.allowed):new Set(Array.from({length:4094},(_,k)=>k+1));s.forEach(v=>base.add(v));i.sw.allowed=base;
  }),'switch');
  reg('config-if','switchport trunk native vlan <id>',sw((i,a,neg)=>{
    if(neg){i.sw.native=1;return}
    const v=+a[0];if(!/^\d+$/.test(a[0])||v<1||v>4094)throw new IosErr("% Invalid input detected at '^' marker.",-2);i.sw.native=v;
  }),'switch');
  reg('config-if','switchport trunk encapsulation dot1q',sw(()=>{}),'switch');
  reg('config-if','switchport nonegotiate',sw(()=>{}),'switch');
  reg('config-if','switchport port-security',sw((i,a,neg,d)=>{
    if(neg){i.psec=null;return}
    if(i.sw.mode!=='access'&&i.sw.mode!=='trunk')throw new IosErr('Command rejected: '+i.name+' is a dynamic port.',-1);
    if(!i.psec)i.psec={max:1,violation:'shutdown',sticky:false};
  }),'switch');
  const needPs=i=>{if(!i.psec)throw new IosErr('% Port security not enabled on interface '+i.name+'. Use "switchport port-security" first.',-1);return i.psec};
  reg('config-if','switchport port-security maximum <n>',sw((i,a,neg)=>{const p=needPs(i);if(neg){p.max=1;return}const n=+a[0];if(!/^\d+$/.test(a[0])||n<1||n>4132)throw new IosErr("% Invalid input detected at '^' marker.",-2);p.max=n}),'switch');
  reg('config-if','switchport port-security violation <m>',sw((i,a,neg)=>{const p=needPs(i);if(neg){p.violation='shutdown';return}const m=a[0].toLowerCase();if(!['protect','restrict','shutdown'].includes(m))throw new IosErr("% Invalid input detected at '^' marker.",-2);p.violation=m}),'switch');
  reg('config-if','switchport port-security mac-address sticky',sw((i,a,neg)=>{needPs(i).sticky=!neg}),'switch');
  reg('config-if','switchport port-security mac-address <mac>',sw((i,a)=>{needPs(i)}),'switch');

  /* lines */
  reg(CFG,'line console <n>',d=>{d.mode='config-line';d.ctx={line:'con'}});
  reg(CFG,'line vty <a> <b>',(d,a)=>{if(!/^\d+$/.test(a[0])||!/^\d+$/.test(a[1]))throw new IosErr("% Invalid input detected at '^' marker.",-2);d.mode='config-line';d.ctx={line:'vty'}});
  const ln=d=>d.cfg[d.ctx.line];
  reg('config-line','password <p...>',(d,a,neg)=>{ln(d).pw=neg?null:a[0]});
  reg('config-line','login',(d,a,neg)=>{const l=ln(d);l.login=!neg;if(d.ctx.line==='vty'&&neg)l.loginLocal=false});
  reg('config-line','login local',(d,a,neg)=>{if(d.ctx.line!=='vty'&&d.ctx.line!=='con')return;const l=ln(d);l.loginLocal=!neg;l.login=!neg});
  reg('config-line','transport input <t>',(d,a,neg)=>{
    if(d.ctx.line!=='vty')throw new IosErr("% Invalid input detected at '^' marker.",-2);
    const t=a[0].toLowerCase();if(!['ssh','telnet','all','none'].includes(t))throw new IosErr("% Invalid input detected at '^' marker.",-2);d.cfg.vty.transport=neg?null:t;
  });
  reg('config-line','exec-timeout <rest...>',()=>{});
  reg('config-line','logging synchronous',()=>{});
  reg('config-line','access-class <acl> in',(d,a,neg)=>{if(d.ctx.line!=='vty')throw new IosErr("% Invalid input detected at '^' marker.",-2);d.cfg.vty.aclIn=neg?null:a[0]});

  /* static routes */
  reg(CFG,'ip route <net> <mask> <nh>',(d,a,neg)=>addRoute(d,a,neg,1));
  reg(CFG,'ip route <net> <mask> <nh> <ad>',(d,a,neg)=>addRoute(d,a,neg,+a[3]));
  function addRoute(d,a,neg,ad){
    const [net,mask,nh]=a;
    if(!ipOk(net)||!maskOk(mask))throw new IosErr("% Invalid input detected at '^' marker.",-2);
    if(!(ad>=1&&ad<=255))throw new IosErr("% Invalid input detected at '^' marker.",-2);
    const isIp=ipOk(nh),ifn=isIp?null:iosIfName(nh);
    if(!isIp&&!(ifn&&d.cfg.ifs[ifn]))throw new IosErr("% Invalid input detected at '^' marker.",-2);
    if(netOf(net,mask)!==net)return '%Inconsistent address and mask';
    const same=r=>r.net===net&&r.mask===mask&&r.nh===(isIp?nh:null)&&r.ifn===(ifn||null);
    if(neg){d.cfg.routes=d.cfg.routes.filter(r=>!same(r));return}
    if(!d.cfg.routes.some(same))d.cfg.routes.push({net,mask,nh:isIp?nh:null,ifn,ad});
  }

  /* OSPF */
  reg(CFG,'router ospf <pid>',(d,a,neg)=>{
    if(!/^\d+$/.test(a[0])||+a[0]<1||+a[0]>65535)throw new IosErr("% Invalid input detected at '^' marker.",-2);
    if(neg){d.cfg.ospf=null;return}
    if(!d.cfg.ospf)d.cfg.ospf={pid:+a[0],rid:null,networks:[],passive:new Set(),passiveDefault:false,nonPassive:new Set(),defOrig:false};
    d.mode='config-router';d.ctx={};
  },'router');
  const osp=d=>d.cfg.ospf;
  reg('config-router','router-id <id>',(d,a,neg)=>{if(!ipOk(a[0]))throw new IosErr("% Invalid input detected at '^' marker.",-2);osp(d).rid=neg?null:a[0]});
  reg('config-router','network <ip> <wc> area <a>',(d,a,neg)=>{
    if(!ipOk(a[0])||!ipOk(a[1]))throw new IosErr("% Invalid input detected at '^' marker.",-2);
    const o=osp(d);o.networks=o.networks.filter(n=>!(n.ip===a[0]&&n.wc===a[1]));
    if(!neg)o.networks.push({ip:a[0],wc:a[1],area:a[2]});
  });
  reg('config-router','passive-interface <if...>',(d,a,neg)=>{
    const o=osp(d);
    if(a[0].toLowerCase()==='default'){o.passiveDefault=!neg;if(neg)o.nonPassive=new Set();return}
    const n=iosIfName(a[0]);if(!n||!d.cfg.ifs[n])throw new IosErr("% Invalid input detected at '^' marker.",-2);
    if(o.passiveDefault){if(neg)o.nonPassive.add(n);else o.nonPassive.delete(n)}
    else{if(neg)o.passive.delete(n);else o.passive.add(n)}
  });
  reg('config-router','default-information originate',(d,a,neg)=>{osp(d).defOrig=!neg});
  reg('config-router','auto-cost reference-bandwidth <n>',()=>{});

  /* ACLs */
  const stdNum=n=>(+n>=1&&+n<=99)||(+n>=1300&&+n<=1999),extNum=n=>(+n>=100&&+n<=199)||(+n>=2000&&+n<=2699);
  reg(CFG,'access-list <n> <ace...>',(d,a,neg)=>{
    const n=a[0];if(!/^\d+$/.test(n)||!(stdNum(n)||extNum(n)))throw new IosErr("% Invalid input detected at '^' marker.",-2);
    const std=stdNum(n);
    if(a[1].toLowerCase().startsWith('remark')){const x=d.cfg.acls[n]||(d.cfg.acls[n]={kind:std?'standard':'extended',numbered:true,entries:[]});return}
    const e=iosParseAce(a[1],std);
    const acl=d.cfg.acls[n]||(d.cfg.acls[n]={kind:std?'standard':'extended',numbered:true,entries:[]});
    if(neg){acl.entries=acl.entries.filter(x=>x.text!==e.text);if(!acl.entries.length)delete d.cfg.acls[n];return}
    e.seq=(acl.entries.length+1)*10;acl.entries.push(e);
  });
  reg(CFG,'ip access-list standard <name>',(d,a,neg)=>{
    if(neg){delete d.cfg.acls[a[0]];return}
    if(d.cfg.acls[a[0]]&&d.cfg.acls[a[0]].kind!=='standard')throw new IosErr('% Access-list type mismatch.',-1);
    d.cfg.acls[a[0]]=d.cfg.acls[a[0]]||{kind:'standard',numbered:false,entries:[]};d.mode='config-std-nacl';d.ctx={acl:a[0]};
  });
  reg(CFG,'ip access-list extended <name>',(d,a,neg)=>{
    if(neg){delete d.cfg.acls[a[0]];return}
    if(d.cfg.acls[a[0]]&&d.cfg.acls[a[0]].kind!=='extended')throw new IosErr('% Access-list type mismatch.',-1);
    d.cfg.acls[a[0]]=d.cfg.acls[a[0]]||{kind:'extended',numbered:false,entries:[]};d.mode='config-ext-nacl';d.ctx={acl:a[0]};
  });
  const addAce=std=>(d,a,neg)=>{
    const acl=d.cfg.acls[d.ctx.acl];const e=iosParseAce(a[0],std);
    if(neg){acl.entries=acl.entries.filter(x=>x.text!==e.text);return}
    const last=acl.entries.filter(x=>!x.remark).slice(-1)[0];e.seq=(last?last.seq:0)+10;acl.entries.push(e);
  };
  reg('config-std-nacl','permit <ace...>',(d,a,neg)=>addAce(true)(d,['permit '+a[0]],neg));
  reg('config-std-nacl','deny <ace...>',(d,a,neg)=>addAce(true)(d,['deny '+a[0]],neg));
  reg('config-ext-nacl','permit <ace...>',(d,a,neg)=>addAce(false)(d,['permit '+a[0]],neg));
  reg('config-ext-nacl','deny <ace...>',(d,a,neg)=>addAce(false)(d,['deny '+a[0]],neg));
  reg(['config-std-nacl','config-ext-nacl'],'remark <t...>',(d,a)=>{const acl=d.cfg.acls[d.ctx.acl];acl.entries.push({remark:true,text:a[0],seq:0})});

  /* NAT */
  reg(CFG,'ip nat inside source list <acl> interface <if> overload',(d,a,neg)=>{
    const n=iosIfName(a[1]);if(!n||!d.cfg.ifs[n])throw new IosErr("% Invalid input detected at '^' marker.",-2);
    d.cfg.natRules=d.cfg.natRules.filter(r=>!(r.acl===a[0]&&r.ifn===n));
    if(!neg)d.cfg.natRules.push({acl:a[0],ifn:n,overload:true});
  },'router');
  reg(CFG,'ip nat inside source list <acl> interface <if>',(d,a,neg)=>{
    const n=iosIfName(a[1]);if(!n||!d.cfg.ifs[n])throw new IosErr("% Invalid input detected at '^' marker.",-2);
    d.cfg.natRules=d.cfg.natRules.filter(r=>!(r.acl===a[0]&&r.ifn===n));
    if(!neg)d.cfg.natRules.push({acl:a[0],ifn:n,overload:false});
  },'router');
  reg(CFG,'ip nat inside source list <acl> pool <pool> overload',(d,a,neg)=>{
    d.cfg.natRules=d.cfg.natRules.filter(r=>!(r.acl===a[0]&&r.pool===a[1]));if(!neg)d.cfg.natRules.push({acl:a[0],pool:a[1],overload:true});
  },'router');
  reg(CFG,'ip nat inside source list <acl> pool <pool>',(d,a,neg)=>{
    d.cfg.natRules=d.cfg.natRules.filter(r=>!(r.acl===a[0]&&r.pool===a[1]));if(!neg)d.cfg.natRules.push({acl:a[0],pool:a[1],overload:false});
  },'router');
  reg(CFG,'ip nat inside source static <in> <out>',(d,a,neg)=>{
    if(!ipOk(a[0])||!ipOk(a[1]))throw new IosErr("% Invalid input detected at '^' marker.",-2);
    d.cfg.natRules=d.cfg.natRules.filter(r=>!(r.static&&r.static.in===a[0]));if(!neg)d.cfg.natRules.push({static:{in:a[0],out:a[1]}});
  },'router');
  reg(CFG,'ip nat pool <name> <start> <end> netmask <mask>',(d,a,neg)=>{
    if(!ipOk(a[1])||!ipOk(a[2])||!maskOk(a[3]))throw new IosErr("% Invalid input detected at '^' marker.",-2);
    if(neg)delete d.cfg.natPools[a[0]];else d.cfg.natPools[a[0]]={start:a[1],end:a[2],mask:a[3]};
  },'router');

  /* DHCP */
  reg(CFG,'ip dhcp excluded-address <a>',(d,a,neg)=>{if(!ipOk(a[0]))throw new IosErr("% Invalid input detected at '^' marker.",-2);d.cfg.dhcpEx=d.cfg.dhcpEx.filter(e=>!(e.a===a[0]&&!e.b));if(!neg)d.cfg.dhcpEx.push({a:a[0]})},'router');
  reg(CFG,'ip dhcp excluded-address <a> <b>',(d,a,neg)=>{
    if(!ipOk(a[0])||!ipOk(a[1])||ip2n(a[1])<ip2n(a[0]))throw new IosErr("% Invalid input detected at '^' marker.",-2);
    d.cfg.dhcpEx=d.cfg.dhcpEx.filter(e=>!(e.a===a[0]&&e.b===a[1]));if(!neg)d.cfg.dhcpEx.push({a:a[0],b:a[1]});
  },'router');
  reg(CFG,'ip dhcp pool <name>',(d,a,neg)=>{
    if(neg){delete d.cfg.dhcpPools[a[0]];return}
    d.cfg.dhcpPools[a[0]]=d.cfg.dhcpPools[a[0]]||{};d.mode='dhcp-config';d.ctx={pool:a[0]};
  },'router');
  const pool=d=>d.cfg.dhcpPools[d.ctx.pool];
  reg('dhcp-config','network <ip> <mask>',(d,a,neg)=>{if(!ipOk(a[0])||!maskOk(a[1]))throw new IosErr("% Invalid input detected at '^' marker.",-2);const p=pool(d);if(neg){p.net=p.mask=null}else{p.net=a[0];p.mask=a[1]}});
  reg('dhcp-config','default-router <ip>',(d,a,neg)=>{if(!ipOk(a[0]))throw new IosErr("% Invalid input detected at '^' marker.",-2);pool(d).gw=neg?null:a[0]});
  reg('dhcp-config','dns-server <ip>',(d,a,neg)=>{if(!ipOk(a[0]))throw new IosErr("% Invalid input detected at '^' marker.",-2);pool(d).dns=neg?null:a[0]});
  reg('dhcp-config','domain-name <n>',(d,a,neg)=>{pool(d).domain=neg?null:a[0]});
  reg('dhcp-config','lease <rest...>',()=>{});
};
/* NAT is "working" when an inside and an outside interface exist and a rule references an existing ACL permitting the inside network, with overload or a pool */
IosDevice.prototype.natWorks=function(){
  const ins=Object.values(this.cfg.ifs).filter(i=>i.natSide==='inside'&&i.ip),outs=Object.values(this.cfg.ifs).filter(i=>i.natSide==='outside'&&i.ip&&this.ifUp(i));
  if(!ins.length||!outs.length)return false;
  return this.cfg.natRules.some(r=>{
    if(r.static)return true;
    const a=this.cfg.acls[r.acl];if(!a)return false;
    const okAcl=ins.some(i=>a.entries.some(e=>e.action==='permit'&&iosSpecMatches(e.src,i.ip)));
    if(!okAcl)return false;
    if(r.pool)return !!this.cfg.natPools[r.pool];
    return outs.some(o=>o.name===r.ifn)&&r.overload;
  });
};
