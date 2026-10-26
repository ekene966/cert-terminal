// Pure-logic tests for the IOS simulator and every lab: no DOM needed.
const fs=require('fs'),vm=require('vm'),path=require('path');
const dir=path.join(__dirname,'..','js');
const ctx={};vm.createContext(ctx);
for(const f of ['21-ios-sim.js','22-ios-labs.js'])vm.runInContext(fs.readFileSync(path.join(dir,f),'utf8'),ctx,{filename:f});
vm.runInContext('this.IosDevice=IosDevice;this.IOS_LABS=IOS_LABS;this.iosIfName=iosIfName',ctx);
const {IosDevice,IOS_LABS}=ctx;
let f=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)f++};
const run=(d,l)=>d.run(l);

// ---- every lab: starts unsolved, reference solution passes every task
ok(IOS_LABS.length===12,'12 labs ('+IOS_LABS.length+')');
for(const L of IOS_LABS){
  const d=new IosDevice(L.dev);
  const before=L.tasks.filter(t=>t.test(d)).length;
  ok(before<L.tasks.length,L.id+': not already solved at start ('+before+'/'+L.tasks.length+' pass)');
  ok(before<=1,L.id+': at most one task is pre-satisfied at start ('+before+')');
  const errs=[];
  for(const l of L.solution){const r=d.run(l);if(r.err)errs.push(l+' -> '+r.err)}
  ok(errs.length===0,L.id+': reference solution runs without errors'+(errs.length?' '+errs.join(' | '):''));
  const fail=L.tasks.filter(t=>!t.test(d)).map(t=>t.t.slice(0,40));
  ok(fail.length===0,L.id+': reference solution passes every task'+(fail.length?' (failing: '+fail.join('; ')+')':''));
  ok(L.tasks.every(t=>t.hint&&t.t)&&L.why&&L.scenario,L.id+': has hints, scenario and explanation');
}

