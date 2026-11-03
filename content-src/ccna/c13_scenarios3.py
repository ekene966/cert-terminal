"""CCNA scenario and exhibit batch 3: troubleshooting decisions and output reading. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
F="Fundamentals";A="Access";C="Connectivity";V="Services";N="Net-Security";U="Automation"
S(F,"1.6","A technician must split 192.168.10.0/24 into four equal subnets for four departments, each with at least 50 hosts. Which mask BEST meets the requirement?",
 "255.255.255.192",["255.255.255.224|Only 30 hosts per subnet.","255.255.255.128|Only two subnets result.","255.255.255.240|Only 14 hosts per subnet."],
 "A /26 gives four subnets of 62 usable hosts each.")
S(F,"1.6","A host is configured with 10.4.9.200/27. Which address is the broadcast address of its subnet?",
 "10.4.9.223",["10.4.9.255|That is the broadcast of the /24.","10.4.9.192|That is the network address.","10.4.9.207|That is the broadcast of a /28."],
 "The /27 block containing .200 runs .192 to .223, so .223 is the broadcast.")
S(F,"1.10","A PC has the address 169.254.37.8 and cannot reach any server. What is the MOST likely cause?",
 "It did not receive a lease from a DHCP server",["The default gateway is down|A gateway failure would not assign this address.","The DNS server name is wrong|DNS settings do not create this address.","The subnet mask is too long|A mask error would not create an APIPA address."],
 "A 169.254.x.x address is self-assigned when DHCP fails.")
S(F,"1.9","An engineer sees the IPv6 address FE80::1 on an interface. Which statement is true about it?",
 "It is a link-local address used only on the local segment",["It is a global unicast address routable on the internet|Global addresses begin with 2000::/3.","It is a multicast address for all routers|Multicast begins with FF.","It is a unique local address for the whole site|Unique local addresses begin with FC00::/7."],
 "FE80::/10 is link-local and is not forwarded by routers.")
S(F,"1.5","A video call needs low delay and can tolerate a few lost packets. Which transport protocol is MOST appropriate?",
 "UDP, because it avoids retransmission delay",["TCP, because it guarantees ordered delivery|Retransmissions add delay to real-time media.","TCP, because it has a three-way handshake|The handshake does not help live media.","ICMP, because it measures latency|ICMP is not a transport for media."],
 "Real-time media prefers UDP because late retransmissions are useless.")
S(A,"2.1","Two PCs in the same VLAN on different switches cannot communicate, but PCs on the same switch can. The link between switches is up. What should be checked FIRST?",
 "Whether the interswitch link is a trunk allowing that VLAN",["Whether the routers have OSPF enabled|Same-VLAN traffic does not need routing.","Whether the DNS server is reachable|Reaching by address would still fail.","Whether the PCs have a default gateway|The gateway is not used inside a VLAN."],
 "Traffic for a VLAN crosses switches only if the trunk carries that VLAN.")
S(A,"2.2","A switch port connected to a switch shows the following. Which statement is correct?\n```\nSW1# show interfaces trunk\nPort   Mode  Encapsulation  Status    Native vlan\nGi0/1  on    802.1q         trunking  1\nPort   Vlans allowed on trunk\nGi0/1  1-10\n```\nA host in VLAN 20 on the far switch cannot reach the network.",
 "VLAN 20 is not allowed on the trunk",["The trunk uses the wrong encapsulation|802.1Q is correct.","The port is in access mode|The output shows trunking.","The native VLAN must be 20|The native VLAN does not decide this."],
 "Only VLANs 1 to 10 are allowed, so VLAN 20 traffic is dropped on this link.")
S(A,"2.4","Two switches are joined with two cables, but one link is blocked and bandwidth is not doubled. Which feature would use both links?",
 "EtherChannel",["A second VLAN on each cable|VLANs do not combine links.","A longer cable|Length does not affect forwarding.","A bigger MTU|MTU does not aggregate links."],
 "EtherChannel bundles parallel links into one logical link.")
S(A,"2.5","A new switch with a low bridge priority is plugged into a network and suddenly traffic reroutes through it, causing slowness. What happened?",
 "It won the root election with the lowest bridge ID",["It became the DHCP server|Spanning tree has no DHCP role.","It started routing between VLANs|Switches do not route by default.","It disabled all other switches|Spanning tree only blocks redundant links."],
 "The lowest bridge ID wins the root election and changes the topology.")
S(A,"2.7","A site wants centrally managed access points that share configuration and roam clients smoothly. Which architecture fits BEST?",
 "Controller-based with a wireless LAN controller",["Autonomous access points configured one by one|Each needs separate management.","A hub connected to each access point|A hub adds nothing here.","Ad hoc client-to-client networking|This does not scale."],
 "WLCs manage many lightweight APs from one place.")
S(C,"3.2","A router has these routes and receives a packet for 10.1.1.9. Which route is used?\n```\nR1# show ip route\nO  10.1.0.0/16 [110/20] via 192.168.1.2\nS  10.1.1.0/24 [1/0] via 192.168.1.6\nR  10.1.1.0/25 [120/2] via 192.168.1.10\n```",
 "The RIP /25 route, the longest match",["The OSPF route via 192.168.1.2|It has the lowest metric but a shorter prefix.","The static route via 192.168.1.6|It has the best administrative distance but a shorter prefix.","None, the packet is dropped|A matching route exists."],
 "Routers choose the longest matching prefix before considering distance or metric.")
S(C,"3.3","A router must send all traffic for unknown destinations to the ISP at 203.0.113.1. Which command is correct?",
 "ip route 0.0.0.0 0.0.0.0 203.0.113.1",["ip route 203.0.113.1 0.0.0.0 0.0.0.0|The arguments are in the wrong order.","ip default 203.0.113.1|This is not a valid command.","network 0.0.0.0 area 0|This is an OSPF statement."],
 "A default route uses 0.0.0.0 with mask 0.0.0.0 and the next hop.")
S(C,"3.4","Two OSPF routers on the same link stay in the EXSTART state. Which problem is the MOST likely cause?",
 "An MTU mismatch between the interfaces",["A different hello timer|That prevents neighbours forming earlier.","A mismatched OSPF area ID|That prevents the adjacency earlier.","A missing default route|It does not affect neighbour states."],
 "MTU mismatches commonly leave neighbours stuck exchanging database descriptions.")
S(C,"3.4","A network engineer wants the OSPF router with the highest priority to be elected the DR on a multi-access segment. What is the BEST action?",
 "Increase the interface priority on the chosen router",["Lower its router ID|The priority is checked first.","Disable OSPF on all other routers|This breaks adjacency.","Change the area number|The area does not decide the DR."],
 "The highest OSPF interface priority wins the DR election; router ID breaks ties.")
S(C,"3.5","Hosts need a default gateway that stays available if one router fails. Which solution is MOST appropriate?",
 "A first-hop redundancy protocol such as HSRP",["Static routes on every host|They do not fail over.","A second DHCP server|This does not provide a gateway failover.","Port security on the switch|It limits MAC addresses only."],
 "FHRPs share a virtual gateway address across routers.")
S(V,"4.1","Inside hosts using private addresses share one public address to reach the internet. Which NAT type does this?",
 "PAT, using port numbers to tell sessions apart",["Static NAT, one private to one public|Many hosts share one address here.","Dynamic NAT without ports|That uses a pool of addresses, not one.","Reverse proxy translation|This is not a NAT type."],
 "Port address translation maps many inside hosts to one outside address using ports.")
S(V,"4.2","Log messages from several routers have different timestamps, making incident correlation difficult. Which service should be configured?",
 "NTP, to share one time source",["SNMP traps to a manager|They do not set time.","DHCP relay|It forwards address requests.","CDP on all interfaces|It discovers neighbours."],
 "Synchronised clocks are needed to correlate logs.")
S(V,"4.3","Clients on a new VLAN receive no addresses from the DHCP server on a different subnet. The server is reachable. Which command is MOST likely missing on the VLAN gateway?",
 "ip helper-address to the server",["ip nat inside|NAT does not forward DHCP.","ip dhcp snooping|This is a security feature.","spanning-tree portfast|It speeds port transitions."],
 "A DHCP relay forwards client broadcasts to a server on another subnet.")
S(V,"4.5","A network team wants router messages of severity warning and above to be kept for investigation on a central server. Which service is used?",
 "Syslog with a remote logging host",["NetFlow collection of packet counts|It reports traffic, not messages.","SNMP polling of interface counters|It reads counters, not logs.","A TFTP server|It transfers files."],
 "Syslog sends log messages to a central server.")
S(V,"4.7","Voice calls over a WAN become choppy when large downloads start. Which feature BEST protects the calls?",
 "QoS that prioritises voice traffic in a queue",["A larger MTU on the WAN link|It does not prioritise packets.","Disabling spanning tree|It does not affect WAN congestion.","Adding more VLANs|VLANs do not prioritise traffic."],
 "QoS queues give voice packets priority over bulk data.")
S(N,"5.3","An administrator wants remote management of a switch to be encrypted. Which setup is correct?",
 "Enable SSH version 2 and disable Telnet on the vty lines",["Keep Telnet and add a longer password|Telnet still sends text in clear.","Use HTTP for the management page|HTTP is not encrypted.","Enable SNMPv1 with a community string|SNMPv1 is not encrypted."],
 "SSH encrypts management sessions; Telnet does not.")
S(N,"5.6","An ACL must stop host 10.1.1.5 from reaching a web server but allow everyone else. Which approach is correct?",
 "Deny that host first, then permit any",["Permit any first, then deny the host|The first match is permit, so the deny is never reached.","Deny any as the only line|This blocks everyone.","Permit the host only|This allows the wrong host."],
 "ACL lines are processed in order, and the first match wins.")
S(N,"5.7","An attacker connects a rogue DHCP server to an access port. Which switch feature BEST prevents it from handing out leases?",
 "DHCP snooping with trusted server ports",["Port security with a sticky MAC|It limits addresses but not DHCP offers.","BPDU guard|It protects spanning tree.","Storm control|It limits floods."],
 "DHCP snooping blocks offers from untrusted ports.")
S(N,"5.7","A switch port should accept a single known workstation and shut down if another MAC address appears. Which feature does this?",
 "Port security in shutdown mode",["VLAN trunking protocol|It manages VLAN databases.","Root guard|It protects the root bridge.","CDP filtering|It filters neighbour discovery."],
 "Port security limits learned MAC addresses and reacts to violations.")
S(N,"5.8","A company wants central authentication and per-command authorisation for network admins. Which protocol suits BEST?",
 "TACACS+",["SNMPv2c|It is for monitoring.","TFTP|It transfers files.","NTP|It synchronises time."],
 "TACACS+ separates authentication, authorisation and accounting and supports per-command control.")
S(N,"5.9","A small office wants the strongest practical Wi-Fi protection for staff devices. Which option should it choose?",
 "WPA3 with a strong passphrase or 802.1X",["WEP with a long key|WEP is broken.","An open network with a captive page|Traffic is not encrypted.","WPA with TKIP|TKIP is deprecated."],
 "WPA3 gives modern encryption and stronger handshake protection.")
S(U,"6.4","A script requests a resource and receives HTTP status 404. What does this mean?",
 "The requested resource was not found",["The request succeeded|That is 200.","The server needs authentication|That is 401.","The server had an internal error|That is 500."],
 "404 means the URL does not exist on the server.")
S(U,"6.6","A script reads a device record from a controller. Which snippet is valid JSON for a device named R1 with ports 1 and 2?",
 "{\"name\": \"R1\", \"ports\": [1, 2]}",["{name: R1, ports: [1, 2]}|Keys and strings need quotes.","{'name': 'R1', 'ports': (1, 2)}|JSON does not use single quotes or tuples.","<name>R1</name>|That is XML."],
 "JSON uses double-quoted keys, strings and square-bracket arrays.")
S(U,"6.2","A company moves from configuring each switch separately at the command line to defining policy once in a controller. Which benefit is MOST direct?",
 "Consistent configuration applied centrally",["Faster physical cabling|Cabling is unchanged.","No need for any network design|Design is still needed.","Higher wireless signal strength|Signal strength is a radio matter."],
 "Controllers push the same intent to many devices.")
