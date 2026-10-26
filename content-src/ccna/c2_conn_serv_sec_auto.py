from qlib import Q
C="Connectivity";S="Services";N="Net-Security";A="Automation"
# ===== 3.1 Routing table =====
Q(C,"3.1","In a Cisco routing table, which code represents a route learned through OSPF?",
 "O",[("C","This is directly connected."),("S","This is static."),("D","This is EIGRP.")],
 "O marks OSPF-learned routes; C is connected, L is local, S is static, D is EIGRP.")
Q(C,"3.1","What is the default administrative distance of a static route?",
 "1",[("0","This is a connected interface."),("90","This is internal EIGRP."),("110","This is OSPF.")],
 "Lower administrative distance is preferred; static routes default to 1.")
Q(C,"3.1","What is the default administrative distance of OSPF?",
 "110",[("90","This is internal EIGRP."),("120","This is RIP."),("1","This is static.")],
 "OSPF uses AD 110 by default.")
Q(C,"3.1","A router learns the same prefix from RIP and from EIGRP (internal). With default settings, which is installed?",
 "The EIGRP route",[("The RIP route","RIP has AD 120, which is higher."),("Both, load shared","Different sources are not shared."),("Neither","One is chosen.")],
 "Internal EIGRP (AD 90) beats RIP (AD 120).")
Q(C,"3.1","A router has two routes to 10.1.1.0/24: one learned via OSPF and one static route with default AD. Which is installed?",
 "The static route",[("The OSPF route","OSPF has a higher AD."),("Both are used equally","Different AD values are not load shared."),("Neither route","One route is chosen.")],
 "The route with the lowest administrative distance wins.")
Q(C,"3.1","Which command displays the routing table on a Cisco router?",
 "show ip route",[("show running-config","This shows configuration."),("show ip interface brief","This shows interface addresses."),("show arp","This shows ARP entries.")],
 "show ip route lists known routes and their sources.")
Q(C,"3.1","In the routing table entry 'O 10.2.0.0/16 [110/20] via 10.1.1.2', what does 20 represent?",
 "The OSPF metric (cost)",[("The administrative distance","That is 110."),("The hop count","OSPF does not use hop count."),("The VLAN ID","This is not shown.")],
 "The format is [AD/metric].")
Q(C,"3.1","What is a gateway of last resort?",
 "The default route used when no more specific route matches",[("The first hop in the routing table","This is not the definition."),("A route to the router's own loopback","This is not the definition."),("A route that is administratively down","This is not the definition.")],
 "It is shown as 0.0.0.0/0 and handles unknown destinations.")
# ===== 3.2 Forwarding decision =====
Q(C,"3.2","Which rule does a router apply first when selecting among multiple matching routes?",
 "Longest prefix match",[("Lowest AD first across different prefixes","AD compares the same prefix."),("Highest metric","The lowest metric wins within a protocol."),("Alphabetical order","This is not used.")],
 "A /28 match beats a /24 match for the same destination.")
Q(C,"3.2","A router has routes to 192.168.1.0/24 via R2 and 192.168.1.128/25 via R3. Where does it send a packet for 192.168.1.200?",
 "R3",[("R2","The /25 is more specific."),("Both R2 and R3","Only the best match is used."),("It drops the packet","A matching route exists.")],
 "192.168.1.200 falls in the /25 range and the longest match wins.")
Q(C,"3.2","Which three criteria determine route selection in order of precedence?",
 "Prefix length, administrative distance, then metric",[("Metric, AD, then prefix length","Prefix length comes first."),("AD, prefix length, then metric","Prefix length comes first."),("Metric, prefix length, then AD","Prefix length comes first.")],
 "Longest match first, then AD between sources, then metric.")
Q(C,"3.2","What happens if a router has no matching route and no default route?",
 "It drops the packet and sends ICMP unreachable",[("It forwards it out all interfaces","Routers do not flood."),("It stores it indefinitely","Packets are not stored indefinitely."),("It converts it to a broadcast","This is not the behaviour.")],
 "Without a route the packet is discarded.")
# ===== 3.3 Static routing =====
Q(C,"3.3","Which command configures a default route out via next hop 192.0.2.1?",
 "ip route 0.0.0.0 0.0.0.0 192.0.2.1",[("ip default 192.0.2.1","This is not valid."),("route default 192.0.2.1","This is not IOS syntax."),("ip route 192.0.2.1 0.0.0.0 0.0.0.0","The arguments are in the wrong order.")],
 "A default route uses a 0.0.0.0 network and mask.")
