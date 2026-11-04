"""CCNA round 7: topics not yet covered (IPv6, RSTP, OSPF, syslog, SNMPv3, SSH, wireless, tools). Original. Wrong options are 'text|reason'."""
from qlib import Q,M
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
def X(dom,obj,q,cs,w,why):
    M(dom,obj,q,cs,[tuple(t.split("|",1)) for t in w],why)
F="Fundamentals";A="Access";C="Connectivity";V="Services";N="Net-Security";U="Automation"
X(F,"1.8","Which TWO are valid IPv6 address representations of the same address? Select TWO.",
 ["2001:db8:0:0:0:0:0:1","2001:db8::1"],["2001:db8::1::1|:: can appear only once.","2001:db8:1|It is incomplete.","2001:db8::g1|g is not a hex digit."],
 "Leading zero groups can be compressed once with ::.")
X(A,"2.5","Which TWO are characteristics of Rapid PVST+ compared with classic 802.1D? Select TWO.",
 ["Faster convergence","Port roles such as alternate and backup"],["Longer blocking timers|It is faster.","No loop prevention|It prevents loops.","Requires routers|It runs on switches."],
 "RSTP converges quickly and adds alternate and backup roles.")
X(C,"3.4","Which TWO commands help verify OSPF neighbour and route information on a Cisco router? Select TWO.",
 ["show ip ospf neighbor","show ip route ospf"],["show vlan brief|It shows VLANs.","show mac address-table|It shows MAC entries.","show cdp neighbors only|It shows discovery."],
 "Neighbour and route views confirm OSPF operation.")
X(V,"4.5","Which TWO are valid syslog severity levels? Select TWO.",
 ["Warning (4)","Critical (2)"],["Trace (8)|It is not a standard level.","Fatal (10)|It is not a standard level.","Verbose (9)|It is not a standard level."],
 "Syslog levels run from emergencies 0 to debugging 7.")
X(V,"4.4","Which TWO features does SNMPv3 add over SNMPv2c? Select TWO.",
 ["Authentication of messages","Encryption of messages"],["Higher bandwidth|It does not change speed.","Automatic routing|It is not a routing feature.","Built-in DHCP|It is unrelated."],
 "SNMPv3 provides authentication and privacy.")
X(N,"5.3","A router must be hardened for remote management. Select TWO configuration steps.",
 ["Use SSH with local or AAA authentication","Apply an ACL or source restriction on vty lines"],["Enable telnet for compatibility|It is insecure.","Leave vty lines with no password|It is insecure.","Allow HTTP management from the internet|It is insecure."],
 "Encrypted access and source restriction limit exposure.")
X(U,"6.5","Which TWO tools are commonly used for network configuration management and automation? Select TWO.",
 ["Ansible","Terraform"],["Wireshark|It analyses packets.","Notepad|It is a text editor.","Traceroute|It tests paths."],
 "Ansible and Terraform automate configuration and provisioning.")
X(F,"1.6","Which TWO are valid host addresses in the 192.168.10.64/26 subnet? Select TWO.",
 ["192.168.10.70","192.168.10.126"],["192.168.10.64|It is the network address.","192.168.10.127|It is the broadcast address.","192.168.10.130|It is in the next subnet."],
 "Hosts run from .65 to .126 in that block.")
S(F,"1.8","A router interface needs an IPv6 address that is reachable beyond the local link. Which type is required?",
 "A global unicast address",["A link-local address|It stays on the link.","A multicast address|It targets a group.","A loopback address|It is host-only."],
 "Global unicast addresses are routable across the internet.")
S(F,"1.9","A technician sees the address FF02::5 used by routers. Which type of address is it?",
 "A multicast address for OSPF routers",["A global unicast address|Unicast starts with 2000::/3.","A link-local unicast address|Link-local starts with FE80.","An anycast address|It is allocated from unicast space."],
 "FF02::5 is the link-local multicast for OSPFv3 routers.")
S(A,"2.2","A trunk between two switches shows mismatched native VLANs. What is the MOST likely symptom?",
 "CDP warnings and traffic leaking between VLANs",["A routing loop between routers|It is a switching issue.","Higher wireless speeds|It does not affect wireless speed.","DHCP leases that never expire|It is unrelated."],
 "Native VLAN mismatches cause warnings and VLAN leaks.")
S(A,"2.6","A company wants guest devices to join Wi-Fi, but employees to use 802.1X. Which design is BEST?",
 "Separate SSIDs and VLANs for guests and employees",["One SSID with a shared password|It mixes users.","Open Wi-Fi for everyone|It is insecure.","A hub for guests|It does not apply to wireless."],
 "Different SSIDs and VLANs separate trust levels.")
S(C,"3.5","In HSRP, which router forwards traffic for the virtual IP address?",
 "The active router",["The standby router|It waits to take over.","The router with the lowest MAC address|MAC does not decide.","Every router in the group equally|Only one is active."],
 "The active router forwards packets for the virtual gateway.")
