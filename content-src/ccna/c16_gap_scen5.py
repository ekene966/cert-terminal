"""CCNA scenarios aimed at objectives with no scenario items (round 5). Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
F="Fundamentals";A="Access";C="Connectivity";V="Services";N="Net-Security";U="Automation"
S(F,"1.1","A company is designing a small office network. It needs a device to connect wired PCs, a device to connect to the internet provider and route between networks, and a device to filter traffic between inside and outside. Which set of devices fits BEST?",
 "A switch, a router and a firewall",["Three hubs|Hubs do not route or filter.","A modem, a repeater and a bridge|They do not provide routing and filtering.","A router, an access point and a printer|Nothing connects wired PCs or filters."],
 "Switches connect hosts, routers connect networks and firewalls filter traffic.")
S(F,"1.3","A technician connects two switches with a straight-through cable and the link does not come up on older equipment without auto-MDIX. What is the MOST likely fix?",
 "Use a crossover cable between like devices",["Use a rollover cable|It is for console access.","Use a coaxial cable|It is not Ethernet twisted pair.","Use a shorter cable of any type|Length is not the issue."],
 "Like devices on older ports need crossover wiring.")
S(F,"1.3","A link between a switch and a router shows many late collisions. The switch port is set to 100 Mb/s half duplex and the router to 100 Mb/s full duplex. What is the problem?",
 "A duplex mismatch",["A wrong default gateway|It does not cause collisions.","A missing VLAN|It does not cause collisions.","An incorrect NTP server|It does not cause collisions."],
 "Mismatched duplex settings cause collisions and slow links.")
S(F,"1.5","A file transfer needs every byte to arrive in order, and the application can wait for retransmissions. Which transport behaviour is needed?",
 "TCP reliable delivery with acknowledgements",["UDP best-effort delivery|There is no guarantee.","ICMP error reporting|It is not transport for data.","ARP address resolution|It maps addresses."],
 "TCP provides ordered, acknowledged delivery.")
S(F,"1.5","A technician sees a capture showing a SYN, a SYN-ACK and an ACK between a client and a server. What does this exchange represent?",
 "A TCP three-way handshake establishing a session",["A UDP broadcast announcement|UDP has no handshake.","A DNS zone transfer|It is a different exchange.","An ARP request and reply|It maps addresses."],
 "SYN, SYN-ACK, ACK opens a TCP connection.")
S(F,"1.11","A conference room has Wi-Fi but clients near a microwave oven drop connections on the 2.4 GHz band. Which change is BEST?",
 "Move clients to the 5 GHz band",["Increase the DHCP lease time|It does not affect radio interference.","Change the SSID to be longer|It does not affect interference.","Switch the room to a hub|The users are wireless."],
 "5 GHz avoids many sources of 2.4 GHz interference.")
S(F,"1.11","Two neighbouring access points use channels 1 and 3 on 2.4 GHz and clients see slow speeds. Which channel plan is BEST?",
 "Use non-overlapping channels 1, 6 and 11",["Use channels 2 and 4|They still overlap.","Use the same channel 6 on both|They would contend.","Use channels 3 and 5|They overlap."],
 "Channels 1, 6 and 11 do not overlap in 2.4 GHz.")
S(F,"1.12","A company wants to host many isolated servers on one physical machine to save hardware. Which technology provides this?",
 "Virtualisation with a hypervisor",["A hub with extra ports|It does not host servers.","A VLAN trunk|It separates traffic only.","A DHCP relay|It forwards requests."],
 "Hypervisors run multiple isolated virtual machines on one host.")
S(F,"1.13","Two PCs in the same VLAN on one switch communicate. The switch has learned the source MAC address of the first frame. What does it do with that address?",
 "Records it in the MAC table against the incoming port",["Sends it to the router for storage|The switch learns it locally.","Discards it to save memory|Learning is how forwarding works.","Adds it to the routing table|MAC addresses are not routed."],
 "Switches learn source MAC addresses per port.")
S(A,"2.8","An administrator wants to manage a wireless LAN controller from a browser over an encrypted connection. Which access method is BEST?",
 "HTTPS to the controller's management interface",["Telnet to the controller|It is unencrypted.","HTTP to the controller|It is unencrypted.","SNMPv1 with a community string|It is not secure."],
 "HTTPS provides encrypted web management.")
S(A,"2.8","A new access point must discover and join a wireless LAN controller on another subnet. Which method helps it find the controller?",
 "DHCP option or DNS entry pointing to the controller",["A static MAC table on the switch|It does not provide discovery.","A routing protocol redistribution|It does not carry controller addresses.","A spanning tree priority|It does not affect discovery."],
 "APs learn the controller address through DHCP options or DNS.")
S(N,"5.1","A company's staff receive a call from someone pretending to be from IT asking for a password. Which type of threat is this?",
 "Social engineering",["A denial-of-service attack|It does not overload systems.","A buffer overflow|It exploits memory.","A VLAN hopping attack|It uses switch tagging."],
 "Manipulating people to reveal information is social engineering.")
S(N,"5.1","A user's computer is infected and an attacker uses it to send traffic to a victim along with thousands of other infected computers. Which attack is this?",
 "A DDoS attack from a botnet",["A phishing campaign|It targets credentials.","A man-in-the-middle attack|It intercepts traffic.","A password spray|It guesses credentials."],
 "Many compromised hosts flooding a target is a DDoS.")
S(N,"5.5","A company wants remote employees to connect to the corporate network over the internet with encryption and authentication. Which solution is BEST?",
 "A remote-access VPN",["An open guest Wi-Fi network|It is not encrypted by default.","A shared Telnet password|It is insecure.","A public FTP server|It is not remote access to the network."],
 "Remote-access VPNs create an encrypted tunnel.")
S(N,"5.5","Two company sites need a permanent encrypted connection across the internet with no software on the PCs. Which solution fits BEST?",
 "A site-to-site IPsec VPN",["A client VPN on every PC|It requires client software.","A leased console cable|It is not a site link.","A hub between the sites|It does not encrypt."],
 "Site-to-site VPNs protect traffic between networks transparently.")
S(N,"5.8","A router uses an AAA server for login. After a user signs in, the server records when the session started and how long it lasted. Which AAA function does the recording?",
 "Accounting",["Authentication|It verifies identity.","Authorisation|It grants permissions.","Association|It is not an AAA function."],
 "Accounting tracks what users do and for how long.")
S(V,"4.7","A company's voice traffic must be marked so routers give it priority over email. Which mechanism marks packets for this?",
 "DSCP markings in the IP header",["VLAN names on the switch|They do not mark priority in IP.","Spanning tree costs|They affect loops.","DHCP lease times|They affect addresses."],
 "DSCP values tell routers how to treat packets.")
S(V,"4.7","During congestion, a router drops some packets of low priority first and keeps voice packets. Which QoS tool does this?",
 "Queuing with prioritisation",["Port security|It limits MAC addresses.","NAT overload|It translates addresses.","DHCP snooping|It protects against rogue servers."],
 "Queuing schedules and drops traffic by priority.")
S(V,"4.9","A technician uploads a router configuration backup to a server using a protocol that sends data in plain text with no authentication. Which protocol is likely used?",
 "TFTP",["SFTP|It encrypts the session.","SSH|It encrypts the session.","HTTPS|It encrypts the session."],
 "TFTP is simple and has no authentication or encryption.")
S(V,"4.4","A network team polls interface counters from many routers every five minutes using community strings. Which protocol is this?",
 "SNMP",["NTP|It synchronises time.","DHCP|It assigns addresses.","LLDP|It discovers neighbours."],
 "SNMP polls managed devices for status and counters.")
S(C,"3.5","Hosts use 192.168.1.1 as their gateway, which is a virtual address shared by R1 and R2. If R1 fails, hosts keep working. Which feature provides this?",
 "A first-hop redundancy protocol",["Static NAT on each router|It does not provide gateway failover.","Port security on the hosts|It limits MAC addresses.","A second DHCP pool|It does not provide failover."],
 "FHRPs share a virtual gateway address between routers.")
S(U,"6.1","A company replaces manual configuration of 300 switches with a central controller that pushes policy. Which benefit is MOST direct?",
 "Fewer configuration errors and faster changes",["More hardware in the data centre|Automation does not add hardware.","A guarantee of no outages|It reduces risk, not eliminates it.","Higher radio power on APs|It is unrelated."],
 "Central automation applies consistent changes quickly.")
S(U,"6.3","A network uses a controller with a northbound REST API and southbound protocols to devices. Which architecture is this?",
 "Software-defined networking",["A flat Layer 2 broadcast domain|It describes switching only.","A passive optical network|It describes cabling.","A hub-and-spoke WAN|It describes topology."],
 "SDN separates the control plane into a controller with APIs.")