Q(C,"3.3","Which command configures a static route to 10.2.0.0/16 via 10.1.1.2?",
 "ip route 10.2.0.0 255.255.0.0 10.1.1.2",[("ip route 10.2.0.0 0.0.255.255 10.1.1.2","This uses a wildcard mask."),("route 10.2.0.0/16 10.1.1.2","This is not IOS syntax."),("ip route 10.1.1.2 10.2.0.0 255.255.0.0","The arguments are in the wrong order.")],
 "The syntax is network, mask, next hop or interface.")
Q(C,"3.3","What is a floating static route?",
 "A backup static route with a higher administrative distance",[("A route that moves between interfaces","This is not the definition."),("A route learned by OSPF","This is dynamic."),("A route with AD 0","AD 0 is connected.")],
 "It becomes active only when the primary route disappears.")
Q(C,"3.3","Which command configures an IPv6 default route using next hop 2001:db8::1?",
 "ipv6 route ::/0 2001:db8::1",[("ip route ::/0 2001:db8::1","This is the IPv4 command."),("ipv6 default 2001:db8::1","This is not valid."),("route ipv6 default 2001:db8::1","This is not valid.")],
 "::/0 is the IPv6 default route.")
Q(C,"3.3","What is the administrative distance of a floating static route configured with 'ip route 0.0.0.0 0.0.0.0 10.0.0.1 200'?",
 "200",[("1","This is the default."),("110","This is OSPF."),("255","This marks unusable routes.")],
 "The final number sets the AD.")
Q(C,"3.3","A static route points to an exit interface that is down. What happens to the route?",
 "It is removed from the routing table",[("It stays and drops packets silently","It is removed."),("It is converted into OSPF","This does not happen."),("It becomes a default route","This does not happen.")],
 "Static routes depend on the interface or next hop being reachable.")
# ===== 3.4 OSPFv2 =====
Q(C,"3.4","Which OSPF packet type forms and maintains neighbour relationships?",
 "Hello",[("LSU","These carry LSAs."),("LSAck","These acknowledge LSAs."),("DBD","These describe the database.")],
 "Hello packets discover neighbours and act as keepalives.")
Q(C,"3.4","What is the default Hello interval for OSPF on broadcast networks?",
 "10 seconds",[("5 seconds","This is not the default."),("30 seconds","This is the default on non-broadcast networks."),("40 seconds","This is the dead interval default.")],
 "The default Hello is 10 seconds with a dead interval of 40 seconds.")
Q(C,"3.4","Which value does OSPF use to select the router ID if no router-id command or loopback is configured?",
 "Highest active interface IP",[("The lowest IP address","The highest is used."),("The MAC address","This is not used."),("The hostname","This is not used.")],
 "Priority is: manual router-id, highest loopback, highest active interface.")
Q(C,"3.4","Which command enables OSPF process 1 on interfaces in 10.1.1.0/24 in area 0?",
 "network 10.1.1.0 0.0.0.255 area 0",[("network 10.1.1.0 255.255.255.0 area 0","OSPF network uses wildcard masks."),("ospf area 0 10.1.1.0/24","This is not valid."),("area 0 network 10.1.1.0","This is not valid.")],
 "Under router ospf 1, network uses a wildcard mask.")
Q(C,"3.4","Which cost formula does OSPF use by default?",
 "Reference bandwidth over link bandwidth",[("Hop count","This is RIP."),("Delay only","This is not the default."),("Interface MTU","This is not used.")],
 "Default reference bandwidth is 100 Mbps.")
Q(C,"3.4","Which election decides the DR and BDR on a multi-access OSPF network?",
 "The highest priority, then highest router ID",[("The lowest priority","The highest wins."),("The lowest router ID","The highest wins."),("The router with most interfaces","This is not used.")],
 "A priority of 0 makes a router ineligible.")
Q(C,"3.4","Which command shows OSPF neighbours and their states?",
 "show ip ospf neighbor",[("show ip route ospf","This shows OSPF routes."),("show ip protocols","This shows protocol parameters."),("show ospf lsa","This is not valid IOS syntax.")],
 "A healthy adjacency shows FULL.")
