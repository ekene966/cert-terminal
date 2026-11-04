"""CCNA round 8: objectives with no applied items (TCP/UDP, switching, wireless, IPv6, security concepts). Original. Wrong options are 'text|reason'."""
from qlib import Q,M
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
def X(dom,obj,q,cs,w,why):
    M(dom,obj,q,cs,[tuple(t.split("|",1)) for t in w],why)
F="Fundamentals";A="Access";C="Connectivity";V="Services";N="Net-Security";U="Automation"
S(F,"1.5","A capture shows the following packets between a client and a server. What does it indicate?\n```\n10.1.1.5:49152 -> 10.1.1.9:80  [SYN]\n10.1.1.9:80 -> 10.1.1.5:49152 [RST, ACK]\n```",
 "The server refused the connection because nothing is listening on port 80",["The connection was established successfully|It would show SYN-ACK.","The client sent too much data|No data was sent.","DNS failed to resolve the name|Addresses were used."],
 "A reset in reply to a SYN means the port is closed or refused.")
S(F,"1.5","An application sends small sensor readings every second and does not need acknowledgements. Which protocol is MOST suitable?",
 "UDP, because it has low overhead",["TCP, because it guarantees delivery|The overhead is unnecessary.","ICMP, because it measures delay|It is not an application transport.","ARP, because it maps addresses|It operates within the local link."],
 "UDP suits frequent small messages where loss is tolerable.")
S(F,"1.5","A client and server complete a TCP three-way handshake. Which sequence of flags is exchanged?",
 "SYN, SYN-ACK, ACK",["ACK, SYN, FIN|It is not the handshake.","FIN, ACK, SYN|It is not the handshake.","RST, SYN, ACK|It is not the handshake."],
 "The handshake starts with SYN, then SYN-ACK, then ACK.")
S(F,"1.5","A web server is behind a load balancer. Which port does a client use for the destination when requesting a secure web page by default?",
 "TCP 443",["TCP 80|It is plain HTTP.","UDP 53|It is DNS.","TCP 22|It is SSH."],
 "HTTPS uses TCP port 443 by default.")
S(F,"1.13","A switch has the following MAC table and receives a frame from 0011.1111.1111 on Fa0/1 destined to 0022.2222.2222. What happens?\n```\nSW1# show mac address-table\nVlan Mac Address       Type    Ports\n10   0011.1111.1111    DYNAMIC Fa0/1\n10   0022.2222.2222    DYNAMIC Fa0/2\n```",
 "The switch forwards the frame out Fa0/2 only",["It floods the frame out all ports|The destination is known.","It sends the frame to the router|It is switched in the VLAN.","It drops the frame|The destination is known."],
 "Known unicast frames go out the learned port.")
S(F,"1.13","A frame arrives at a switch for a destination MAC that is not in the table. How does the switch handle it?",
 "It floods it out all ports in the VLAN except the source port",["It drops it silently|That would stop delivery.","It broadcasts it to other VLANs|VLANs are separate.","It sends it to the default gateway only|It does not know the destination."],
 "Unknown unicast frames are flooded within the VLAN.")
S(F,"1.13","Which table does a Layer 2 switch use to decide which port to forward a frame out of?",
 "The MAC address table",["The routing table|It is used by routers.","The ARP table|It maps IP to MAC.","The NAT table|It maps addresses."],
 "Switches forward frames based on destination MAC and the port learned.")
S(F,"1.12","A company wants to run several isolated server instances on one physical machine, each with its own operating system. Which technology provides this?",
 "A type 1 hypervisor",["A hub|It is a repeater.","A VLAN|It separates traffic.","A router|It forwards packets."],
 "Hypervisors share hardware among virtual machines.")
S(F,"1.12","A company wants a lightweight way to package an application with its dependencies that shares the host kernel. Which technology is this?",
 "A container",["A virtual hub|It does not exist as such.","A full virtual machine with its own kernel|It is heavier.","A DHCP relay|It forwards DHCP requests."],
 "Containers share the host kernel and isolate processes.")
S(F,"1.11","A conference room has several access points on the same 2.4 GHz channel and users report slow Wi-Fi. What is the BEST fix?",
 "Use non-overlapping channels such as 1, 6 and 11",["Use the same channel for all|It causes more contention.","Change SSID names only|It does not affect interference.","Turn off all access points|It removes service."],
 "Channel planning reduces co-channel interference.")
S(F,"1.11","A user complains that Wi-Fi is fast near the access point but unusable at the far end of the building. What is the MOST likely cause?",
 "Weak signal strength at distance",["A duplicate IP address|It would not depend on location.","A wrong VLAN name|It would not depend on location.","A DNS failure|It would not depend on location."],
 "Signal strength falls with distance and obstacles.")
