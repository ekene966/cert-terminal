"""CCNA round 6: scenarios, exhibits and multi-select. Original. Wrong options are 'text|reason'."""
from qlib import Q,M
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
def X(dom,obj,q,cs,w,why):
    M(dom,obj,q,cs,[tuple(t.split("|",1)) for t in w],why)
F="Fundamentals";A="Access";C="Connectivity";V="Services";N="Net-Security";U="Automation"
# ---- multi-select
X(A,"2.4","An EtherChannel will not form between two switches. Select TWO settings that must be consistent on the member ports.",
 ["Speed and duplex","Allowed VLANs and trunk mode"],["Interface description text|It does not affect bundling.","Hostname of each switch|It does not affect bundling.","Console password|It does not affect bundling."],
 "Member ports must match in speed, duplex and VLAN or trunk settings.")
X(N,"5.6","Which TWO statements about standard and extended ACLs are correct? Select TWO.",
 ["Standard ACLs filter on source address only","Extended ACLs can filter on protocol and ports"],["Standard ACLs can filter on port numbers|They cannot.","ACLs are processed from the bottom up|They are top-down.","An empty ACL line allows all traffic|There is an implicit deny at the end."],
 "Standard ACLs match source only; extended ACLs match protocol and ports.")
X(V,"4.3","Which TWO items does a DHCP server commonly provide to clients? Select TWO.",
 ["An IP address and subnet mask","A default gateway and DNS server addresses"],["A VLAN trunk configuration|It is a switch setting.","A spanning-tree priority|It is a switch setting.","An OSPF area number|It is a routing setting."],
 "DHCP supplies addressing, gateway and DNS information.")
X(C,"3.3","A router must forward traffic to 10.9.0.0/24. Select TWO valid ways to define a static route.",
 ["Specify the next-hop IP address","Specify the exit interface"],["Specify the remote router's hostname|Routes use addresses or interfaces.","Specify the DNS server|It is not a routing parameter.","Specify the VLAN name|It is a switching concept."],
 "Static routes use a next hop or an exit interface.")
X(F,"1.11","Which TWO are benefits of using the 5 GHz band for Wi-Fi compared with 2.4 GHz? Select TWO.",
 ["More non-overlapping channels","Typically less interference from household devices"],["Longer range through walls|2.4 GHz usually penetrates better.","Compatibility with every old device|Older devices may only support 2.4 GHz.","No need for any security settings|Security is still required."],
 "5 GHz offers more channels and often less interference, with shorter range.")
X(N,"5.9","A company is selecting wireless security options. Select TWO that are considered strong today.",
 ["WPA3-Personal","WPA2 with AES (CCMP)"],["WEP|It is broken.","WPA with TKIP|It is deprecated.","An open network with MAC filtering|It is not encryption."],
 "WPA3 and WPA2-AES provide strong encryption.")
X(U,"6.2","Which TWO benefits are associated with controller-based networking? Select TWO.",
 ["Centralised policy and configuration","Programmability through APIs"],["No need for any network devices|Devices are still needed.","Higher cable speeds automatically|It does not change cabling.","Removal of IP addressing|Addressing is still required."],
 "Controllers centralise management and expose APIs.")
X(F,"1.2","Which TWO are characteristics of a three-tier campus architecture? Select TWO.",
 ["Access, distribution and core layers","Distribution layer applies policy and aggregates access switches"],["Only one layer that does all functions|That is collapsed core.","No redundancy between layers|Redundancy is common.","Routers replace all switches|Switches are used."],
 "Three-tier designs separate access, distribution and core roles.")
# ---- scenarios and exhibits
S(F,"1.10","A technician checks a PC and sees the settings below. The PC can reach local servers but not the internet. What is the MOST likely issue?\n```\nC:\\> ipconfig\nIPv4 Address. . . : 192.168.20.45\nSubnet Mask . . . : 255.255.255.0\nDefault Gateway . : 192.168.21.1\n```",
 "The default gateway is on a different subnet",["The subnet mask is too short|A /24 is valid here.","The IPv4 address is a broadcast address|.45 is a host address.","The PC needs an IPv6 address|IPv4 is the problem."],
 "The gateway must be in the same subnet as the host.")