Q(C,"3.4","Which multicast address do OSPF routers use to send Hello packets?",
 "224.0.0.5",[("224.0.0.6","This is the DR/BDR address."),("224.0.0.9","This is RIPv2."),("224.0.0.10","This is EIGRP.")],
 "OSPF uses 224.0.0.5 for all routers.")
Q(C,"3.4","Two OSPF neighbours stay in the 2-WAY state on an Ethernet segment. What is a normal reason?",
 "Both are DROTHERs, so only the DR and BDR go FULL",[("They have different area IDs","This prevents adjacency."),("The Hello timers are identical","This is normal."),("The links are shut","The link would be down.")],
 "On multi-access links only DR and BDR become FULL with everyone.")
Q(C,"3.4","Which parameter must match for OSPF neighbours to form an adjacency?",
 "Area ID and Hello and dead timers",[("Hostname","This need not match."),("Router ID","This must be unique."),("Interface description","This need not match.")],
 "Area, timers, authentication and subnet must match.")
Q(C,"3.4","How do you make an OSPF interface passive?",
 "passive-interface interface under router ospf",[("shutdown under the interface","This disables the interface."),("no network command","This removes the network."),("ip ospf cost 0","This changes cost.")],
 "A passive interface advertises the network but sends no Hellos.")
# ===== 3.5 FHRP =====
Q(C,"3.5","What is the purpose of a first hop redundancy protocol such as HSRP?",
 "Give hosts a redundant virtual gateway",[("Encrypt routing updates","This is not its purpose."),("Prevent Layer 2 loops","This is STP."),("Assign IP addresses","This is DHCP.")],
 "Hosts use a virtual IP so gateway failure is transparent.")
Q(C,"3.5","Which HSRP state is held by the router currently forwarding traffic for the virtual IP?",
 "Active",[("Standby","This is the backup."),("Listen","This is a monitoring state."),("Init","This is the starting state.")],
 "The active router answers ARP for the virtual IP.")
Q(C,"3.5","Which protocol is an open standard FHRP?",
 "VRRP",[("HSRP","This is Cisco proprietary."),("GLBP","This is Cisco proprietary."),("PAgP","This is link aggregation.")],
 "VRRP is defined in RFC 5798.")
Q(C,"3.5","How do HSRP routers decide which becomes active?",
 "Highest priority, then highest IP",[("Lowest priority","Higher priority wins."),("Newest IOS","Not used."),("Most interfaces","Not used.")],
 "Default priority is 100; preemption can be enabled.")
Q(C,"3.5","Which protocol load balances across multiple gateways with multiple active forwarders?",
 "GLBP",[("HSRP","Only one router forwards."),("VRRP","Only one router forwards."),("LLDP","This is discovery.")],
 "GLBP shares traffic using different virtual MACs.")
# ===== 4.1 NAT =====
Q(S,"4.1","Which NAT type translates many inside private addresses to a single public address using port numbers?",
 "PAT (overload)",[("Static NAT","This is one-to-one."),("Dynamic NAT with a pool only","This uses multiple public addresses."),("NAT64","This translates IPv6 to IPv4.")],
 "Port Address Translation conserves public addresses.")
Q(S,"4.1","Which command marks an interface as the inside interface for NAT?",
 "ip nat inside",[("nat inside enable","This is not valid."),("ip nat outside","This is the opposite."),("nat interface inside","This is not valid.")],
 "Both inside and outside interfaces must be defined.")
Q(S,"4.1","Which command configures PAT using the outside interface address?",
 "ip nat inside source list 1 interface g0/1 overload",[("ip nat inside source static 10.0.0.1 203.0.113.1","This is static NAT."),("ip nat pool PAT overload","This is not a complete valid command."),("nat overload enable","This is not valid.")],
 "The overload keyword enables port translation.")
Q(S,"4.1","In NAT terminology, what is the inside global address?",
 "The public address representing an inside host",[("The private address of an inside host","This is inside local."),("The address of an outside host as seen inside","This is outside local."),("The address of an outside host as seen outside","This is outside global.")],
 "Inside global is the translated, routable address.")
Q(S,"4.1","Which command displays current NAT translations?",
 "show ip nat translations",[("show ip nat route","This is not valid."),("show nat table","This is not valid IOS."),("show ip route nat","This is not valid.")],
 "It lists inside local, inside global and port information.")