S(F,"1.9","Which IPv6 address is a link-local address?",
 "FE80::1",["2001:db8::1|It is global unicast documentation space.","FF02::1|It is multicast.","::1|It is loopback."],
 "Link-local addresses begin with FE80::/10.")
S(F,"1.7","A network uses 172.20.14.0/24 internally. Which statement is true?",
 "It is a private address block",["It is a public routable address|172.16 to 172.31 are private.","It is a link-local address|Link-local is 169.254.0.0/16.","It is a multicast address|Multicast is 224.0.0.0/4."],
 "172.16.0.0/12 covers 172.16 to 172.31.")
S(A,"2.7","A company wants access points to be managed from a single controller. How do the access points typically communicate with the controller?",
 "Through a CAPWAP tunnel",["Through a spanning-tree instance|It is a Layer 2 protocol.","Through DHCP relay only|It is for address assignment.","Through telnet to each client|It is not the mechanism."],
 "Lightweight access points use CAPWAP to reach the controller.")
S(A,"2.9","An administrator creates a new WLAN on a controller GUI. Which setting determines the VLAN client traffic is placed into?",
 "The dynamic interface mapped to the WLAN",["The AP's hostname|It does not select VLANs.","The SSID text colour|It does not exist.","The spanning-tree priority|It does not select VLANs."],
 "WLANs map to interfaces, which map to VLANs.")
S(V,"4.6","A client requests an IP address and receives it from a DHCP server. How long may the client keep it before it must renew?",
 "For the lease time defined by the server",["Permanently|DHCP leases expire.","Until the next reboot of the router only|The lease is time based.","Only for 24 hours exactly in all cases|The server sets the lease."],
 "Leases have a configured duration and clients renew them.")
S(N,"5.1","An attacker sends emails that appear to come from IT, asking users to enter their passwords on a copied site. Which type of attack is this?",
 "Phishing",["Denial of service|It floods a target.","ARP poisoning|It targets a LAN.","Buffer overflow|It targets memory."],
 "Phishing tricks users into disclosing credentials.")
S(N,"5.1","A person uses a recently discovered flaw that the vendor has not yet patched. What is this called?",
 "A zero-day exploit",["A man-in-the-middle attack|It intercepts traffic.","A brute-force attack|It guesses credentials.","Spoofing|It forges identity."],
 "Zero-days are exploited before a fix exists.")
S(N,"5.10","A company wants staff to access Wi-Fi with their own credentials and to place guests on a separate network. Which design is BEST?",
 "Enterprise Wi-Fi plus a guest SSID",["One shared password for everyone|It lacks identity.","An open network for staff|It lacks protection.","WEP for compatibility|WEP is insecure."],
 "Enterprise modes authenticate each user and guests are isolated.")
S(U,"6.3","In a controller-based network, the controller communicates with applications through which interface?",
 "The northbound API",["The southbound API|It is toward devices.","The console port|It is local access.","The spanning-tree protocol|It is Layer 2."],
 "Northbound APIs face applications; southbound faces devices.")
S(U,"6.3","In SDN, which protocol or interface is typically used between the controller and network devices?",
 "A southbound interface like NETCONF",["A northbound REST API|It is toward applications.","The user's browser only|It is not the device interface.","A DHCP option|It does not program devices."],
 "Southbound interfaces let the controller program devices.")
S(C,"3.5","A virtual gateway address is shared by two routers so that hosts keep a single default gateway. Which protocol family provides this?",
 "First-hop redundancy protocols",["Spanning tree|It prevents loops.","Link aggregation|It combines links.","NAT|It translates addresses."],
 "FHRPs provide gateway redundancy with a virtual IP.")
S(A,"2.3","An engineer wants a switch to learn details about directly connected Cisco devices, such as their hostnames and ports. Which protocol is used?",
 "CDP",["DHCP|It assigns addresses.","SNMP|It monitors devices.","NTP|It synchronises time."],
 "CDP discovers directly connected Cisco devices.")
X(F,"1.5","Which TWO statements about TCP and UDP are correct? Select TWO.",
 ["TCP provides reliable, ordered delivery","UDP has lower overhead and no handshake"],["UDP guarantees delivery with acknowledgements|It does not.","TCP is connectionless|It is connection-oriented.","UDP uses a three-way handshake|It does not."],
 "TCP is reliable and connection-oriented; UDP is lightweight and connectionless.")
X(N,"5.1","Which TWO are examples of social engineering? Select TWO.",
 ["Phishing email","Pretexting phone call"],["ARP spoofing|It is a network attack.","SYN flood|It is a network attack.","Buffer overflow|It is a software attack."],
 "Social engineering manipulates people.")