S(A,"2.1","A user plugs a PC into a switch port configured in VLAN 20, but cannot reach resources in VLAN 20 on another switch. A check of the trunk output shows the following. What should be done?\n```\nSW2# show interfaces trunk\nPort   Vlans allowed on trunk\nGi0/1  1,10,30\n```",
 "Add VLAN 20 to the trunk's allowed list",["Remove VLAN 30 from the switch|It is unrelated.","Change the PC's IP address|It is not an addressing issue.","Disable spanning tree|It does not allow VLAN 20."],
 "VLAN 20 is missing from the allowed list on the trunk.")
S(A,"2.5","The output shows two switches. SW2 has the lower bridge priority. An administrator wants SW1 to be the root bridge. Which action is BEST?\n```\nSW1# show spanning-tree\nVLAN0001  Root ID  Priority 32769\n          Bridge ID Priority 32769\nSW2# show spanning-tree\nVLAN0001  Root ID  Priority 4097\n```",
 "Set SW1's priority below 4097",["Lower SW2's priority to 0|SW2 would stay root.","Disconnect SW2|It is disruptive.","Change SW1's hostname|It does not affect election."],
 "The switch with the lowest bridge priority becomes root.")
S(C,"3.1","Examine the routing table. Which statement is correct about how R1 reaches 10.2.0.0/16?\n```\nR1# show ip route\nC 10.1.0.0/24 is directly connected, g0/0\nS 10.2.0.0/16 [1/0] via 10.1.0.2\n```",
 "R1 uses a static route through the next hop 10.1.0.2",["R1 learned it from OSPF|The code is S for static.","R1 is directly connected to it|The route has a next hop.","R1 learned it from EIGRP|The code is S for static."],
 "S indicates a static route and the next hop is 10.1.0.2.")
S(C,"3.4","An administrator reviews an OSPF neighbour table. What does the state tell you?\n```\nR1# show ip ospf neighbor\nNeighbor ID  Pri State       Interface\n2.2.2.2       1  2WAY/DROTHER Gi0/0\n```",
 "R1 has a normal two-way adjacency with a non-DR/BDR router on a broadcast link",["The neighbour is down|It would not be listed as 2WAY.","The routers are fully adjacent and exchanging databases|That is FULL.","R1 is the DR on this segment|The state is DROTHER for the neighbour."],
 "On broadcast segments, DROTHER routers remain in 2WAY with each other.")
S(V,"4.3","Clients in VLAN 40 do not receive addresses. The DHCP pool on R1 is shown. What is the MOST likely cause?\n```\nip dhcp pool VLAN40\n network 192.168.40.0 255.255.255.0\n default-router 192.168.40.1\nip dhcp excluded-address 192.168.40.1 192.168.40.254\n```",
 "The exclusion removes nearly all addresses",["The default router is wrong|It is a valid address.","The mask is too short|A /24 is fine.","DHCP uses TCP port 25|It uses UDP 67 and 68."],
 "Excluding .1 to .254 leaves almost nothing to lease.")
S(V,"4.8","A technician wants to manage a router securely from the CLI. The current configuration uses telnet. Which change is BEST?",
 "Enable SSH and disable telnet on the vty lines",["Keep telnet and add a banner|Telnet is unencrypted.","Use HTTP management only|HTTP is unencrypted.","Enable SNMPv1 for CLI access|It is not CLI access and is insecure."],
 "SSH needs a hostname, domain name and keys, and telnet should be disabled.")
S(N,"5.3","An administrator wants to store configured passwords in a more protected form and prevent a casual viewer reading them in the configuration. Which command is BEST for the privileged EXEC password?",
 "enable secret",["enable password|It is stored reversibly unless encrypted.","line vty 0 4 only|It sets a login, not the secret.","banner motd|It displays a message."],
 "enable secret stores a hashed password.")
S(N,"5.7","A network engineer notices that a user plugged a rogue wireless router into a wall socket and it handed out addresses. Which feature BEST prevents this?",
 "DHCP snooping with trusted ports only toward the real server",["Port security with a high MAC limit|It does not block rogue offers.","Dynamic NAT|It does not stop rogue servers.","CDP on all access ports|It does not stop rogue servers."],
 "DHCP snooping drops DHCP offers from untrusted ports.")