# ===== 4.2 NTP =====
Q(S,"4.2","Which command configures a Cisco router as an NTP client of server 192.0.2.10?",
 "ntp server 192.0.2.10",[("ntp master 192.0.2.10","This makes the router a source."),("clock set 192.0.2.10","This sets the clock manually."),("time server 192.0.2.10","This is not valid.")],
 "ntp server points the device at its time source.")
Q(S,"4.2","Which command makes a router an authoritative NTP source with stratum 3?",
 "ntp master 3",[("ntp server 3","This points to a server."),("ntp stratum 3","This is not valid."),("clock source 3","This is not valid.")],
 "ntp master makes the device a master clock.")
Q(S,"4.2","Which command shows the NTP synchronisation status?",
 "show ntp status",[("show clock detail","This shows the time source."),("show ntp config","This is not valid."),("show time","This is not valid.")],
 "show ntp status shows the stratum and reference.")
# ===== 4.3 DHCP and DNS =====
Q(S,"4.3","What is the order of the DHCP messages in a normal lease?",
 "Discover, Offer, Request, Acknowledge",[("Request, Offer, Discover, Acknowledge","The order is wrong."),("Offer, Discover, Acknowledge, Request","The order is wrong."),("Discover, Request, Offer, Acknowledge","The order is wrong.")],
 "DORA: Discover, Offer, Request, Acknowledge.")
Q(S,"4.3","Which DNS record type maps a hostname to an IPv4 address?",
 "A",[("AAAA","This maps to IPv6."),("MX","This identifies mail servers."),("PTR","This maps an address to a name.")],
 "An A record holds an IPv4 address.")
Q(S,"4.3","Which DNS record maps a name to IPv6?",
 "AAAA",[("A","This maps to IPv4."),("CNAME","This is an alias."),("NS","This lists name servers.")],
 "AAAA records hold IPv6 addresses.")
Q(S,"4.3","Which port does a DHCP server listen on?",
 "UDP 67",[("UDP 68","This is the client."),("TCP 67","DHCP uses UDP."),("UDP 53","This is DNS.")],
 "Servers use UDP 67, clients use UDP 68.")
# ===== 4.4 SNMP =====
Q(S,"4.4","Which SNMP version provides authentication and encryption?",
 "SNMPv3",[("SNMPv1","This sends community strings in clear text."),("SNMPv2c","This sends community strings in clear text."),("SNMPv0","This does not exist.")],
 "SNMPv3 supports authPriv security.")
Q(S,"4.4","What is an SNMP trap?",
 "An unsolicited alert from agent to manager",[("A query from manager to agent","This is a get request."),("A configuration command","This is a set request."),("A routing update","This is not SNMP.")],
 "Traps alert the manager of events.")
Q(S,"4.4","Which SNMP component is a database of managed objects identified by OIDs?",
 "MIB",[("NMS","This is the manager."),("Agent","This is the software on the device."),("Trap","This is a notification.")],
 "The Management Information Base defines objects.")
# ===== 4.5 Syslog =====
Q(S,"4.5","Which syslog severity level is the most severe?",
 "0 (Emergency)",[("7 (Debugging)","This is the least severe."),("3 (Error)","This is mid-level."),("5 (Notification)","This is lower severity.")],
 "Level 0 is emergency and 7 is debugging.")
Q(S,"4.5","Which command sends logging messages to a remote syslog server at 192.0.2.50?",
 "logging host 192.0.2.50",[("syslog server 192.0.2.50","This is not valid IOS."),("logging buffered 192.0.2.50","This is for the local buffer."),("log remote 192.0.2.50","This is not valid IOS.")],
 "logging host defines the destination.")
Q(S,"4.5","Which UDP port does syslog use by default?",
 "514",[("161","This is SNMP."),("123","This is NTP."),("69","This is TFTP.")],
 "Syslog uses UDP 514.")
# ===== 4.6 DHCP client and relay =====
Q(S,"4.6","Which command configures DHCP relay on a router interface?",
 "ip helper-address 10.1.1.5",[("ip dhcp relay 10.1.1.5","This is not IOS syntax."),("dhcp server 10.1.1.5","This is not IOS syntax."),("ip address dhcp 10.1.1.5","This sets a client address.")],
 "The helper address forwards broadcast requests to the DHCP server.")
Q(S,"4.6","Which command makes a router interface obtain its IP address by DHCP?",
 "ip address dhcp",[("ip dhcp client","This is not valid."),("dhcp enable","This is not valid."),("ip helper-address","This relays requests.")],
 "The interface acts as a DHCP client.")
