"""CCNA round 9: exhibits and troubleshooting on low-coverage objectives. Original. Wrong options are 'text|reason'."""
from qlib import Q,M
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
def X(dom,obj,q,cs,w,why):
    M(dom,obj,q,cs,[tuple(t.split("|",1)) for t in w],why)
F="Fundamentals";A="Access";C="Connectivity";V="Services";N="Net-Security";U="Automation"
S(N,"5.5","Two sites use an IPsec site-to-site VPN and the tunnel will not come up. The IKE phase 1 output is below. What is the MOST likely cause?\n```\nR1# show crypto isakmp sa\nIPv4 Crypto ISAKMP SA\ndst           src           state     conn-id\n203.0.113.2   198.51.100.1  MM_NO_STATE  0\nR1# debug crypto isakmp\nISAKMP: no offers accepted\nISAKMP: policy mismatch\n```",
 "The IKE policies on the two routers do not match",["The default route is missing on a host|It does not appear in the IKE output.","The OSPF area is wrong|OSPF is not involved.","The DHCP pool is exhausted|It is not involved."],
 "No offers accepted and policy mismatch indicate different IKE proposal parameters.")
S(N,"5.5","A company needs remote users to connect securely from untrusted networks with minimal client setup, using a browser. Which VPN type is MOST suitable?",
 "An SSL/TLS VPN",["A site-to-site IPsec VPN|It connects networks.","A GRE tunnel without encryption|It is not secure.","A hub in the data centre|It does not provide a VPN."],
 "SSL VPNs use a browser or light client over TLS.")
S(N,"5.5","Which statement about IPsec is correct?",
 "ESP provides confidentiality and integrity for the encapsulated data",["AH provides encryption of the payload|AH does not encrypt.","IPsec works only at the application layer|It works at the network layer.","IPsec cannot protect site-to-site traffic|It can."],
 "ESP encrypts and authenticates; AH only authenticates.")
S(V,"4.7","A voice call sounds choppy when users transfer large files. The policy map below is applied outbound on the WAN interface. What does it do?\n```\nclass-map VOICE\n match dscp ef\npolicy-map WAN\n class VOICE\n  priority percent 20\n class class-default\n  fair-queue\n```",
 "It gives EF voice priority up to 20 percent",["It blocks voice traffic|There is no drop action.","It marks all traffic as EF|It only matches EF.","It limits data to 20 percent|The priority applies to voice."],
 "Priority queuing reserves low-latency treatment for matching traffic.")
S(V,"4.7","Which QoS marking is commonly used for voice traffic in the IP header?",
 "DSCP EF (Expedited Forwarding)",["DSCP CS0|It is best effort.","VLAN ID 1|It is not a QoS marking.","TTL 255|It is not QoS."],
 "EF is used for low-latency traffic such as voice.")
S(V,"4.7","A router drops packets when its queue is full, treating all traffic the same. Which technique would BEST let it prioritise important traffic during congestion?",
 "Queuing with classification such as CBWFQ or LLQ",["A larger MTU on all interfaces|It does not prioritise traffic.","Turning off the interface|It removes service.","A longer cable|It does not affect queues."],
 "Classified queues give important traffic preference.")
S(A,"2.8","An administrator needs to configure a wireless LAN controller from a remote office and wants an encrypted, authenticated management session. Which option is BEST?",
 "HTTPS or SSH to the controller from a management network",["HTTP from the guest network|It is unencrypted and exposed.","Telnet from anywhere|It is unencrypted.","SNMPv1 read-write from the internet|It is insecure."],
 "Use secure management protocols from a controlled network.")
S(A,"2.3","A switch port shows this CDP output. What can the engineer learn from it?\n```\nSW1# show cdp neighbors\nDevice ID  Local Intrfce  Holdtme  Capability  Platform  Port ID\nR2         Gig 0/1        140       R S I      ISR4331   Gig 0/0/0\n```",
 "R2 is a router connected to Gig 0/1 on its port Gig 0/0/0",["R2 is a wireless client on Gig 0/1|The capability shows router.","R2 is a DHCP server only|CDP does not show that.","R2 is a host with no Layer 3 features|It is a router."],
 "CDP shows neighbour device, local and remote ports and capabilities.")
S(A,"2.3","An engineer wants to discover neighbours on a network that includes non-Cisco devices. Which protocol is BEST?",
 "LLDP",["CDP|It is Cisco proprietary.","VTP|It propagates VLANs.","HSRP|It provides gateway redundancy."],
 "LLDP is the vendor-neutral discovery protocol.")
S(U,"6.7","An engineer reads this JSON. Which Python expression returns the second VLAN name?\n```\n{\"vlans\": [{\"id\": 10, \"name\": \"USERS\"}, {\"id\": 20, \"name\": \"VOICE\"}]}\n```",
 "data[\"vlans\"][1][\"name\"]",["data[\"vlans\"][2][\"name\"]|Indexing starts at zero.","data[\"name\"][1]|The nesting is wrong.","data.vlans[1].name|Dictionaries do not use attribute access."],
 "Lists are zero-indexed; the second item is index 1.")