S(N,"5.8","A router is configured as follows. What happens when the AAA server is unreachable?\n```\naaa new-model\naaa authentication login default group tacacs+ local\n```",
 "The router falls back to local usernames",["The router allows anyone to log in|There is a local fallback, not open access.","The router reloads|It does not reload.","The router stops accepting logins permanently|It uses the local method."],
 "The second method, local, is used when the TACACS+ server does not respond.")
S(U,"6.6","A REST call returns the following JSON. Which Python expression returns the value 'up' for interface g0/0?\n```\n{\"interfaces\": {\"g0/0\": {\"status\": \"up\"}, \"g0/1\": {\"status\": \"down\"}}}\n```",
 "data[\"interfaces\"][\"g0/0\"][\"status\"]",["data[\"g0/0\"][\"up\"]|The key path is wrong.","data.interfaces.g0/0.status|Dictionaries do not use attribute access.","data[\"status\"][\"g0/0\"]|The nesting is wrong."],
 "Follow the nested keys from the top.")
S(U,"6.5","A team uses a tool that pushes the same configuration to many devices and only changes what differs from the desired state. Which property is this?",
 "Idempotence",["Redundancy|It is about failover.","Encapsulation|It is about headers.","Convergence|It is about routing."],
 "Idempotent runs leave the system unchanged when it already matches.")
S(F,"1.4","A link shows a lot of input errors and CRC counts increasing on a copper interface. Duplex and speed match. What is the MOST likely cause?",
 "A faulty cable or connector",["A missing default route|It does not cause CRC errors.","An incorrect NTP server|It does not cause CRC errors.","A wrong DHCP pool|It does not cause CRC errors."],
 "CRC errors usually come from physical layer problems.")
S(F,"1.7","A company chooses addresses for an internal network that is not connected to the internet. Which range is valid for private use?",
 "172.16.0.0/12",["169.254.0.0/16|It is link-local.","224.0.0.0/4|It is multicast.","100.0.0.0/8|It is public space except part of it."],
 "RFC 1918 private ranges include 172.16.0.0/12.")
S(F,"1.9","Which IPv6 address type is used for one-to-nearest communication to the closest of several servers?",
 "Anycast",["Unicast|It targets one interface.","Multicast|It targets a group.","Broadcast|IPv6 does not use broadcast."],
 "Anycast delivers to the nearest member of a group.")
S(C,"3.2","A packet for 10.5.5.5 arrives at a router with routes to 10.5.0.0/16 via A, 10.5.5.0/24 via B and 0.0.0.0/0 via C. Where is it forwarded?",
 "To B, the longest prefix match",["To A, because it is listed first|Listing order does not matter.","To C, because it is the default|The default is the last resort.","It is dropped|A matching route exists."],
 "Routers choose the most specific matching prefix.")
S(A,"2.7","An access point is configured in lightweight mode. Which device must it join before it can serve clients?",
 "A wireless LAN controller",["A DHCP server only|It supplies addresses, not configuration.","A spanning-tree root|It is a Layer 2 role.","An FTP server|It transfers files."],
 "Lightweight APs get configuration and management from a controller.")
S(V,"4.1","A router is configured for PAT. Several hosts reach the internet but a server at 10.1.1.20 cannot be reached from outside. What should be added?",
 "A static NAT entry for the server",["More inside interfaces|It does not create inbound mappings.","A larger overload pool|It does not create inbound mappings.","A second default route|It does not create inbound mappings."],
 "Inbound access to a specific server needs a static NAT or port forward.")
S(N,"5.2","A company wants a regular programme to teach staff to recognise phishing, handle data properly and report incidents. Which element of a security programme is this?",
 "User awareness and training",["Physical access control|It concerns entry.","Disaster recovery|It concerns restoration.","Network address translation|It concerns addressing."],
 "Awareness programmes educate users about threats and behaviour.")
S(F,"1.13","A switch has a MAC table entry for a destination on port Fa0/5. A frame arrives on Fa0/1 for that address. What does the switch do?",
 "Forwards the frame out Fa0/5 only",["Floods it out all ports|It knows the destination.","Sends it to the default gateway|It is switched at Layer 2.","Drops it because it is unknown|The address is known."],
 "Known unicast frames are forwarded to the learned port.")