# ===== 4.7 QoS =====
Q(S,"4.7","Which QoS marking field is used in the IP header to classify packets?",
 "DSCP",[("CoS","This is in the 802.1Q header."),("TTL","This is a hop limit."),("MSS","This is a TCP option.")],
 "DSCP is carried in the IP ToS/Traffic Class byte.")
Q(S,"4.7","Which PHB is typically used for voice traffic?",
 "EF",[("AF11","This is assured forwarding class 1."),("CS0","This is best effort."),("AF41","This is assured forwarding class 4.")],
 "Expedited Forwarding gives low latency and priority.")
Q(S,"4.7","Which QoS tool drops excess traffic rather than delaying it?",
 "Policing",[("Shaping","This buffers and delays."),("Queuing","This orders packets."),("Marking","This sets values.")],
 "Policers enforce a rate limit by dropping or remarking.")
# ===== 4.8 SSH =====
Q(S,"4.8","Which command generates the keys needed for SSH on a Cisco device?",
 "crypto key generate rsa",[("ssh generate keys","This is not valid IOS."),("ip ssh keygen","This is not valid IOS."),("crypto ssh enable","This is not valid IOS.")],
 "A hostname and domain name are required first.")
Q(S,"4.8","Which command configures vty lines to accept only SSH?",
 "transport input ssh",[("transport output ssh","This is for outgoing sessions."),("login local only","This is not enough."),("ip ssh version 2","This sets the SSH version.")],
 "transport input ssh blocks Telnet on the lines.")
# ===== 4.9 TFTP/FTP =====
Q(S,"4.9","Which protocol is commonly used to copy Cisco IOS images and configurations without authentication?",
 "TFTP",[("SSH","This is a secure shell."),("HTTPS","This is secure web."),("SNMP","This is for management.")],
 "TFTP is simple, unauthenticated and uses UDP 69.")
Q(S,"4.9","Which transport protocol and port does FTP use for control connections?",
 "TCP 21",[("UDP 21","FTP uses TCP."),("TCP 20 only","This is the data port in active mode."),("UDP 69","This is TFTP.")],
 "FTP control uses TCP 21; data uses TCP 20 in active mode.")
# ===== 5.1 Security concepts =====
Q(N,"5.1","Which term describes a weakness in a system that could be exploited?",
 "Vulnerability",[("Threat","This is a potential danger."),("Exploit","This takes advantage of a weakness."),("Mitigation","This reduces risk.")],
 "A vulnerability is a flaw; an exploit takes advantage of it.")
Q(N,"5.1","Which attack floods a switch with fake source MAC addresses to fill its table?",
 "MAC flooding",[("DHCP starvation","This exhausts the DHCP pool."),("ARP spoofing","This forges ARP replies."),("VLAN hopping","This crosses VLANs.")],
 "A full table makes the switch flood frames like a hub.")
Q(N,"5.1","Which attack exhausts a DHCP server's address pool using many spoofed requests?",
 "DHCP starvation",[("MAC flooding","This fills the CAM table."),("DNS poisoning","This falsifies DNS."),("Smurf attack","This amplifies ICMP.")],
 "DHCP snooping limits this attack.")
Q(N,"5.1","Which social engineering technique uses fraudulent email to trick users into revealing credentials?",
 "Phishing",[("Tailgating","This is physical entry."),("Dumpster diving","This searches trash."),("War driving","This searches for Wi-Fi.")],
 "Phishing relies on deception rather than technical exploits.")
# ===== 5.2 Security program =====
Q(N,"5.2","Which element of a security program teaches employees to recognise threats such as phishing?",
 "User awareness and training",[("Physical access control","This restricts entry."),("Disaster recovery","This restores systems."),("Patch management","This updates software.")],
 "Awareness reduces the chance of human error.")
Q(N,"5.2","Which is an example of physical access control?",
 "Badge readers on server room doors",[("Strong passwords","This is logical access."),("ACLs on routers","This is logical access."),("Port security","This is a switch feature.")],
 "Physical controls restrict who can reach equipment.")
# ===== 5.3 Local passwords =====
Q(N,"5.3","Which command stores the privileged EXEC password as a hash?",
 "enable secret",[("enable password","This is clear text unless encrypted."),("line console 0","This enters console line mode."),("login","This requires a password.")],
 "enable secret uses a hashed form.")