S(U,"6.7","A script sends this request and gets a 400 response. What does that MOST likely mean?\n```\nPOST /api/vlans\n{\"id\": \"ten\", \"name\": \"USERS\"}\n```",
 "The body is invalid, as the id must be a number",["The server is currently down for maintenance|That would give a 5xx code.","The access token has expired|That would give a 401 code.","The URL path does not exist on the server|That would give a 404 code."],
 "400 Bad Request means the server rejected malformed input.")
S(F,"1.3","A technician connects a Cat 6 cable between a switch and a PC and the link light is off. A cable tester shows pair 3 and 6 are swapped with pair 1 and 2 on one end. Which cable type was made?",
 "A crossover cable",["A rollover cable|It is for console connections.","A straight-through cable|The pairs are not mapped the same.","A fibre patch cord|It is not copper."],
 "Swapping transmit and receive pairs makes a crossover cable.")
S(F,"1.3","Which interface error counter MOST directly suggests a faulty cable or electrical interference?",
 "CRC errors",["Giants only|They suggest MTU issues.","Output drops only|They suggest congestion.","Collisions on a full-duplex link only|They indicate a mismatch."],
 "CRC errors indicate frames corrupted on the wire.")
S(F,"1.13","A switch shows a MAC address flapping between two ports. What does this MOST likely indicate?",
 "A Layer 2 loop or a duplicate MAC address",["A DHCP lease expiry|It does not cause flapping.","A normal routing update|It is not Layer 2.","An NTP synchronisation|It is unrelated."],
 "MAC flapping often signals a loop in the topology.")
S(F,"1.13","A frame with a broadcast destination MAC address arrives on a VLAN 10 port. Where does the switch send it?",
 "Out all VLAN 10 ports except the source",["Only to the router|It floods the VLAN.","To all VLANs|Broadcast stays in its VLAN.","Nowhere, it drops it|Broadcast is forwarded."],
 "Broadcasts are flooded within the VLAN.")
S(F,"1.12","A company wants to move servers from physical machines to virtual machines to reduce hardware. Which resource is shared by VMs on the same host?",
 "The host's CPU, memory and physical NICs through the hypervisor",["The guest operating system kernel of each VM|Each VM has its own.","The IP address of every VM|Each VM has its own.","The VLAN names only|VMs share hardware, not names."],
 "Hypervisors allocate physical resources to VMs.")
S(A,"2.7","A lightweight access point cannot reach its controller across a Layer 3 network. Which service commonly helps the AP discover the controller address?",
 "DHCP option 43 or a DNS entry",["NTP option 12|It is not for controllers.","ARP broadcast only|It is local to the segment.","CDP on the client|It is not discovery for APs."],
 "DHCP option 43 or DNS lets APs find controllers across subnets.")
S(V,"4.6","A host sends a DHCP Discover but no offer returns. The server is on another subnet and the gateway lacks a helper address. What should be configured?",
 "ip helper-address on the gateway",["ip nat inside|It is a NAT command.","switchport mode trunk|It is a trunk command.","spanning-tree portfast|It speeds port transitions."],
 "A relay forwards DHCP broadcasts to a remote server.")
S(U,"6.3","A network operator changes a policy once in a controller and sees it applied on many switches. Which benefit of SDN is this?",
 "Centralised control and automation",["Higher cable speed|It does not change cable speed.","Removal of all network devices|Devices remain.","Free licensing|It does not follow."],
 "A central controller applies policy across devices.")
S(F,"1.9","Which IPv6 address would a router use as the destination to reach all routers on the local link?",
 "FF02::2",["FE80::1|It is a single link-local address.","2001:db8::1|It is a global unicast address.","::1|It is loopback."],
 "FF02::2 is the all-routers link-local multicast.")
S(F,"1.7","A company needs addresses for a lab that never connects to the internet and wants the largest private range. Which should it choose?",
 "10.0.0.0/8",["172.16.0.0/12|It is smaller.","192.168.0.0/16|It is smaller.","169.254.0.0/16|It is link-local."],
 "10.0.0.0/8 is the largest private IPv4 block.")
S(C,"3.1","A router has a route with the code B. Which routing source does it represent?\n```\nR1# show ip route\nB 10.8.0.0/16 [20/0] via 172.16.1.2\n```",
 "BGP",["OSPF|OSPF uses O.","RIP|RIP uses R.","Static|Static uses S."],
 "The B code is for BGP and 20 is the eBGP distance.")
S(N,"5.2","A company has policies, training and a process to respond to incidents. These elements together make up which of the following?",
 "Security programme",["Spanning tree|It prevents loops.","VLAN trunk|It carries VLANs.","DHCP scope|It assigns addresses."],
 "A security programme combines policy, awareness and response.")
X(N,"5.5","Which TWO are benefits of using a VPN for remote access? Select TWO.",
 ["Encrypted traffic across untrusted networks","User authentication before access"],["Faster internet speed always|It may add overhead.","Removal of the need for passwords|Authentication is still needed.","Automatic backups of every file|It is not a VPN function."],
 "VPNs protect data in transit and authenticate users.")
X(V,"4.7","Which TWO are valid QoS tools to manage congestion? Select TWO.",
 ["Queuing","Policing or shaping"],["Spanning tree|It prevents loops.","NAT|It translates addresses.","DHCP snooping|It protects DHCP."],
 "Queuing and policing or shaping control traffic during congestion.")
