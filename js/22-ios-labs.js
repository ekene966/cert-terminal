'use strict';
/* v13: CCNA hands-on labs for the IOS simulator (js/21-ios-sim.js).
   Each lab = a starting device + tasks. A task passes when its test() sees the right device state, not when a specific command text is typed,
   so any valid way of getting there counts. "solution" is the reference command list; the test suite runs it and requires every task to pass. */

const swPorts=(pre,from,to)=>Array.from({length:to-from+1},(_,i)=>[pre+(from+i),true]);
const eqSet=(s,arr)=>!!s&&s.size===arr.length&&arr.every(v=>s.has(v));
const ifc=(d,n)=>d.cfg.ifs[n];
const aclFirst=(d,n)=>{const a=d.cfg.acls[n];return a&&a.entries.filter(e=>!e.remark)};
const rtr=(d,net,mask,nh,ad)=>d.cfg.routes.some(r=>r.net===net&&r.mask===mask&&r.nh===nh&&r.ad===ad);

const IOS_LABS=[
 {id:'basics',n:1,title:'First-time device setup',obj:'5.3',domain:'Net-Security',level:'Easy',
  scenario:'A new router arrives with a factory configuration. You are logged in at user mode. Secure it and name it before it goes on the network.',
  topo:'[ Console cable ] ── R1',
  dev:{type:'router',host:'Router',start:'user',interfaces:[['GigabitEthernet0/0',true]]},
  tasks:[
   {t:'Enter privileged mode, then global configuration mode.',test:d=>d.ranShow('configure terminal'),hint:'enable, then configure terminal (conf t works).'},
   {t:'Name the router EDGE-R1.',test:d=>d.cfg.hostname==='EDGE-R1',hint:'hostname EDGE-R1'},
   {t:'Protect privileged mode with an ENCRYPTED password: use secret, not password.',test:d=>!!d.cfg.secret,hint:'enable secret <password>'},
   {t:'Console line: set a password and require it.',test:d=>!!d.cfg.con.pw&&d.cfg.con.login,hint:'line console 0, then password <pw> and login.'},
   {t:'VTY lines 0 4: set a password and require it.',test:d=>!!d.cfg.vty.pw&&d.cfg.vty.login&&!d.cfg.vty.loginLocal,hint:'line vty 0 4, then password <pw> and login.'},
   {t:'Encrypt the plain-text line passwords in the configuration.',test:d=>d.cfg.svcEnc,hint:'service password-encryption (global config)'},
   {t:'Add a login banner containing the word "authorized".',test:d=>!!d.cfg.banner&&/authorized/i.test(d.cfg.banner),hint:'banner motd # Authorized access only #'},
   {t:'Save the configuration to NVRAM.',test:d=>d.saved&&d.mode==='priv',hint:'Leave config mode (end), then copy running-config startup-config (or write memory).'}],
  solution:['enable','configure terminal','hostname EDGE-R1','enable secret Cisco123','line console 0','password conpass','login','exit','line vty 0 4','password vtypass','login','exit','service password-encryption','banner motd # Authorized access only #','end','copy running-config startup-config'],
  why:'Always use enable secret (hashed) instead of enable password, protect every access line, and save with copy run start so a reload does not lose the work.'},

 {id:'vlans',n:2,title:'Create VLANs and assign access ports',obj:'2.1',domain:'Access',level:'Easy',
  scenario:'Switch SW1 has all ports in VLAN 1. Create the departments below and put each group of ports in its VLAN as access ports.\n  VLAN 10 SALES: Fa0/1-4\n  VLAN 20 ENGINEERING: Fa0/5-8\n  VLAN 30 GUEST: Fa0/9-10',
  topo:'PCs ── Fa0/1-10 [ SW1 ]',
  dev:{type:'switch',host:'SW1',interfaces:swPorts('FastEthernet0/',1,12)},
  tasks:[
   {t:'Create VLAN 10 named SALES.',test:d=>d.cfg.vlans[10]==='SALES',hint:'vlan 10, then name SALES (names are case-sensitive).'},
   {t:'Create VLAN 20 named ENGINEERING.',test:d=>d.cfg.vlans[20]==='ENGINEERING',hint:'vlan 20 then name ENGINEERING'},
   {t:'Create VLAN 30 named GUEST.',test:d=>d.cfg.vlans[30]==='GUEST',hint:'vlan 30 then name GUEST'},
   {t:'Fa0/1-4: access ports in VLAN 10.',test:d=>[1,2,3,4].every(k=>{const i=ifc(d,'FastEthernet0/'+k);return i.sw.mode==='access'&&i.sw.access===10}),hint:'interface range fa0/1 - 4, then switchport mode access and switchport access vlan 10.'},
   {t:'Fa0/5-8: access ports in VLAN 20.',test:d=>[5,6,7,8].every(k=>{const i=ifc(d,'FastEthernet0/'+k);return i.sw.mode==='access'&&i.sw.access===20}),hint:'Same idea with interface range fa0/5 - 8.'},
   {t:'Fa0/9-10: access ports in VLAN 30.',test:d=>[9,10].every(k=>{const i=ifc(d,'FastEthernet0/'+k);return i.sw.mode==='access'&&i.sw.access===30}),hint:'interface range fa0/9 - 10'},
   {t:'Verify with show vlan brief.',test:d=>d.ranShow('show vlan brief'),hint:'From privileged mode, or use "do show vlan brief" inside config mode.'}],
  solution:['configure terminal','vlan 10','name SALES','vlan 20','name ENGINEERING','vlan 30','name GUEST','exit','interface range fa0/1 - 4','switchport mode access','switchport access vlan 10','exit','interface range fa0/5 - 8','switchport mode access','switchport access vlan 20','exit','interface range fa0/9 - 10','switchport mode access','switchport access vlan 30','end','show vlan brief'],
  why:'A VLAN is a separate broadcast domain. Create it, name it, then make each port an access port in the right VLAN. Always verify with show vlan brief.'},

 {id:'trunk',n:3,title:'Configure a trunk between switches',obj:'2.2',domain:'Access',level:'Medium',
  scenario:'SW1 connects to SW2 over Gi0/1. VLANs 10, 20 and 99 already exist. Configure the uplink as an 802.1Q trunk that carries only those VLANs, with VLAN 99 as the native VLAN.',
  topo:'[ SW1 ] Gi0/1 ══ trunk ══ [ SW2 ]',
  dev:{type:'switch',host:'SW1',interfaces:[['GigabitEthernet0/1',true],['GigabitEthernet0/2',true],...swPorts('FastEthernet0/',1,4)],init:['vlan 10','name SALES','vlan 20','name ENGINEERING','vlan 99','name NATIVE']},
  tasks:[
   {t:'Make Gi0/1 a trunk port.',test:d=>ifc(d,'GigabitEthernet0/1').sw.mode==='trunk',hint:'interface gi0/1, then switchport mode trunk'},
   {t:'Set the native VLAN on the trunk to 99.',test:d=>ifc(d,'GigabitEthernet0/1').sw.native===99,hint:'switchport trunk native vlan 99'},
   {t:'Allow only VLANs 10, 20 and 99 on the trunk.',test:d=>eqSet(ifc(d,'GigabitEthernet0/1').sw.allowed,[10,20,99]),hint:'switchport trunk allowed vlan 10,20,99 (this replaces the list)'},
   {t:'Describe the port as UPLINK-TO-SW2.',test:d=>ifc(d,'GigabitEthernet0/1').desc==='UPLINK-TO-SW2',hint:'description UPLINK-TO-SW2'},
   {t:'Verify with show interfaces trunk.',test:d=>d.ranShow('show interfaces trunk'),hint:'show interfaces trunk'}],
  solution:['configure terminal','interface gi0/1','switchport mode trunk','switchport trunk native vlan 99','switchport trunk allowed vlan 10,20,99','description UPLINK-TO-SW2','end','show interfaces trunk'],
  why:'A trunk carries many VLANs over one link using 802.1Q tags. Restrict the allowed list to what you need and set the native VLAN to an unused one, matching on both ends.'},

 {id:'rosd',n:4,title:'Router on a stick (inter-VLAN routing)',obj:'2.1',domain:'Access',level:'Medium',
  scenario:'R1 Gi0/0 connects to a switch trunk. Route between VLAN 10 (192.168.10.0/24) and VLAN 20 (192.168.20.0/24) using subinterfaces. The router uses the first address of each network.',
  topo:'[ R1 ] Gi0/0 ══ trunk ══ [ SW1 ] ── VLAN 10 / VLAN 20',
  dev:{type:'router',host:'R1',interfaces:[['GigabitEthernet0/0',true]]},
  tasks:[
   {t:'Bring the physical interface Gi0/0 up (it needs no IP address).',test:d=>!ifc(d,'GigabitEthernet0/0').shut,hint:'interface gi0/0, then no shutdown'},
   {t:'Gi0/0.10: 802.1Q VLAN 10, address 192.168.10.1/24.',test:d=>{const i=ifc(d,'GigabitEthernet0/0.10');return !!i&&!!i.encap&&i.encap.vlan===10&&i.ip==='192.168.10.1'&&i.mask==='255.255.255.0'},hint:'interface gi0/0.10, encapsulation dot1Q 10 FIRST, then ip address 192.168.10.1 255.255.255.0'},
   {t:'Gi0/0.20: 802.1Q VLAN 20, address 192.168.20.1/24.',test:d=>{const i=ifc(d,'GigabitEthernet0/0.20');return !!i&&!!i.encap&&i.encap.vlan===20&&i.ip==='192.168.20.1'&&i.mask==='255.255.255.0'},hint:'Same as above for VLAN 20.'},
   {t:'Verify: both networks appear as connected (C) in show ip route.',test:d=>d.ranShow('show ip route')&&['192.168.10.0','192.168.20.0'].every(n=>d.allRoutes().some(r=>r.code==='C'&&r.net===n)),hint:'show ip route. Subinterfaces only come up when the physical interface is up.'}],
  solution:['configure terminal','interface gi0/0','no shutdown','interface gi0/0.10','encapsulation dot1Q 10','ip address 192.168.10.1 255.255.255.0','interface gi0/0.20','encapsulation dot1Q 20','ip address 192.168.20.1 255.255.255.0','end','show ip route'],
  why:'Each VLAN gets one subinterface tagged with its VLAN ID; the IP address is the default gateway for that VLAN. IOS requires the encapsulation command before the IP address.'},

 {id:'static',n:5,title:'Static, default and floating static routes',obj:'3.3',domain:'Connectivity',level:'Medium',
  scenario:'R1 is already addressed:\n  Gi0/0 10.0.12.1/24 → R2 (primary path)\n  Gi0/3 10.0.13.1/30 → R3 (backup path)\n  Gi0/2 203.0.113.2/30 → ISP (203.0.113.1)\nThe remote LAN 192.168.2.0/24 sits behind R2 (10.0.12.2) and behind R3 (10.0.13.3).',
  topo:'LAN ─ [ R1 ] ── R2 ── 192.168.2.0/24\n          ├── R3 (backup)\n          └── ISP',
  dev:{type:'router',host:'R1',interfaces:[['GigabitEthernet0/0',true],['GigabitEthernet0/1',true],['GigabitEthernet0/2',true],['GigabitEthernet0/3',true]],
   init:['interface gi0/0','ip address 10.0.12.1 255.255.255.0','no shutdown','interface gi0/1','ip address 192.168.1.1 255.255.255.0','no shutdown','interface gi0/2','ip address 203.0.113.2 255.255.255.252','no shutdown','interface gi0/3','ip address 10.0.13.1 255.255.255.252','no shutdown'],
   remote:['192.168.2.10','8.8.8.8'],hosts:[]},
  tasks:[
   {t:'Static route to 192.168.2.0/24 via R2 (10.0.12.2).',test:d=>rtr(d,'192.168.2.0','255.255.255.0','10.0.12.2',1),hint:'ip route 192.168.2.0 255.255.255.0 10.0.12.2'},
   {t:'Default route to the ISP (203.0.113.1).',test:d=>rtr(d,'0.0.0.0','0.0.0.0','203.0.113.1',1),hint:'ip route 0.0.0.0 0.0.0.0 203.0.113.1'},
   {t:'Floating static route to 192.168.2.0/24 via R3 (10.0.13.3) that is used only if the R2 route fails (administrative distance 200).',test:d=>rtr(d,'192.168.2.0','255.255.255.0','10.0.13.3',200),hint:'Add the distance at the end: ip route 192.168.2.0 255.255.255.0 10.0.13.3 200'},
   {t:'Prove it: ping 192.168.2.10 successfully.',test:d=>d.ranShow('ping <dst>')&&d.canPing('192.168.2.10'),hint:'ping 192.168.2.10 (it fails until the route exists)'},
   {t:'Verify the routing table with show ip route.',test:d=>d.ranShow('show ip route'),hint:'show ip route'}],
  solution:['configure terminal','ip route 192.168.2.0 255.255.255.0 10.0.12.2','ip route 0.0.0.0 0.0.0.0 203.0.113.1','ip route 192.168.2.0 255.255.255.0 10.0.13.3 200','end','ping 192.168.2.10','show ip route'],
  why:'A static route needs a network, a mask and a next hop. The default route is 0.0.0.0/0. A static route with a higher administrative distance than the default of 1 stays hidden until the better route disappears (a floating static route).'},

 {id:'ospf',n:6,title:'Single-area OSPFv2',obj:'3.4',domain:'Connectivity',level:'Medium',
  scenario:'R1 Gi0/0 (10.0.12.1/30) links to R2 and Gi0/1 (192.168.1.1/24) is a user LAN. Run OSPF process 1, area 0, with router ID 1.1.1.1. Do not send OSPF hellos to the user LAN.',
  topo:'LAN ─ Gi0/1 [ R1 ] Gi0/0 ── R2 (area 0)',
  dev:{type:'router',host:'R1',interfaces:[['GigabitEthernet0/0',true],['GigabitEthernet0/1',true]],
   init:['interface gi0/0','ip address 10.0.12.1 255.255.255.252','no shutdown','interface gi0/1','ip address 192.168.1.1 255.255.255.0','no shutdown'],
   ospfNeighbors:[{rid:'2.2.2.2',ip:'10.0.12.2',via:'GigabitEthernet0/0',area:0,routes:[{net:'192.168.2.0',mask:'255.255.255.0',metric:2},{net:'10.0.23.0',mask:'255.255.255.252',metric:2}]}]},
  tasks:[
   {t:'Start OSPF process 1 and set the router ID to 1.1.1.1.',test:d=>!!d.cfg.ospf&&d.cfg.ospf.pid===1&&d.cfg.ospf.rid==='1.1.1.1',hint:'router ospf 1, then router-id 1.1.1.1'},
   {t:'Advertise the link to R2 (10.0.12.0/30) in area 0.',test:d=>{const i=ifc(d,'GigabitEthernet0/0'),c=d.ospfCovers(i);return !!c&&String(c.area)==='0'},hint:'network 10.0.12.0 0.0.0.3 area 0 (wildcard mask, not subnet mask)'},
   {t:'Advertise the user LAN (192.168.1.0/24) in area 0.',test:d=>{const i=ifc(d,'GigabitEthernet0/1'),c=d.ospfCovers(i);return !!c&&String(c.area)==='0'},hint:'network 192.168.1.0 0.0.0.255 area 0'},
   {t:'Make Gi0/1 passive so no OSPF hellos go to the user LAN.',test:d=>{const o=d.cfg.ospf;return !!o&&(o.passive.has('GigabitEthernet0/1')||o.passiveDefault&&!o.nonPassive.has('GigabitEthernet0/1'))},hint:'passive-interface gi0/1 (inside the router ospf section)'},
   {t:'R2 becomes a FULL neighbour. Check with show ip ospf neighbor.',test:d=>d.ospfNeighbors().length>0&&d.ranShow('show ip ospf neighbor'),hint:'show ip ospf neighbor. No neighbour? Check the network statement covers Gi0/0 and the interface is not passive.'},
   {t:'See OSPF routes (O) with show ip route.',test:d=>d.ranShow('show ip route')&&d.allRoutes().some(r=>r.code==='O'),hint:'show ip route'}],
  solution:['configure terminal','router ospf 1','router-id 1.1.1.1','network 10.0.12.0 0.0.0.3 area 0','network 192.168.1.0 0.0.0.255 area 0','passive-interface gi0/1','end','show ip ospf neighbor','show ip route'],
  why:'The network command takes a WILDCARD mask and enables OSPF on every interface whose address falls inside it. Passive interfaces still advertise their network but form no neighbours, which is right for user LANs.'},

 {id:'stdacl',n:7,title:'Standard ACL near the destination',obj:'5.6',domain:'Net-Security',level:'Medium',
  scenario:'Host 192.168.10.50 on the LAN (Gi0/0) must not reach the server network 10.10.10.0/24 (Gi0/1). Everyone else must still get through. Standard ACLs match only the source address, so apply the list close to the destination.',
  topo:'LAN 192.168.10.0/24 ─ Gi0/0 [ R1 ] Gi0/1 ─ servers 10.10.10.0/24',
  dev:{type:'router',host:'R1',interfaces:[['GigabitEthernet0/0',true],['GigabitEthernet0/1',true]],
   init:['interface gi0/0','ip address 192.168.10.1 255.255.255.0','no shutdown','interface gi0/1','ip address 10.10.10.1 255.255.255.0','no shutdown']},
  tasks:[
   {t:'Create numbered ACL 10 that denies host 192.168.10.50.',test:d=>{const e=aclFirst(d,'10');return !!e&&e.length>0&&e[0].action==='deny'&&e[0].src.ip==='192.168.10.50'&&e[0].src.wc==='0.0.0.0'},hint:'access-list 10 deny host 192.168.10.50 (or deny 192.168.10.50)'},
   {t:'Permit everything else (every ACL ends with an invisible deny).',test:d=>{const e=aclFirst(d,'10');return !!e&&e.length>1&&e.slice(1).some(x=>x.action==='permit'&&x.src.any)},hint:'access-list 10 permit any, after the deny line.'},
   {t:'Apply ACL 10 outbound on Gi0/1.',test:d=>ifc(d,'GigabitEthernet0/1').aclOut==='10',hint:'interface gi0/1, then ip access-group 10 out'},
   {t:'Verify with show access-lists.',test:d=>d.ranShow('show access-lists')||d.ranShow('show ip access-lists'),hint:'show access-lists'}],
  solution:['configure terminal','access-list 10 deny host 192.168.10.50','access-list 10 permit any','interface gi0/1','ip access-group 10 out','end','show access-lists'],
  why:'ACLs are read top to bottom and stop at the first match. Standard ACLs (1-99) filter by source only, so place them near the destination. The implicit deny at the end drops anything not permitted.'},

 {id:'extacl',n:8,title:'Extended named ACL near the source',obj:'5.6',domain:'Net-Security',level:'Hard',
  scenario:'Block Telnet from the 192.168.20.0/24 LAN (Gi0/0) to the server 10.10.10.10 only. All other traffic must be allowed. Extended ACLs can match source, destination and port, so apply the list close to the source. Name it BLOCK_TELNET.',
  topo:'LAN 192.168.20.0/24 ─ Gi0/0 [ R1 ] Gi0/1 ─ server 10.10.10.10',
  dev:{type:'router',host:'R1',interfaces:[['GigabitEthernet0/0',true],['GigabitEthernet0/1',true]],
   init:['interface gi0/0','ip address 192.168.20.1 255.255.255.0','no shutdown','interface gi0/1','ip address 10.10.10.1 255.255.255.0','no shutdown']},
  tasks:[
   {t:'Create extended ACL BLOCK_TELNET with a line that denies TCP port 23 (telnet) from 192.168.20.0/24 to host 10.10.10.10.',test:d=>{const e=aclFirst(d,'BLOCK_TELNET');const a=d.cfg.acls.BLOCK_TELNET;return !!a&&a.kind==='extended'&&e.some(x=>x.action==='deny'&&x.proto==='tcp'&&x.src.ip==='192.168.20.0'&&x.src.wc==='0.0.0.255'&&x.dst&&x.dst.ip==='10.10.10.10'&&x.dst.wc==='0.0.0.0'&&x.port===23)},hint:'ip access-list extended BLOCK_TELNET, then deny tcp 192.168.20.0 0.0.0.255 host 10.10.10.10 eq 23'},
   {t:'Permit all other IP traffic.',test:d=>{const e=aclFirst(d,'BLOCK_TELNET');if(!e)return false;const di=e.findIndex(x=>x.action==='deny'&&x.port===23),pi=e.findIndex(x=>x.action==='permit'&&x.proto==='ip'&&x.src.any&&x.dst&&x.dst.any);return pi>=0&&di>=0&&pi>di},hint:'permit ip any any, placed AFTER the deny line.'},
   {t:'Apply the ACL inbound on Gi0/0 (closest to the source).',test:d=>ifc(d,'GigabitEthernet0/0').aclIn==='BLOCK_TELNET',hint:'interface gi0/0, then ip access-group BLOCK_TELNET in'},
   {t:'Verify with show access-lists.',test:d=>d.ranShow('show access-lists')||d.ranShow('show ip access-lists'),hint:'show access-lists'}],
  solution:['configure terminal','ip access-list extended BLOCK_TELNET','deny tcp 192.168.20.0 0.0.0.255 host 10.10.10.10 eq 23','permit ip any any','exit','interface gi0/0','ip access-group BLOCK_TELNET in','end','show access-lists'],
  why:'Extended ACLs (100-199 or named) match protocol, source, destination and port, so place them as close to the source as you can to stop unwanted traffic early. Remember wildcard masks are the inverse of subnet masks.'},

 {id:'dhcp',n:9,title:'DHCP server and relay',obj:'4.6',domain:'Services',level:'Medium',
  scenario:'R1 serves LAN10 (Gi0/0, 192.168.10.1/24) with DHCP itself. LAN20 (Gi0/1, 192.168.20.1/24) is served by a central DHCP server at 10.0.0.5, reachable through Gi0/2.',
  topo:'LAN10 ─ Gi0/0 [ R1 ] Gi0/1 ─ LAN20\n               Gi0/2 ─ DHCP server 10.0.0.5',
  dev:{type:'router',host:'R1',interfaces:[['GigabitEthernet0/0',true],['GigabitEthernet0/1',true],['GigabitEthernet0/2',true]],
   init:['interface gi0/0','ip address 192.168.10.1 255.255.255.0','no shutdown','interface gi0/1','ip address 192.168.20.1 255.255.255.0','no shutdown','interface gi0/2','ip address 10.0.0.1 255.255.255.0','no shutdown']},
  tasks:[
   {t:'Exclude 192.168.10.1 to 192.168.10.10 from being handed out.',test:d=>d.cfg.dhcpEx.some(e=>e.a==='192.168.10.1'&&e.b==='192.168.10.10'),hint:'ip dhcp excluded-address 192.168.10.1 192.168.10.10 (global config, before or after the pool)'},
   {t:'Create pool LAN10 for 192.168.10.0/24.',test:d=>{const p=d.cfg.dhcpPools.LAN10;return !!p&&p.net==='192.168.10.0'&&p.mask==='255.255.255.0'},hint:'ip dhcp pool LAN10, then network 192.168.10.0 255.255.255.0'},
   {t:'In that pool set the default gateway 192.168.10.1 and DNS server 8.8.8.8.',test:d=>{const p=d.cfg.dhcpPools.LAN10;return !!p&&p.gw==='192.168.10.1'&&p.dns==='8.8.8.8'},hint:'default-router 192.168.10.1 and dns-server 8.8.8.8'},
   {t:'Relay LAN20 DHCP requests to the server 10.0.0.5.',test:d=>ifc(d,'GigabitEthernet0/1').helper.includes('10.0.0.5'),hint:'On the interface facing the clients (Gi0/1): ip helper-address 10.0.0.5'},
   {t:'Verify with show ip dhcp pool.',test:d=>d.ranShow('show ip dhcp pool'),hint:'show ip dhcp pool'}],
  solution:['configure terminal','ip dhcp excluded-address 192.168.10.1 192.168.10.10','ip dhcp pool LAN10','network 192.168.10.0 255.255.255.0','default-router 192.168.10.1','dns-server 8.8.8.8','exit','interface gi0/1','ip helper-address 10.0.0.5','end','show ip dhcp pool'],
  why:'Exclude the addresses you use statically, then define the pool. DHCP discovery is a broadcast that routers do not forward, so ip helper-address on the client-facing interface turns it into a unicast to the real server.'},

 {id:'nat',n:10,title:'NAT overload (PAT)',obj:'4.1',domain:'Services',level:'Hard',
  scenario:'Inside LAN 192.168.1.0/24 (Gi0/0) must share the single public address on Gi0/1 (203.0.113.2/30, ISP gateway 203.0.113.1) to reach the internet.',
  topo:'LAN 192.168.1.0/24 ─ Gi0/0 [ R1 ] Gi0/1 ─ ISP',
  dev:{type:'router',host:'R1',interfaces:[['GigabitEthernet0/0',true],['GigabitEthernet0/1',true]],
   init:['interface gi0/0','ip address 192.168.1.1 255.255.255.0','no shutdown','interface gi0/1','ip address 203.0.113.2 255.255.255.252','no shutdown'],
   natHosts:['192.168.1.10','192.168.1.11'],remote:['8.8.8.8'],hosts:[]},
  tasks:[
   {t:'Create ACL 1 that permits the inside network 192.168.1.0/24.',test:d=>{const e=aclFirst(d,'1');return !!e&&e.some(x=>x.action==='permit'&&x.src.ip==='192.168.1.0'&&x.src.wc==='0.0.0.255')},hint:'access-list 1 permit 192.168.1.0 0.0.0.255'},
   {t:'Mark Gi0/0 as the NAT inside interface.',test:d=>ifc(d,'GigabitEthernet0/0').natSide==='inside',hint:'interface gi0/0, then ip nat inside'},
   {t:'Mark Gi0/1 as the NAT outside interface.',test:d=>ifc(d,'GigabitEthernet0/1').natSide==='outside',hint:'interface gi0/1, then ip nat outside'},
   {t:'Translate ACL 1 to the Gi0/1 address with overload.',test:d=>d.cfg.natRules.some(r=>r.acl==='1'&&r.ifn==='GigabitEthernet0/1'&&r.overload),hint:'ip nat inside source list 1 interface gi0/1 overload'},
   {t:'Add a default route to the ISP (203.0.113.1).',test:d=>rtr(d,'0.0.0.0','0.0.0.0','203.0.113.1',1),hint:'ip route 0.0.0.0 0.0.0.0 203.0.113.1'},
   {t:'Verify: show ip nat translations lists active translations.',test:d=>d.natWorks()&&d.ranShow('show ip nat translations'),hint:'show ip nat translations. Empty? One of the pieces above is missing.'}],
  solution:['configure terminal','access-list 1 permit 192.168.1.0 0.0.0.255','interface gi0/0','ip nat inside','interface gi0/1','ip nat outside','exit','ip nat inside source list 1 interface gi0/1 overload','ip route 0.0.0.0 0.0.0.0 203.0.113.1','end','show ip nat translations'],
  why:'PAT needs five things: an ACL that selects inside addresses, the inside and outside interface roles, and the translation rule with overload. Overload lets many inside hosts share one address by using different port numbers.'},

 {id:'ssh',n:11,title:'Secure remote access with SSH',obj:'4.8',domain:'Services',level:'Medium',
  scenario:'R1 (hostname R1) currently allows no remote login. Enable SSH version 2 only, with a local user admin, so engineers can manage it securely and Telnet is refused.',
  topo:'Engineer ── Gi0/0 10.1.1.1/24 [ R1 ]',
  dev:{type:'router',host:'R1',interfaces:[['GigabitEthernet0/0',true]],init:['interface gi0/0','ip address 10.1.1.1 255.255.255.0','no shutdown']},
  tasks:[
   {t:'Set the domain name lab.local (needed to generate keys).',test:d=>d.cfg.domain==='lab.local',hint:'ip domain-name lab.local'},
   {t:'Create a local user admin with an encrypted password.',test:d=>!!d.cfg.users.admin&&d.cfg.users.admin.kind==='secret',hint:'username admin secret <password>'},
   {t:'Generate RSA keys of at least 1024 bits.',test:d=>d.cfg.rsa>=1024,hint:'crypto key generate rsa modulus 2048 (fails until the domain name is set)'},
   {t:'Use SSH version 2.',test:d=>d.cfg.sshV==='2',hint:'ip ssh version 2'},
   {t:'VTY lines: accept SSH only and log in with the local user database.',test:d=>d.cfg.vty.transport==='ssh'&&d.cfg.vty.loginLocal,hint:'line vty 0 4, then transport input ssh and login local'},
   {t:'Verify with show ip ssh.',test:d=>d.ranShow('show ip ssh')&&d.cfg.rsa>0,hint:'show ip ssh (should say SSH Enabled - version 2.0)'}],
  solution:['configure terminal','ip domain-name lab.local','username admin secret Cisco123','crypto key generate rsa modulus 2048','ip ssh version 2','line vty 0 4','transport input ssh','login local','end','show ip ssh'],
  why:'SSH needs a hostname, a domain name and RSA keys. Then restrict the vty lines to SSH (no Telnet) and authenticate against local users with login local.'},

 {id:'portsec',n:12,title:'Port security on an access port',obj:'5.7',domain:'Net-Security',level:'Medium',
  scenario:'Fa0/1 connects a user PC and a small phone (two devices). Allow at most 2 MAC addresses, learn them dynamically and keep them, and just log violations without shutting the port.',
  topo:'PC + phone ── Fa0/1 [ SW1 ]',
  dev:{type:'switch',host:'SW1',interfaces:swPorts('FastEthernet0/',1,6)},
  tasks:[
   {t:'Make Fa0/1 an access port (port security needs a static mode).',test:d=>ifc(d,'FastEthernet0/1').sw.mode==='access',hint:'interface fa0/1, then switchport mode access'},
   {t:'Turn on port security on Fa0/1.',test:d=>!!ifc(d,'FastEthernet0/1').psec,hint:'switchport port-security'},
   {t:'Allow a maximum of 2 MAC addresses.',test:d=>{const p=ifc(d,'FastEthernet0/1').psec;return !!p&&p.max===2},hint:'switchport port-security maximum 2'},
   {t:'Learn addresses as sticky.',test:d=>{const p=ifc(d,'FastEthernet0/1').psec;return !!p&&p.sticky},hint:'switchport port-security mac-address sticky'},
   {t:'On violation, restrict (drop and log, port stays up).',test:d=>{const p=ifc(d,'FastEthernet0/1').psec;return !!p&&p.violation==='restrict'},hint:'switchport port-security violation restrict'},
   {t:'Verify with show port-security interface fa0/1.',test:d=>d.ranShow('show port-security interface <if...>'),hint:'show port-security interface fa0/1'}],
  solution:['configure terminal','interface fa0/1','switchport mode access','switchport port-security','switchport port-security maximum 2','switchport port-security mac-address sticky','switchport port-security violation restrict','end','show port-security interface fa0/1'],
  why:'Port security limits and tracks the MAC addresses on a port. Protect drops silently, restrict drops and logs, shutdown (the default) err-disables the port. It only works on ports that are statically access or trunk.'}
];