Q(N,"5.3","Which command encrypts all clear-text passwords in the configuration with a weak reversible method?",
 "service password-encryption",[("enable secret","This hashes one password."),("login block-for","This limits login attempts."),("aaa new-model","This enables AAA.")],
 "Type 7 encryption is easily reversed.")
Q(N,"5.3","Which line commands require a local username and password on vty lines?",
 "login local",[("login","This uses the line password."),("no login","This disables authentication."),("password local","This is not valid.")],
 "login local checks the local username database.")
# ===== 5.4 Password policies =====
Q(N,"5.4","Which password practice increases resistance to brute-force attacks?",
 "Longer, more complex passwords",[("Short memorable words","These are easy to guess."),("Reusing passwords","This increases risk."),("Sharing passwords","This removes accountability.")],
 "Length and complexity increase search space.")
Q(N,"5.4","Which technology adds a second factor to password login?",
 "Multifactor authentication",[("DHCP snooping","This protects DHCP."),("Port mirroring","This copies traffic."),("NAT","This translates addresses.")],
 "MFA requires something extra such as a token or biometric.")
# ===== 5.5 VPNs =====
Q(N,"5.5","Which VPN type connects an entire branch network to headquarters over the internet?",
 "Site-to-site VPN",[("Remote access VPN","This connects individual users."),("Clientless SSL VPN only","This is browser based for users."),("GRE only","GRE does not encrypt.")],
 "Site-to-site VPNs often use IPsec between gateways.")
Q(N,"5.5","Which IPsec protocol provides both encryption and authentication of packet payloads?",
 "ESP",[("AH","This provides authentication without encryption."),("GRE","This provides encapsulation without security."),("ISAKMP only","This negotiates security associations.")],
 "ESP offers confidentiality, integrity and origin authentication.")
Q(N,"5.5","Which IPsec mode encrypts the entire original IP packet and adds a new IP header?",
 "Tunnel mode",[("Transport mode","This protects only the payload."),("Passive mode","This is not an IPsec mode."),("Aggressive mode","This is an IKE negotiation mode.")],
 "Tunnel mode is used in site-to-site VPNs.")
# ===== 5.6 ACLs =====
Q(N,"5.6","What is always the last implicit rule of an access control list?",
 "Deny any",[("Permit any","This is not implicit."),("Log all","This is not implicit."),("Reset connection","This is not implicit.")],
 "Packets that match no entry are denied.")
Q(N,"5.6","Where should a standard ACL be placed?",
 "As close to the destination as possible",[("As close to the source as possible","This is for extended ACLs."),("On the core switch only","This is not a rule."),("On every interface","This is not a rule.")],
 "Standard ACLs filter only by source address.")
Q(N,"5.6","Where should an extended ACL be placed?",
 "As close to the source as possible",[("As close to the destination as possible","This is for standard ACLs."),("On the DHCP server","This is not a rule."),("Only on the WAN","This is not a rule.")],
 "Extended ACLs match many fields, so filter early.")
Q(N,"5.6","Which ACL entry permits only HTTPS traffic from 10.1.1.0/24 to any destination?",
 "permit tcp 10.1.1.0 0.0.0.255 any eq 443",[("permit tcp 10.1.1.0 255.255.255.0 any eq 443","ACLs use wildcard masks."),("permit udp 10.1.1.0 0.0.0.255 any eq 443","HTTPS uses TCP."),("permit ip 10.1.1.0 0.0.0.255 any eq 80","This is HTTP and IP does not take eq.")],
 "Extended ACLs specify protocol, source, destination and port.")
Q(N,"5.6","Which command applies an ACL named WEB to inbound traffic on an interface?",
 "ip access-group WEB in",[("access-class WEB in","This applies to vty lines."),("ip access-list WEB in","This defines the ACL."),("apply acl WEB in","This is not valid.")],
 "ip access-group binds the ACL to an interface.")
Q(N,"5.6","Which command applies an ACL to restrict vty access?",
 "access-class",[("ip access-group","This applies to interfaces."),("ip helper-address","This relays broadcasts."),("access-list apply","This is not valid.")],
 "access-class works under line vty.")
Q(N,"5.6","What wildcard mask matches only host 10.1.1.5?",
 "0.0.0.0",[("255.255.255.255","This matches any address."),("0.0.0.255","This matches a /24."),("255.0.0.0","This is a subnet mask.")],
 "A zero wildcard requires every bit to match; the host keyword does the same.")
