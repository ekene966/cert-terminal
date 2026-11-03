"""CCNA long scenarios and exhibits (round 4). Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
F="Fundamentals";A="Access";C="Connectivity";V="Services";N="Net-Security";U="Automation"
S(F,"1.6","A company has 172.16.0.0/16 and needs 60 subnets, each supporting at least 1000 hosts. Which mask BEST meets both needs?",
 "/22 (255.255.252.0)",["/21 (255.255.248.0)|It gives only 32 subnets from a /16.","/24 (255.255.255.0)|It supports only 254 hosts.","/20 (255.255.240.0)|It gives only 16 subnets."],
 "A /22 gives 64 subnets with 1022 hosts each.")
S(F,"1.6","A router interface is 192.168.4.130/26. Which range of usable host addresses is on that subnet?",
 "192.168.4.129 to 192.168.4.190",["192.168.4.128 to 192.168.4.191|These are the network and broadcast addresses.","192.168.4.65 to 192.168.4.126|That is a different block.","192.168.4.129 to 192.168.4.254|A /26 block ends at .191."],
 "The /26 block is .128 to .191; usable hosts are .129 to .190.")
S(F,"1.8","A technician sees the following on an interface. Which statement about the IPv6 address is correct?\n```\nR1# show ipv6 interface g0/0\n  2001:DB8:1:1::1/64\n  FE80::1\n```",
 "It has a global unicast address and a link-local address",["It has two global unicast addresses|FE80 is link-local.","It has an anycast and a multicast address|Neither is shown.","It has only a link-local address|The 2001 address is global."],
 "2001:DB8::/32 is a documentation global range and FE80::/10 is link-local.")
S(A,"2.2","Two switches are connected by two cables and are not forming an EtherChannel. One side is configured as 'channel-group 1 mode active' and the other as 'channel-group 1 mode on'. What is the problem?",
 "The modes are incompatible, so the ports will not bundle",["Both sides need mode auto|Auto works with desirable, not on.","EtherChannel needs different VLANs|VLANs are not the cause.","Spanning tree must be disabled|It is not required."],
 "LACP active cannot form a bundle with static on.")
S(A,"2.5","A new access switch is connected and spanning tree blocks the uplink that users need. The root bridge is a distribution switch. Which statement is MOST accurate?",
 "The blocked port is part of normal loop prevention and the other path forwards",["Spanning tree is broken and must be disabled|It is working as designed.","The new switch must become root immediately|It need not be root.","All blocked ports indicate a cable fault|Blocking is normal."],
 "Spanning tree blocks redundant paths to prevent loops.")
S(A,"2.1","A phone and a PC share a switch port. Voice traffic should be tagged and data untagged on different VLANs. Which configuration is correct?",
 "An access port with a data VLAN and a voice VLAN",["A trunk with the native VLAN set to 1|It is not the typical edge design.","An access port in the voice VLAN only|Data traffic would join the voice VLAN.","Two separate switches|It is not required."],
 "The voice VLAN feature tags phone traffic while the PC stays untagged.")
S(C,"3.1","R1 shows the route below. What does the 110 mean?\n```\nO 10.5.0.0/16 [110/65] via 10.1.1.2\n```",
 "The administrative distance of OSPF",["The OSPF cost of the route|The cost is 65.","The OSPF process ID|It is not shown here.","The number of hops to the network|OSPF uses cost."],
 "The first number is the administrative distance; the second is the metric.")
S(C,"3.3","R1 has a static route to 10.9.0.0/24 via 10.1.1.2 with distance 1 and an OSPF route to the same prefix with distance 110. A network engineer wants the static route to act only as a backup. What should be done?",
 "Set the static route's administrative distance above 110",["Delete the OSPF route|It removes the preferred path.","Lower the OSPF cost to zero|It does not change distance.","Disable the interface to 10.1.1.2|It removes the backup path."],
 "A floating static route uses a higher distance than the dynamic route.")
S(C,"3.4","An engineer wants OSPF to advertise only the 10.1.1.0/24 interface and not form neighbours on the LAN interface. Which command is BEST for the LAN interface?",
 "passive-interface for that interface",["shutdown on the interface|It stops the LAN.","no network 10.1.1.0|It stops advertising.","ip ospf priority 255|It makes it DR."],
 "Passive interfaces are advertised but send no hellos.")
S(C,"3.5","Two routers share the virtual gateway 192.168.1.1 using HSRP. R1 has priority 110 and R2 has priority 100, with no preemption. R1 fails, then returns. Which router is active after R1 returns?",
 "R2 stays active because preemption is off",["R1 becomes active immediately|Preemption is required for that.","Both routers become active|Only one is active.","Neither router is active|One remains active."],
 "Without preempt, the current active router remains active.")
S(V,"4.1","Inside users cannot reach the internet from R1 and the NAT table stays empty. The configuration is below. What is the MOST likely cause?\n```\nR1# show ip nat translations\nR1#\ninterface g0/0\n ip address 10.1.1.1 255.255.255.0\ninterface g0/1\n ip address 203.0.113.2 255.255.255.252\n```",
 "NAT roles and a rule are missing",["The DHCP pool is exhausted on the inside LAN|It does not affect NAT rules.","Spanning tree is blocking the outside port|It would not explain missing NAT settings.","The ISP gateway is currently down|A configured NAT would still show translations."],
 "NAT needs ip nat inside and outside on the interfaces plus a translation statement.")
S(V,"4.2","A router's clock keeps drifting and logs show different times than a neighbour. NTP is configured but the output below appears. What is the issue?\n```\nR1# show ntp status\nClock is unsynchronized, stratum 16\n```",
 "R1 is not reaching a valid NTP server",["R1 is a stratum 1 server|Stratum 16 means unsynchronised.","The clock is too fast for NTP to adjust|NTP can adjust it.","NTP is in broadcast mode|A synchronised device would show a lower stratum."],
 "Stratum 16 means the device is unsynchronised.")
S(V,"4.4","A manager wants a switch to report interface problems to a central server without the server asking each time. Which SNMP feature fits BEST?",
 "SNMP traps sent to the manager",["SNMP polling with get requests|The server must ask.","A syslog server's disk quota|It is not SNMP.","SNMP walks every minute|They are polling."],
 "Traps are unsolicited notifications from the agent.")
S(N,"5.6","An ACL is meant to allow only HTTPS from 10.1.1.0/24 to a server 192.168.5.10 and to block everything else to it. Which entry is correct?",
 "permit tcp 10.1.1.0 0.0.0.255 host 192.168.5.10 eq 443",["permit ip 10.1.1.0 0.0.0.255 any|It allows all traffic.","deny tcp any any eq 443|It blocks HTTPS.","permit udp 10.1.1.0 0.0.0.255 host 192.168.5.10 eq 443|HTTPS uses TCP."],
 "A TCP permit for port 443 to the server follows the requirement.")
S(N,"5.7","A user plugs a small switch into an office port and creates a loop, causing outages. Which feature BEST protects against this on access ports?",
 "BPDU guard together with PortFast",["Port security with sticky MAC only|It does not stop loops.","VTP in transparent mode|It does not stop loops.","CDP with a long timer|It does not stop loops."],
 "BPDU guard disables an edge port that receives BPDUs.")
S(N,"5.9","A company wants wireless guests to reach only the internet and requires acceptance of terms on connection. Which design is BEST?",
 "A guest WLAN on its own VLAN with a captive portal",["The corporate WLAN with a shared password|It exposes internal systems.","An open WLAN bridged to the server VLAN|It exposes servers.","WEP with the corporate password|WEP is insecure."],
 "A separate guest WLAN and captive portal enforce terms and limit access.")
S(N,"5.1","A security team finds that a pre-existing weakness in a device was exploited before the vendor knew about it. Which term describes this?",
 "A zero-day exploit",["A man-in-the-middle attack|It describes interception.","A brute-force attack|It describes guessing.","A denial-of-service flood|It describes overload."],
 "A zero-day is exploited before a fix exists.")
S(U,"6.5","A team wants to describe the desired end state of 200 switches in files and have a tool apply them repeatedly with the same result. Which approach is this?",
 "Declarative configuration management with idempotent runs",["Manual CLI typing on each switch|It is not repeatable.","A one-time copy of running configs|It is not desired-state.","A daily reboot|It is not configuration."],
 "Declarative tools converge devices to a desired state.")
S(U,"6.4","A script calls a controller API and receives the following. Which statement is correct?\n```\nHTTP/1.1 201 Created\nLocation: /api/v1/vlans/42\n```",
 "A new VLAN resource was created at that location",["The VLAN already existed and was updated|That would be 200 or 204.","The request was not authorised|That would be 401 or 403.","The server could not find the resource|That would be 404."],
 "201 means a resource was created and Location gives its address.")
S(U,"6.6","Which Python expression retrieves the IP address for interface 'g0/1' from this data?\n```\ndata = {\"interfaces\": [{\"name\": \"g0/0\", \"ip\": \"10.0.0.1\"}, {\"name\": \"g0/1\", \"ip\": \"10.0.1.1\"}]}\n```",
 "data[\"interfaces\"][1][\"ip\"]",["data[\"ip\"][1]|There is no top-level ip key.","data.interfaces[1].ip|Dictionaries do not use attributes.","data[1][\"interfaces\"]|The index is on the wrong level."],
 "Index the interfaces list, then the second item, then the ip key.")
S(F,"1.12","A company runs many virtual machines on one host and wants to connect them to different VLANs. Which component does this?",
 "A virtual switch with trunked uplinks",["A hub on each virtual machine|It is not applicable.","A wireless access point|It is for wireless.","An unmanaged bridge between hosts|It cannot tag VLANs."],
 "Virtual switches map VMs to VLANs and trunk to the physical network.")
S(F,"1.13","A switch receives a frame for a destination MAC address that is not in its MAC table. What does it do?",
 "Floods the frame out all ports except the one it arrived on",["Drops the frame|It would break communication.","Sends the frame to the router only|It does not target the router.","Sends it back to the source|It would not reach the destination."],
 "Unknown unicast frames are flooded within the VLAN.")