S(C,"3.4","Two OSPF routers have the same priority on a broadcast segment. Which value is used to break the tie for the DR election?",
 "The highest router ID",["The lowest router ID|It is the opposite.","The interface description|It is not used.","The hostname|It is not used."],
 "Priority is checked first, then the highest router ID.")
S(C,"3.3","A router has a floating static route with administrative distance 200 to 10.9.0.0/24 and an OSPF route with 110. When does the static route appear in the routing table?",
 "Only when the OSPF route is lost",["Always, because static routes win|It has higher distance.","Never, because static routes are ignored|They can become active.","Only when OSPF is disabled globally|It appears whenever the OSPF route is gone."],
 "The lower distance route is used; the floating route is a backup.")
S(V,"4.2","Two routers have different times and logs cannot be matched. Which protocol should be configured on both to fix this?",
 "NTP",["SNMP|It monitors devices.","DHCP|It assigns addresses.","LLDP|It discovers neighbours."],
 "NTP synchronises device clocks.")
S(V,"4.5","A router should send messages of level warning and more severe to a central server. Which command idea is correct?",
 "logging host with logging trap warnings",["snmp-server enable traps only|It is for SNMP.","ntp server only|It is for time.","ip helper-address|It forwards broadcasts."],
 "Syslog uses logging host and a trap level.")
S(V,"4.3","A DHCP client sends a broadcast to find a server. In what order are the four DHCP messages exchanged?",
 "Discover, Offer, Request, Acknowledgement",["Offer, Discover, Acknowledgement, Request|The order is wrong.","Request, Discover, Offer, Acknowledgement|The order is wrong.","Acknowledgement, Request, Offer, Discover|The order is wrong."],
 "DORA is the standard four-step DHCP exchange.")
S(V,"4.6","A client needs the MAC address for a known IP address on its own subnet. Which protocol is used?",
 "ARP",["DNS|It resolves names.","DHCP|It assigns addresses.","ICMP|It reports errors."],
 "ARP maps IP addresses to MAC addresses on a link.")
S(N,"5.4","An engineer wants to prevent passwords appearing in clear text in the running configuration for lines. Which command is BEST?",
 "service password-encryption",["no service timestamps|It affects log timestamps.","ip domain-lookup|It affects name lookup.","spanning-tree portfast|It affects ports."],
 "The command applies simple reversible encryption to stored line passwords.")
S(N,"5.10","A wireless network needs strong authentication for each user with individual credentials. Which security mode is BEST?",
 "WPA2 or WPA3 Enterprise with 802.1X",["WPA2 Personal with a shared key|One key for everyone.","WEP with a long key|It is insecure.","An open network|It is not encrypted."],
 "Enterprise modes use per-user authentication.")
S(N,"5.1","A company wants to teach employees to recognise threats such as phishing and USB baiting. Which type of threat do these attacks target?",
 "The human element",["The physical layer of the network|It is not about cabling.","The routing protocol|It is not about routing.","The wireless channel|It is not about radio."],
 "Social attacks target people.")
S(U,"6.4","Which HTTP status code means the request succeeded and returned data?",
 "200 OK",["301 Moved Permanently|It redirects.","404 Not Found|The resource is missing.","500 Internal Server Error|The server failed."],
 "200 indicates success.")
S(U,"6.3","In SDN, which plane is moved into a central controller?",
 "The control plane",["The data plane|It stays on devices.","The physical plane|It is not an SDN plane.","The user plane in the controller only|Forwarding stays on devices."],
 "SDN centralises the control plane and leaves forwarding on devices.")
S(U,"6.1","A company says automation will reduce errors in repetitive tasks. Which statement describes the main reason?",
 "Scripts apply the same steps every time",["Scripts always run faster than hardware allows|It is not guaranteed.","Automation removes the need for design|Design is still needed.","Humans never make errors in manual tasks|They do."],
 "Consistent execution reduces human error.")
S(F,"1.1","A network engineer is looking for a device that can analyse traffic and block malicious packets inline. Which device fits?",
 "A next-generation firewall or IPS",["A hub|It does not inspect.","A repeater|It extends signals.","An unmanaged switch|It forwards frames only."],
 "NGFWs and IPS devices inspect and block traffic.")
S(F,"1.2","A company uses a design where branch offices connect to a central site and not directly to each other. Which topology is this?",
 "Hub-and-spoke",["Full mesh|Every site connects to every site.","Bus|It is a legacy shared medium.","Ring|Nodes form a loop."],
 "Hub-and-spoke centralises connectivity.")
S(F,"1.12","A virtual machine needs to connect to the physical network through the hypervisor. Which component makes this possible?",
 "A virtual switch connected to a physical NIC",["A physical hub inside the VM|It is not possible.","A modem in the guest OS|It is not needed.","A patch panel in the hypervisor|It is passive hardware."],
 "Virtual switches bridge VMs to the physical network.")