# ===== 5.7 Layer 2 security =====
Q(N,"5.7","Which feature blocks rogue DHCP servers by trusting only specific ports?",
 "DHCP snooping",[("Port security","This limits MAC addresses."),("BPDU Guard","This protects STP."),("Root guard","This protects root placement.")],
 "Untrusted ports cannot send DHCP offers.")
Q(N,"5.7","Which feature validates ARP packets using the DHCP snooping binding table?",
 "Dynamic ARP inspection",[("Port security","This limits MACs."),("PortFast","This speeds forwarding."),("Storm control","This limits traffic types.")],
 "DAI stops ARP spoofing.")
Q(N,"5.7","Which port security violation mode shuts the port down and puts it in err-disabled?",
 "Shutdown",[("Protect","This silently drops."),("Restrict","This drops and logs."),("Shutdown VLAN","This is not a mode.")],
 "Shutdown is the default violation mode.")
Q(N,"5.7","Which command enables sticky learning of MAC addresses on a port?",
 "switchport port-security mac-address sticky",[("switchport port-security learn","This is not valid."),("port-security sticky","This is not valid."),("mac-address sticky enable","This is not valid.")],
 "Sticky MACs are stored in the running configuration.")
# ===== 5.8 AAA =====
Q(N,"5.8","Which AAA function determines what an authenticated user is allowed to do?",
 "Authorization",[("Authentication","This proves identity."),("Accounting","This records activity."),("Accessibility","This is not an AAA function.")],
 "Authorization applies permissions after authentication.")
Q(N,"5.8","Which protocol is commonly used between a network device and an AAA server and separates authentication and authorization?",
 "TACACS+",[("RADIUS","This combines authentication and authorization."),("SNMP","This is for monitoring."),("NTP","This is for time.")],
 "TACACS+ is Cisco-originated and encrypts the full payload.")
Q(N,"5.8","Which protocol encrypts only the password in the access-request packet?",
 "RADIUS",[("TACACS+","This encrypts the whole payload."),("SSH","This encrypts sessions."),("LDAP only","This is a directory protocol.")],
 "RADIUS uses UDP and encrypts only the password field.")
# ===== 5.9 / 5.10 Wireless security =====
Q(N,"5.9","Which wireless security protocol uses SAE to improve protection against offline dictionary attacks?",
 "WPA3",[("WPA2","This uses the 4-way handshake with PSK."),("WEP","This is obsolete."),("WPA","This uses TKIP.")],
 "WPA3-Personal replaces PSK exchange with SAE.")
Q(N,"5.9","Which encryption does WPA2 use?",
 "AES-CCMP",[("RC4 with TKIP only","This is WPA."),("DES","This is obsolete."),("None","WPA2 encrypts traffic.")],
 "WPA2 uses AES in CCMP mode.")
Q(N,"5.9","Which wireless security option is the weakest and should not be used?",
 "WEP",[("WPA3","This is the strongest."),("WPA2-Enterprise","This is strong."),("WPA2-Personal","This is acceptable with strong keys.")],
 "WEP can be cracked in minutes.")
Q(N,"5.10","Which setting is configured for a WLAN using WPA2 Personal?",
 "A pre-shared key",[("A RADIUS server certificate","This is for Enterprise."),("An LDAP bind account","This is not used."),("A SNMP community","This is not used.")],
 "WPA2-PSK uses a shared passphrase.")
# ===== 6.x Automation =====
Q(A,"6.1","Which benefit does network automation provide?",
 "Faster, consistent, less error-prone changes",[("More hands-on CLI work per device","This is the opposite."),("Slower rollout of new changes","This is the opposite."),("Less visibility into device state","This is the opposite.")],
 "Automation reduces repetitive work and mistakes.")
Q(A,"6.2","In a controller-based network, which plane is centralised?",
 "Control plane",[("Data plane","This stays on devices."),("Physical plane","This is not a plane."),("Management VLAN","This is not a plane.")],
 "SDN separates control from data forwarding.")
Q(A,"6.3","Which API type does an SDN controller use to communicate with applications above it?",
 "Northbound API",[("Southbound API","This talks to devices."),("Eastbound API","This is not standard."),("Westbound API","This is not standard.")],
 "Northbound APIs expose controller functions to apps.")