// ---- parser behaviour
const R=()=>new IosDevice({type:'router',host:'R1',interfaces:[['GigabitEthernet0/0',true],['GigabitEthernet0/1',true]]});
let d=R();
d=R();d.mode='user';
ok(!!d.run('configure terminal').err,'cannot configure from user mode');
ok(d.run('en').out===''&&d.mode==='priv','"en" abbreviates enable');
ok(d.run('conf t').out.includes('Enter configuration')&&d.mode==='config','"conf t" enters config mode');
ok(d.run('int g0/0').err===undefined&&d.mode==='config-if'&&d.prompt()==='R1(config-if)#','"int g0/0" enters interface mode');
let r=d.run('ip address 10.0.0.1 255.255.0.255');ok(!!r.err,'invalid mask rejected');
r=d.run('ip addr 10.0.0.1 255.255.255.0');ok(!r.err,'abbreviated "ip addr" accepted');
r=d.run('ip addres');ok(r.err==='% Incomplete command.','incomplete command message');
r=d.run('ip adres 1.1.1.1 255.0.0.0');ok(r.err&&r.err.includes('Invalid input')&&r.col===3,'invalid input points the caret at the bad word (col '+r.col+')');
r=d.run('  bogus');ok(r.err&&r.col===2,'caret column accounts for leading spaces');
d.run('no shutdown');ok(!d.cfg.ifs['GigabitEthernet0/0'].shut,'no shutdown brings the interface up');
r=d.run('do show ip interface brief');ok(/GigabitEthernet0\/0\s+10\.0\.0\.1\s+YES manual up\s+up/.test(r.out),'show ip int brief reflects config (via do)');
r=d.run('exit');ok(d.mode==='config','exit goes up one level');
d.run('interface g0/1');r=d.run('interface g0/0');ok(!r.err&&d.ctx.ifn==='GigabitEthernet0/0','global commands work from interface mode');
d.run('end');ok(d.mode==='priv','end returns to privileged mode');
r=d.run('show running-config | include 10.0.0.1');ok(r.out.trim()==='ip address 10.0.0.1 255.255.255.0','| include filters output');
r=d.run('show ip route');ok(/C\s+10\.0\.0\.0\/24 is directly connected, GigabitEthernet0\/0/.test(r.out)&&/L\s+10\.0\.0\.1\/32/.test(r.out),'routing table shows C and L entries');
ok(d.help('show ip ').includes('route')&&d.help('show ip ').includes('interface'),'? help lists next keywords');
ok(d.complete('show ip rou')==='show ip route ','Tab completes a unique keyword');
ok(d.help('conf').includes('configure'),'? help completes partial word');
// ambiguity
r=d.run('s');ok(!!r.err,'ambiguous or invalid single letter is rejected');
// switch specifics
const S=new IosDevice({type:'switch',host:'SW1',interfaces:[['FastEthernet0/1',true],['FastEthernet0/2',true]]});
S.run('conf t');S.run('interface fa0/1');
r=S.run('ip address 1.1.1.1 255.255.255.0');ok(!!r.err,'ip address not allowed on a switch access port');
r=S.run('switchport access vlan 50');ok(r.out&&/Creating vlan 50/.test(r.out)&&S.cfg.vlans[50],'assigning a missing VLAN creates it, like real IOS');
r=S.run('switchport port-security');ok(r.err&&/dynamic port/.test(r.err),'port-security refused on a dynamic port');
r=R().run('switchport mode access');ok(!!r.err,'switchport commands are invalid on a router');
// subinterface rule
const RT=new IosDevice({type:'router',host:'R1',interfaces:[['GigabitEthernet0/0',true]]});RT.run('conf t');RT.run('interface g0/0.10');
r=RT.run('ip address 10.10.10.1 255.255.255.0');ok(r.err&&/subinterface/.test(r.err),'IP before encapsulation on a subinterface is refused');
// ssh keygen needs domain
const SS=new IosDevice({type:'router',host:'R1',interfaces:[['GigabitEthernet0/0',true]]});SS.run('conf t');
r=SS.run('crypto key generate rsa modulus 2048');ok(r.err&&/domain-name/.test(r.err),'RSA keys need a domain name first');
// ping
const P=new IosDevice(IOS_LABS.find(x=>x.id==='static').dev);
ok(/Success rate is 0 percent/.test(P.run('ping 192.168.2.10').out),'ping fails without a route');
P.run('conf t');P.run('ip route 192.168.2.0 255.255.255.0 10.0.12.2');P.run('end');
ok(/Success rate is 100 percent/.test(P.run('ping 192.168.2.10').out),'ping succeeds once the route exists');
// route with unreachable next hop is not installed
const Q=new IosDevice(IOS_LABS.find(x=>x.id==='static').dev);Q.run('conf t');Q.run('ip route 192.168.2.0 255.255.255.0 172.16.99.2');
ok(!Q.allRoutes().some(x=>x.code==='S'),'static route with an unreachable next hop is not installed');
// floating static stays hidden while the primary exists, appears when primary is gone
Q.run('ip route 192.168.2.0 255.255.255.0 10.0.12.2');Q.run('ip route 192.168.2.0 255.255.255.0 10.0.13.3 200');
ok(Q.routeFor('192.168.2.10').ad===1,'primary route preferred over floating static');
Q.run('interface gi0/0');Q.run('shutdown');
ok(Q.routeFor('192.168.2.10')&&Q.routeFor('192.168.2.10').ad===200,'floating static takes over when the primary link goes down');
// ospf neighbour needs coverage, matching area, not passive
const O=new IosDevice(IOS_LABS.find(x=>x.id==='ospf').dev);O.run('conf t');O.run('router ospf 1');
ok(O.ospfNeighbors().length===0,'no OSPF neighbour before network statements');
O.run('network 10.0.12.0 0.0.0.3 area 1');ok(O.ospfNeighbors().length===0,'area mismatch prevents adjacency');
O.run('no network 10.0.12.0 0.0.0.3 area 1');O.run('network 10.0.12.0 0.0.0.3 area 0');ok(O.ospfNeighbors().length===1,'matching area forms adjacency');
O.run('passive-interface gi0/0');ok(O.ospfNeighbors().length===0,'passive interface drops the neighbour');
// NAT
const N=new IosDevice(IOS_LABS.find(x=>x.id==='nat').dev);
for(const l of ['conf t','access-list 1 permit 192.168.1.0 0.0.0.255','interface gi0/0','ip nat inside','interface gi0/1','ip nat outside','exit','ip nat inside source list 1 interface gi0/1 overload','end'])N.run(l);
ok(N.natWorks()&&/203\.0\.113\.2:1024/.test(N.run('show ip nat translations').out),'NAT translations appear when correctly configured');
N.run('conf t');N.run('interface gi0/0');N.run('no ip nat inside');N.run('end');ok(!N.natWorks()&&N.run('show ip nat translations').out==='','NAT stops when an interface role is missing');
// ACL parsing
const A=new IosDevice(IOS_LABS.find(x=>x.id==='extacl').dev);A.run('conf t');
ok(!!A.run('access-list 120 permit tcp any any eq bogus').err,'bad port name rejected');
ok(!A.run('access-list 120 permit tcp any any eq www').err&&A.cfg.acls['120'].entries[0].port===80,'port names map to numbers');
ok(!!A.run('access-list 5 permit tcp any any').err,'extended entry in a standard list is rejected');
ok(!!A.run('access-list 120 permit ip any').err,'incomplete extended ACE rejected');
A.run('ip access-list extended X');ok(A.mode==='config-ext-nacl','named ACL mode');A.run('deny tcp host 1.1.1.1 any eq 23');
ok(/deny tcp host 1\.1\.1\.1 any eq 23/.test(A.run('do show access-lists').out),'show access-lists prints entries');
// trunk allowed list add
const T=new IosDevice(IOS_LABS.find(x=>x.id==='trunk').dev);T.run('conf t');T.run('interface gi0/1');T.run('switchport mode trunk');T.run('switchport trunk allowed vlan 10,20');T.run('switchport trunk allowed vlan add 99');
ok(eqSet2(T.cfg.ifs['GigabitEthernet0/1'].sw.allowed,[10,20,99]),'allowed vlan add extends the list');
ok(/Gi0\/1\s+on\s+802\.1q\s+trunking\s+1/.test(T.run('do show interfaces trunk').out),'show interfaces trunk lists the port');
function eqSet2(s,a){return s&&s.size===a.length&&a.every(v=>s.has(v))}
// save flag
const B=new IosDevice(IOS_LABS[0].dev);B.run('enable');ok(B.saved,'fresh device counts as saved');B.run('conf t');B.run('hostname X');ok(!B.saved,'a config change marks it unsaved');B.run('end');B.run('write memory');ok(B.saved,'write memory saves');
console.log(f?'FAILS '+f:'ALL PASS');process.exit(f?1:0);
