"""CCNA scenario and exhibit questions. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
F="Fundamentals";A="Access";C="Connectivity";V="Services";N="Net-Security";U="Automation"
S(C,"3.1","R1 has the routes below and receives a packet for 10.1.1.130. Which next hop is used?\n```\nR1# show ip route\nO  10.1.1.0/24   [110/20] via 192.168.1.2\nS  10.1.1.128/25 [1/0]    via 192.168.1.3\nS* 0.0.0.0/0     [1/0]    via 192.168.1.4\n```",
 "192.168.1.3, because /25 is the longest matching prefix",["192.168.1.2, because OSPF has the best metric|Prefix length is compared before AD or metric.","192.168.1.4, because the default route matches everything|The default route is used only when nothing more specific matches.","The packet is dropped because routes conflict|Routers choose the longest match; there is no conflict."],
 "Routers select the most specific (longest prefix) route first.")
S(F,"1.6","A host is configured as shown and cannot reach 192.168.20.5. What is the likely cause?\n```\nIP:      192.168.10.77\nMask:    255.255.255.192\nGateway: 192.168.10.1\n```",
 "The gateway is not in the host's subnet 192.168.10.64/26",["The mask is a valid /24 for this network|The mask is /26, not /24.","The host IP is a broadcast address|.77 is a valid host in the /26.","The destination must use the same last octet|Octet matching is irrelevant."],
 "With a /26 mask, 192.168.10.77 is in the .64 to .127 range, and .1 is on a different subnet.")
S(A,"2.1","SW1 shows the trunk output below. PCs in VLAN 30 cannot reach VLAN 30 on SW2. What is the cause?\n```\nSW1# show interfaces trunk\nPort   Mode  Status    Native vlan\nGi0/1  on    trunking  1\nPort   Vlans allowed on trunk\nGi0/1  10,20\n```",
 "VLAN 30 is not in the allowed VLAN list on the trunk",["The trunk is down|The status is trunking.","The native VLAN must be 30|Native VLAN is separate from carried VLANs.","DTP has disabled VLAN 30 on the switch|Allowed VLANs are set manually in the list."],
 "Only VLANs 10 and 20 are permitted, so VLAN 30 traffic is not carried.")
S(A,"2.5","Which switch is root, based on the output?\n```\nSW-A  Root ID Priority 24577  Address 0011.1111.1111   This bridge is the root\nSW-B  Root ID Priority 24577  Address 0011.1111.1111   Bridge ID Priority 32769 Address 0022.2222.2222\n```",
 "SW-A, which shows that it is the root",["SW-B, because its bridge priority is higher|A higher number is worse for election.","Neither, because priorities differ|SW-A reports the same root ID that SW-B sees.","SW-B, because it has the larger MAC address|A larger MAC loses ties."],
 "Both switches list the same Root ID, and SW-A states it is the root.")
S(C,"3.4","An OSPF neighbour is stuck. Which reason fits this output best?\n```\nR1# show ip ospf neighbor\nNeighbor ID  Pri  State        Dead Time  Address       Interface\n2.2.2.2      1    EXSTART/-    00:00:33   10.0.0.2      Gi0/0\n```",
 "An MTU mismatch between the two interfaces",["A wrong router ID on R1|Router IDs do not cause ExStart to stall.","A mismatched hello timer|Hello mismatch prevents reaching Init.","A missing default route|The default route does not affect adjacency."],
 "A neighbour stuck in ExStart or Exchange often indicates an MTU mismatch.")
S(V,"4.1","Inside hosts cannot reach the internet through PAT. Which command is missing?\n```\nR1(config)# access-list 1 permit 10.0.0.0 0.0.0.255\nR1(config)# ip nat inside source list 1 interface Gi0/1 overload\nR1(config)# interface Gi0/0\nR1(config-if)# ip address 10.0.0.1 255.255.255.0\n```",
 "ip nat inside on Gi0/0 and ip nat outside on Gi0/1",["ip nat pool on Gi0/0|The statement uses an interface, so no pool is needed.","ip helper-address on Gi0/1|This forwards DHCP broadcasts.","switchport mode access on Gi0/0|These are routed interfaces."],
 "NAT needs interfaces marked inside and outside to translate traffic between them.")
S(V,"4.3","A client on VLAN 20 does not get an address. The DHCP server is on another subnet. Which configuration fixes this?\n```\nR1(config)# interface Gi0/0.20\nR1(config-subif)# encapsulation dot1Q 20\nR1(config-subif)# ip address 10.20.0.1 255.255.255.0\n```",
 "ip helper-address pointing to the DHCP server",["ip nat inside on the sub-interface of the router|NAT does not forward DHCP requests.","no shutdown on the server interface|The server is not the problem.","spanning-tree portfast on the router interface|Portfast applies to switch access ports."],
 "DHCP discovery is a broadcast, so a relay agent must forward it to the remote server.")
S(N,"5.6","The ACL below is applied inbound on the interface facing the Internet. Which traffic is permitted?\n```\naccess-list 110 deny   tcp any 10.0.0.0 0.255.255.255 eq 23\naccess-list 110 permit tcp any host 10.0.0.10 eq 443\naccess-list 110 deny   ip any any\n```",
 "HTTPS to 10.0.0.10 only",["Telnet to any internal host|Telnet is explicitly denied.","All traffic to 10.0.0.10|Only TCP 443 is permitted.","DNS replies from the Internet|The implicit and explicit denies drop them."],
 "Only the permit line for TCP 443 to host 10.0.0.10 allows traffic.")
S(N,"5.7","A port-security violation is shown. Which statement is true?\n```\nSW1# show port-security interface Fa0/2\nPort Security: Enabled  Port Status: Secure-shutdown\nMaximum MAC Addresses: 1  Violation Mode: Shutdown\n```",
 "A second MAC address appeared and the port is err-disabled until recovered",["The port is working and forwarding frames|Secure-shutdown means it is down.","The violation mode is restrict, so only frames are dropped|The mode shown is Shutdown.","Port security is disabled on this port|It is enabled."],
 "In shutdown mode the port is put into err-disabled state when the maximum is exceeded.")
S(C,"3.5","Which router is the active HSRP gateway for VLAN 10?\n```\nR1# show standby brief\nInterface  Grp  Pri  P  State    Active   Standby   Virtual IP\nGi0/0.10   10   110  P  Active   local    10.0.10.3 10.0.10.254\n```",
 "R1, which reports the Active state with priority 110",["R2 at 10.0.10.3|That address is the Standby router.","The virtual IP 10.0.10.254 device|It is a shared address, not a device.","Neither, because preempt is enabled|Preempt does not remove the active role."],
 "The State column on R1 shows Active.")
S(A,"2.6","A new access point cannot join the controller. Which setting must match for the AP to find the WLC?\n```\nAP is on VLAN 40, DHCP gave 10.40.0.55\nOption 43 not configured\nDNS name CISCO-CAPWAP-CONTROLLER not resolvable\n```",
 "A controller discovery method such as DHCP option 43",["The AP's 5 GHz channel width setting|Channel width affects clients, not discovery.","The SSID broadcast password string|SSIDs do not affect AP-to-WLC discovery.","The STP priority of the access switch|STP is not the cause."],
 "APs discover WLCs through DHCP option 43, DNS or a configured address.")
S(C,"3.2","R1 receives a packet to 172.16.5.9. Which interface forwards it?\n```\nR1# show ip route\nO 172.16.0.0/16   [110/30] via 10.0.0.2, Gi0/1\nR 172.16.5.0/24   [120/2]  via 10.0.1.2, Gi0/2\n```",
 "Gi0/2, using the longer /24 prefix",["Gi0/1, since OSPF has lower AD than RIP|AD only breaks ties on the same prefix.","Both, using ECMP|The prefixes differ, so only one matches best.","Neither, because there is no default route|A matching route exists."],
 "Longest-prefix match is checked before administrative distance.")
S(F,"1.4","The output below shows an interface problem. What does it indicate?\n```\nGigabitEthernet0/1 is up, line protocol is up\n  Full-duplex, 1000Mb/s\n  5 minute input rate 1000 bits/sec\n  18453 input errors, 18102 CRC, 351 runts\n```",
 "A physical layer issue such as a bad cable or a duplex mismatch",["A routing protocol misconfiguration|Errors here are frame-level.","An ACL dropping the traffic|ACL drops are not counted as CRC errors.","A VLAN mismatch on the trunk|VLAN mismatch does not cause CRC errors."],
 "High CRC errors point to Layer 1 trouble.")
S(V,"4.2","A router shows the NTP state below. Why is the time source not trusted?\n```\nR1# show ntp status\nClock is unsynchronized, stratum 16\n```",
 "R1 has not synchronised with a valid time server",["R1 is the primary NTP server|A master would not be at stratum 16.","R1 uses a stratum 1 server|It would then show stratum 2.","NTP is blocked by an ACL on R1's console|A console line ACL does not affect NTP."],
 "Stratum 16 means unsynchronised.")
S(U,"6.5","A script receives the following reply. Which statement is true?\n```\nHTTP/1.1 404 Not Found\n{\"error\": \"resource does not exist\"}\n```",
 "The requested URI was not found on the server",["The request succeeded and created a resource|Success would be 2xx.","Authentication failed|That is 401.","The server crashed|That would be 5xx."],
 "404 means the resource is not found.")
S(U,"6.7","What does this JSON represent?\n```\n{\"interface\": \"Gi0/1\", \"ip\": \"10.1.1.1\", \"vlans\": [10, 20]}\n```",
 "An object with two strings and an array of numbers",["An array of three objects|It is one object.","A list of key-value pairs with no types|It has strings and an array.","Invalid JSON because of the brackets|Square brackets are valid for arrays."],
 "Curly braces form an object, and square brackets form an array.")
S(U,"6.2","An engineer manages hundreds of switches. Configurations drift as people make manual changes. Which approach helps most?",
 "Use a configuration management tool with templates and compliance checks",["Allow each admin to change devices directly|This causes more drift.","Disable SSH to prevent changes|This removes management access.","Print configurations monthly|Printouts do not enforce state."],
 "Automation with a source of truth enforces consistent configuration.")
S(F,"1.1","A company with a main office and three branches needs to connect them over the internet and keep traffic private at a low cost. Which WAN option fits?",
 "A site-to-site IPsec VPN over the internet",["A leased line from each branch to every other branch|This is expensive and does not scale.","A single flat Layer 2 network across the internet|This is not practical or secure.","Wireless LAN controllers at each branch only|These manage Wi-Fi, not WAN links."],
 "Internet VPNs provide encrypted site connectivity at lower cost than dedicated circuits.")
S(F,"1.2","A user complains that an application is slow only during video calls. Voice and video packets are dropped when the WAN is busy. Which feature should be configured?",
 "QoS with priority queuing for real-time traffic",["A larger MAC address table|This does not affect WAN congestion.","Port security on access ports|This limits MAC addresses.","DTP on the trunk|This negotiates trunking."],
 "QoS prioritises latency-sensitive traffic over bulk data.")
S(F,"1.8","A host with the IPv6 address below needs to reach other subnets. What is its address type?\n```\n2001:db8:acad:10::5/64\n```",
 "A global unicast address",["A link-local address|Link-local starts with fe80.","A unique local address|ULA starts with fc00::/7.","A multicast address|Multicast starts with ff."],
 "2001:db8 is within the global unicast space (here a documentation prefix).")
S(A,"2.4","Two switches are connected by two cables, but only one carries traffic and speed is low. Which feature uses both links and avoids loops?",
 "EtherChannel using LACP",["A second spanning tree instance on the same link|STP blocks one of the links.","HSRP between the switches|HSRP is for gateway redundancy.","Port security on both ports|This limits MACs."],
 "EtherChannel bundles links into a logical one, increasing bandwidth.")
S(C,"3.3","A branch router needs a backup route that is used only if the primary static route fails. Which command achieves this?",
 "A floating static route with a higher administrative distance",["A static route with a lower administrative distance|This would override the primary.","A default route with metric zero on both links|Both would be used.","A connected route with a longer prefix|This would not act as a backup."],
 "A floating static has a higher AD and activates only if the primary disappears.")
S(V,"4.9","An administrator wants to upgrade IOS on a switch using a secure file transfer. Which method is best?",
 "Copy the image over SCP or SFTP and verify its hash",["Transfer it using TFTP with no verification|TFTP has no authentication or encryption.","Use Telnet to copy the file|Telnet is not for file transfer and is clear text.","Download from any website without checking|Unverified images are unsafe."],
 "Secure transfer with hash verification protects image integrity.")
S(N,"5.5","A remote worker needs encrypted access to internal applications from a laptop at home. Which technology is most suitable?",
 "A remote access VPN client",["A site-to-site VPN between two routers|This connects networks, not an individual user.","An ACL on the home router|This cannot encrypt traffic.","Port security on the office switch|This is not related to remote access."],
 "Remote access VPNs encrypt traffic between a user device and the corporate network.")
S(N,"5.3","A policy requires a password of at least 12 characters and a code from a phone app. Which two elements does this combine?",
 "Something you know and something you have",["Two passwords|Two knowledge factors are not MFA.","A fingerprint and a PIN|A fingerprint is something you are.","A smart card and a token|These are two possession factors."],
 "Password plus phone app code is knowledge and possession.")