Q(A,"6.3","In an SD-Access fabric, what is the underlay?",
 "The physical network that provides IP connectivity",[("The virtual network of tunnels","This is the overlay."),("The management dashboard","This is not the underlay."),("The wireless controller","This is not the underlay.")],
 "The overlay runs on top of the underlay.")
Q(A,"6.4","Which type of AI uses historical network data to forecast problems such as link failures before they happen?",
 "Predictive AI",[("Generative AI","This creates new content such as text or configs."),("A static ACL","This is a fixed filter, not AI."),("Manual polling","This is not AI.")],
 "Predictive AI and machine learning find patterns in past data to anticipate future events.")
Q(A,"6.4","An operator asks an AI assistant to draft a configuration for a new VLAN. Which category of AI is being used?",
 "Generative AI",[("Predictive AI","This forecasts outcomes from data."),("Rule-based filtering","This is not AI."),("Out-of-band management","This is a management path, not AI.")],
 "Generative AI produces new content, such as text, code or configuration, from a prompt.")
Q(A,"6.4","Why must an engineer review AI-generated network configuration before applying it?",
 "It can look correct but contain errors",[("AI output is always encrypted","This is not true."),("AI cannot read CLI syntax at all","It can, but not perfectly."),("Review is only needed on Fridays","Review is always good practice.")],
 "Generative models can produce plausible but wrong output, so a human must verify changes.")
Q(A,"6.4","How can machine learning help network operations teams?",
 "By spotting unusual traffic and device behaviour",[("By replacing every cable","This is not what ML does."),("By removing the need for IP addresses","This is not what ML does."),("By disabling all alerts","This is not what ML does.")],
 "ML models learn normal behaviour and flag anomalies for investigation.")
Q(A,"6.5","Which HTTP verb is used to retrieve data in a REST API?",
 "GET",[("POST","This creates."),("PUT","This replaces."),("DELETE","This removes.")],
 "GET reads a resource.")
Q(A,"6.5","Which HTTP verb maps to the Create action in CRUD?",
 "POST",[("GET","This reads."),("PUT","This updates or replaces."),("DELETE","This deletes.")],
 "POST creates new resources.")
Q(A,"6.5","What does HTTP status code 404 mean?",
 "The requested resource was not found",[("The request succeeded","This is 200."),("Authentication is required","This is 401."),("The server had an error","This is 500.")],
 "404 indicates a missing resource.")
Q(A,"6.5","Which HTTP status code indicates success?",
 "200",[("301","This is a redirect."),("403","This is forbidden."),("503","This is service unavailable.")],
 "2xx codes mean success.")
Q(A,"6.6","Which configuration management tool is agentless and uses SSH with YAML playbooks?",
 "Ansible",[("Terraform","This uses HCL files to provision infrastructure."),("Puppet","This is typically agent-based and is not in the v1.1 topics."),("Chef","This is typically agent-based and is not in the v1.1 topics.")],
 "Ansible pushes configuration over SSH without agents, using YAML playbooks.")
Q(A,"6.6","Which tool is commonly used to describe infrastructure as code in declarative configuration files and then plan and apply changes?",
 "Terraform",[("Syslog","This collects log messages."),("NetFlow","This exports traffic data."),("LLDP","This discovers neighbours.")],
 "Terraform compares the desired state in its files with what exists and applies the difference.")
Q(A,"6.6","What is a benefit of managing device configuration with a tool such as Ansible instead of typing commands by hand?",
 "Changes are repeatable across many devices",[("Devices no longer need IP addresses","This is not true."),("Changes become slower","This is the opposite."),("Passwords are no longer needed","This is not true.")],
 "Automation applies the same tested change consistently.")
Q(A,"6.7","Which JSON data type represents an ordered list of values?",
 "Array",[("Object","This holds key-value pairs."),("String","This is text."),("Boolean","This is true or false.")],
 "Arrays use square brackets.")
Q(A,"6.7","In JSON, how are key-value pairs enclosed?",
 "Curly braces",[("Square brackets","This is for arrays."),("Parentheses","This is not used."),("Angle brackets","This is XML.")],
 "Objects use { } with quoted keys.")
Q(A,"6.7","Which data format uses opening and closing tags?",
 "XML",[("JSON","This uses braces and brackets."),("YAML","This uses indentation."),("CSV","This uses delimiters.")],
 "XML is tag-based.")
