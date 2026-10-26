from qlib import Q
F="Fundamentals";A="Access"
# ===== 1.1 Network components =====
Q(F,"1.1","Which device forwards frames using MAC addresses and creates a separate collision domain for each port?",
 "Switch",[("Hub","A hub repeats signals to all ports."),("Router","A router forwards packets using IP addresses."),("Repeater","A repeater regenerates signals.")],
 "A switch learns MAC addresses and forwards frames only where needed.")
Q(F,"1.1","Which device connects different IP networks and forwards packets between them?",
 "Router",[("Layer 2 switch","This forwards frames within a network."),("Hub","This repeats signals."),("Access point","This connects wireless clients to a wired network.")],
 "Routers make forwarding decisions based on destination IP addresses.")
Q(F,"1.1","Which technology delivers electrical power to a device such as an IP phone over the Ethernet cable?",
 "Power over Ethernet",[("Spanning Tree Protocol","This prevents Layer 2 loops."),("EtherChannel","This bundles links."),("VTP","This distributes VLAN information.")],
 "PoE (IEEE 802.3af/at/bt) sends power and data on the same cable.")
Q(F,"1.1","Which device inspects traffic for threats and can block them, using signatures and application awareness?",
 "Next-generation firewall",[("Layer 2 switch","This forwards frames."),("Wireless access point","This provides wireless access."),("Hub","This repeats signals.")],
 "NGFWs combine firewalling with application control and intrusion prevention.")
Q(F,"1.1","Which device centrally manages many lightweight access points?",
 "Wireless LAN controller",[("Layer 2 switch","This does not manage APs centrally."),("Next-generation IPS","This inspects traffic."),("DHCP server","This assigns addresses.")],
 "A WLC configures and monitors lightweight APs.")
Q(F,"1.1","Which statement about a Layer 3 switch is correct?",
 "It can route between VLANs using SVIs",[("It cannot forward frames","It forwards frames."),("It only repeats electrical signals","This describes a hub."),("It only works on wireless networks","It is a wired device.")],
 "Layer 3 switches combine switching with IP routing.")
# ===== 1.2 Topologies =====
Q(F,"1.2","Which campus design has core and distribution layers collapsed into one layer?",
 "Two-tier (collapsed core)",[("Three-tier","This keeps separate core, distribution and access layers."),("Spine-leaf","This is a data centre design."),("Point-to-point WAN","This is a WAN link type.")],
 "A collapsed core combines core and distribution functions for smaller sites.")
Q(F,"1.2","In a spine-leaf topology, which statement is true?",
 "Every leaf switch connects to every spine switch",[("Leaf switches connect to each other directly","Leaves connect to spines."),("Spine switches connect to end hosts","Hosts attach to leaf switches."),("There is a single central core switch","Multiple spines provide redundancy.")],
 "Spine-leaf gives predictable, low-latency paths in data centres.")
Q(F,"1.2","Which device is typically the single device in a SOHO network that provides routing, switching, wireless and firewall functions?",
 "A small office/home office router",[("A core switch","This is for large networks."),("A wireless controller","This is for large wireless deployments."),("A spine switch","This is for data centres.")],
 "SOHO routers combine several functions in one device.")
Q(F,"1.2","Which WAN technology provides a private Layer 2 or Layer 3 service from a provider to connect branch sites?",
 "MPLS VPN",[("Public Wi-Fi","This is not a WAN service."),("USB tethering","This is not a WAN service."),("Bluetooth","This is a short-range technology.")],
 "Provider MPLS services connect sites privately over the provider network.")
Q(F,"1.2","Which design commonly connects access switches to a distribution layer for aggregation and policy?",
 "Three-tier campus",[("Spine-leaf","This is a data centre design."),("Star-bus hybrid at layer 1 only","This is not a standard campus design."),("Full mesh of every switch","This is rarely scalable.")],
 "The distribution layer aggregates access switches and enforces policy.")
# ===== 1.3 Cabling =====
Q(F,"1.3","Which cable type is best for long-distance links such as 10 km using a single light path?",
 "Single-mode fiber",[("Multimode fiber","This is for shorter distances."),("Cat5e UTP","This is limited to about 100 m."),("Coaxial","This is not typical for Ethernet today.")],
 "Single-mode fiber supports much longer distances than multimode or copper.")
Q(F,"1.3","What is the maximum length of a copper Ethernet segment on UTP, commonly?",
 "100 meters",[("10 meters","This is far shorter."),("1000 meters","This is much longer."),("300 meters","This is closer to some multimode limits.")],
 "Twisted-pair Ethernet supports up to 100 m per segment.")
Q(F,"1.3","Which cable is required to connect two switches directly on old equipment without auto-MDIX?",
 "Crossover",[("Straight-through","This connects unlike devices."),("Rollover","This is for console access."),("Coaxial","This is not used for this purpose.")],
 "Like devices need crossover cables unless auto-MDIX is available.")
Q(F,"1.3","Which interface type is a Gigabit Ethernet copper standard?",
 "1000BASE-T",[("1000BASE-LX","This is fiber."),("10GBASE-SR","This is 10 Gb multimode fiber."),("100BASE-FX","This is Fast Ethernet fiber.")],
 "1000BASE-T runs over Cat5e or better copper.")
Q(F,"1.3","Which cable connects a PC to the console port of a Cisco device?",
 "Rollover (console) cable",[("Crossover","This connects like devices."),("Straight-through UTP","This connects unlike devices."),("Fiber patch","This is for fiber ports.")],
 "A console cable provides out-of-band management access.")
# ===== 1.4 Interface and cable issues =====
Q(F,"1.4","A switch interface shows many CRC errors. What is the most likely cause?",
 "A faulty cable or electrical interference",[("A wrong VLAN name","This does not cause CRC errors."),("A missing default route","This does not cause CRC errors."),("An incorrect NTP server","This does not cause CRC errors.")],
 "CRC errors indicate corrupted frames, often from physical problems.")
Q(F,"1.4","Late collisions on an interface most commonly indicate:",
 "A duplex mismatch or cable too long",[("A DNS failure","This is unrelated."),("An expired certificate","This is unrelated."),("A wrong SSID","This is unrelated.")],
 "Late collisions occur on half-duplex segments with mismatches or excess length.")
Q(F,"1.4","Which show command displays interface status, speed, duplex and VLAN on a switch in a compact table?",
 "show interfaces status",[("show ip route","This shows routes."),("show vlan brief","This lists VLANs only."),("show running-config","This shows configuration.")],
 "show interfaces status summarises port state and settings.")
Q(F,"1.4","An interface shows 'up/down' status. What does this typically mean?",
 "Physical layer is up but the data link layer is down",[("The interface is administratively disabled","That shows administratively down."),("Both layers are working","That shows up/up."),("The cable is missing","That usually shows down/down.")],
 "The first status is line, the second is line protocol.")
Q(F,"1.4","Which interface counter increases when frames smaller than the minimum size are received?",
 "Runts",[("Giants","These are oversized frames."),("Collisions","These are simultaneous transmissions."),("Input queue drops","These are queue overflows.")],
 "Runts are frames below 64 bytes.")
# ===== 1.5 TCP vs UDP =====
Q(F,"1.5","Which transport protocol provides reliable, connection-oriented delivery with sequencing?",
 "TCP",[("UDP","This is connectionless."),("ICMP","This is a network-layer control protocol."),("ARP","This resolves addresses.")],
 "TCP uses handshakes, acknowledgements and retransmission.")
Q(F,"1.5","Which application commonly uses UDP because low latency matters more than reliability?",
 "Voice over IP",[("File transfer with FTP","FTP uses TCP."),("Web browsing with HTTPS","HTTPS uses TCP."),("Email with SMTP","SMTP uses TCP.")],
 "Real-time media tolerates some loss but not delay.")
Q(F,"1.5","Which sequence correctly describes the TCP three-way handshake?",
 "SYN, SYN-ACK, ACK",[("SYN, ACK, FIN","This mixes connection setup and teardown."),("ACK, SYN, SYN-ACK","This order is incorrect."),("FIN, ACK, SYN","This is not the handshake.")],
 "The client sends SYN, the server replies SYN-ACK, and the client sends ACK.")
Q(F,"1.5","What is the well-known port number for DNS queries over UDP?",
 "53",[("25","This is SMTP."),("80","This is HTTP."),("110","This is POP3.")],
 "DNS uses port 53 (UDP for queries, TCP for large responses and zone transfers).")
Q(F,"1.5","Which field in the TCP header is used for flow control by indicating how much data the receiver can accept?",
 "Window size",[("Checksum","This checks integrity."),("Urgent pointer","This marks urgent data."),("Sequence number","This orders segments.")],
 "The receive window limits unacknowledged data.")
# ===== 1.6 IPv4 and subnetting =====
Q(F,"1.6","What is the subnet mask for a /26 prefix?",
 "255.255.255.192",[("255.255.255.128","This is /25."),("255.255.255.224","This is /27."),("255.255.255.240","This is /28.")],
 "A /26 has 26 network bits, leaving 6 host bits; the last octet mask is 192.")
Q(F,"1.6","How many usable host addresses are available in a /27 network?",
 "30",[("32","This counts network and broadcast addresses."),("62","This is for /26."),("14","This is for /28.")],
 "2^5 = 32 addresses minus network and broadcast leaves 30.")
Q(F,"1.6","What is the network address of host 192.168.10.77/26?",
 "192.168.10.64",[("192.168.10.0","This is the first /26 block."),("192.168.10.76","This is not a block boundary."),("192.168.10.128","This is the next block.")],
 "Blocks of 64: 0, 64, 128, 192. Host .77 falls in the block starting at .64.")
Q(F,"1.6","What is the broadcast address of 172.16.5.130/25?",
 "172.16.5.255",[("172.16.5.127","This is the broadcast of the lower /25."),("172.16.5.129","This is the first usable address in the block."),("172.16.5.254","This is the last usable address.")],
 "The /25 block containing .130 runs from .128 to .255, so broadcast is .255.")
Q(F,"1.6","Which prefix length allows at least 100 hosts per subnet with the smallest wasted space?",
 "/25",[("/24","This gives 254 hosts, more than needed."),("/26","This gives only 62 hosts."),("/27","This gives only 30 hosts.")],
 "A /25 gives 126 usable hosts, the smallest block that fits 100.")
Q(F,"1.6","How many /28 subnets can be created from a /24 network?",
 "16",[("8","This would be /27."),("32","This would be /29."),("4","This would be /26.")],
 "A /28 borrows 4 bits from /24, giving 2^4 = 16 subnets.")
Q(F,"1.6","Which address is a valid host address in the 10.1.1.0/24 network?",
 "10.1.1.254",[("10.1.1.0","This is the network address."),("10.1.1.255","This is the broadcast address."),("10.1.2.1","This is in a different /24.")],
 "Usable hosts in a /24 run from .1 to .254.")
Q(F,"1.6","What is the wildcard mask that matches a /27 network?",
 "0.0.0.31",[("0.0.0.15","This matches /28."),("0.0.0.63","This matches /26."),("0.0.0.7","This matches /29.")],
 "Wildcard is the inverse of 255.255.255.224, which is 0.0.0.31.")
# ===== 1.7 Private IPv4 =====
Q(F,"1.7","Which address range is private according to RFC 1918?",
 "172.16.0.0 to 172.31.255.255",[("172.0.0.0 to 172.15.255.255","This is public space."),("192.169.0.0 to 192.169.255.255","This is public space."),("11.0.0.0 to 11.255.255.255","This is public space.")],
 "RFC 1918 reserves 10.0.0.0/8, 172.16.0.0/12 and 192.168.0.0/16.",ref="https://www.rfc-editor.org/rfc/rfc1918")
Q(F,"1.7","Why is private IPv4 addressing used inside most organisations?",
 "It conserves public addresses and is translated with NAT",[("It makes all traffic encrypted","Private addresses do not encrypt."),("It is routable on the internet","Private ranges are not routed on the internet."),("It removes the need for firewalls","Firewalls are still needed.")],
 "Private ranges are reused across networks and translated to public addresses at the edge.")
Q(F,"1.7","Which address is link-local and is assigned automatically when a host cannot reach DHCP?",
 "169.254.10.5",[("10.0.0.5","This is private."),("192.168.1.5","This is private."),("172.16.0.5","This is private.")],
 "APIPA addresses use 169.254.0.0/16.")
# ===== 1.8 IPv6 =====
Q(F,"1.8","How many bits are in an IPv6 address?",
 "128",[("32","This is IPv4."),("64","This is the typical interface identifier size."),("48","This is a MAC address length.")],
 "IPv6 addresses are 128 bits, written as eight groups of hexadecimal.")
Q(F,"1.8","Which is the correct shortened form of 2001:0db8:0000:0000:0000:0000:0000:0001?",
 "2001:db8::1",[("2001:db8:0:1","This drops groups incorrectly."),("2001:0db8::0001::","This uses an invalid double compression."),("2001::db8::1","Only one :: is allowed.")],
 "Leading zeros can be dropped and one run of zero groups replaced by ::.")
Q(F,"1.8","Which command configures an IPv6 address on a Cisco router interface?",
 "ipv6 address 2001:db8:1::1/64",[("ip address 2001:db8:1::1/64","This is the IPv4 command."),("ipv6 enable address","This is not valid syntax."),("address ipv6 2001:db8:1::1","This is not valid syntax.")],
 "Use ipv6 address address/prefix-length in interface configuration mode.")
Q(F,"1.8","Which command must be enabled for a Cisco router to forward IPv6 packets?",
 "ipv6 unicast-routing",[("ipv6 forwarding","This is not the Cisco command."),("ip routing ipv6","This is not valid."),("ipv6 route enable","This is not valid.")],
 "ipv6 unicast-routing enables IPv6 routing in global configuration.")
Q(F,"1.8","How is the interface ID of an EUI-64 address built from MAC 00:1A:2B:3C:4D:5E?",
 "021A:2BFF:FE3C:4D5E",[("001A:2BFF:FE3C:4D5E","The universal/local bit is not flipped."),("001A:2B3C:4D5E:FFFE","FFFE is inserted in the middle."),("FFFE:001A:2B3C:4D5E","FFFE is not at the start.")],
 "Insert FFFE in the middle and flip the seventh bit: 00 becomes 02.")
# ===== 1.9 IPv6 types =====
Q(F,"1.9","Which IPv6 address type is equivalent to a public routable address?",
 "Global unicast",[("Link-local","This is only valid on the local link."),("Unique local","This is private."),("Multicast","This is one-to-many.")],
 "Global unicast addresses start with 2000::/3.")
Q(F,"1.9","Which prefix identifies IPv6 link-local addresses?",
 "FE80::/10",[("FC00::/7","This is unique local."),("2000::/3","This is global unicast."),("FF00::/8","This is multicast.")],
 "Link-local addresses are used for neighbour discovery and routing protocols on the link.")
Q(F,"1.9","Which IPv6 mechanism replaces ARP?",
 "Neighbor Discovery Protocol",[("DHCPv6","This assigns configuration."),("ICMP echo","This tests reachability."),("NAT64","This translates between IPv6 and IPv4.")],
 "NDP uses ICMPv6 neighbour solicitation and advertisement.")
Q(F,"1.9","Which IPv6 address type delivers to the nearest of several interfaces sharing the address?",
 "Anycast",[("Unicast","This delivers to one interface."),("Multicast","This delivers to all group members."),("Broadcast","IPv6 has no broadcast.")],
 "Anycast routes to the closest interface advertising the address.")
# ===== 1.10 Client IP parameters =====
Q(F,"1.10","Which Windows command shows the IP address, mask, gateway and DNS servers of a client?",
 "ipconfig /all",[("ping -t","This repeats echo requests."),("tracert","This traces paths."),("netsh wlan show","This shows wireless details.")],
 "ipconfig /all lists detailed adapter configuration.")
Q(F,"1.10","Which Linux command displays IP addresses on interfaces?",
 "ip addr",[("ls -l","This lists files."),("cat /etc/shadow","This shows password hashes."),("df -h","This shows disk space.")],
 "ip addr (or ip a) shows address information.")
Q(F,"1.10","A client receives an address 169.254.x.x. What does this indicate?",
 "It could not obtain an address from DHCP",[("It is using a static address","Static addresses are configured."),("It is behind NAT","This is unrelated."),("It has IPv6 only","169.254 is IPv4.")],
 "The host self-assigned a link-local address.")
# ===== 1.11 Wireless principles =====
Q(F,"1.11","Which 2.4 GHz channels do not overlap in the US?",
 "1, 6 and 11",[("1, 2 and 3","These overlap."),("2, 7 and 12","These are not the standard set."),("3, 8 and 13","These are not the standard set.")],
 "Channels 1, 6 and 11 have enough separation in the US.")
Q(F,"1.11","What does an SSID identify?",
 "The name of a wireless network",[("The MAC address of the AP","That is a BSSID."),("The IP address of the client","This is not an SSID."),("The security protocol used","This is not an SSID.")],
 "The SSID is the human-readable network name.")
Q(F,"1.11","Which wireless band offers more non-overlapping channels and generally less interference?",
 "5 GHz",[("2.4 GHz","This is more crowded."),("900 MHz","This is not used by Wi-Fi in this context."),("60 Hz","This is mains frequency.")],
 "5 GHz has more channels but shorter range.")
Q(F,"1.11","Which standard introduced MIMO and operates in 2.4 and 5 GHz?",
 "802.11n",[("802.11b","This is 2.4 GHz without MIMO."),("802.11a","This is 5 GHz without MIMO."),("802.11g","This is 2.4 GHz without MIMO.")],
 "802.11n (Wi-Fi 4) added MIMO.")
# ===== 1.12 Virtualization =====
Q(F,"1.12","Which technology allows multiple isolated routing tables on a single router?",
 "VRF",[("VLAN","This segments Layer 2."),("EtherChannel","This bundles links."),("STP","This prevents loops.")],
 "Virtual Routing and Forwarding creates separate routing instances.")
Q(F,"1.12","What is the key difference between a container and a virtual machine?",
 "Containers share the host operating system kernel",[("Containers contain a full guest OS","VMs do."),("VMs share the host kernel","Containers do."),("Containers need a hypervisor","They do not.")],
 "Containers are lighter because they share the kernel.")
Q(F,"1.12","Which software layer allows multiple virtual machines to share physical hardware?",
 "Hypervisor",[("Bootloader","This starts an OS."),("Firewall","This filters traffic."),("Load balancer","This distributes traffic.")],
 "Type 1 and type 2 hypervisors create and run VMs.")
# ===== 1.13 Switching concepts =====
Q(F,"1.13","What does a switch do when it receives a frame with an unknown destination MAC address?",
 "Floods it out all ports except the one it arrived on",[("Drops the frame","Unknown unicast is flooded."),("Sends it back to the sender","This is not the behaviour."),("Routes it to the default gateway","Switches do not route frames this way.")],
 "Unknown unicast flooding lets the destination reply so the switch learns its MAC.")
Q(F,"1.13","How does a switch learn MAC addresses?",
 "From the source address of received frames",[("From the destination address of frames","It learns the source."),("From DNS queries","DNS is not involved."),("From the routing table","The routing table is Layer 3.")],
 "The switch records source MAC and ingress port in its table.")
Q(F,"1.13","Which command shows the MAC address table on a Cisco switch?",
 "show mac address-table",[("show arp","This shows IP to MAC mappings."),("show ip interface brief","This shows interface addresses."),("show cdp neighbors","This shows neighbouring devices.")],
 "The MAC address table lists learned addresses by VLAN and port.")
Q(F,"1.13","What is a collision domain?",
 "A network segment where simultaneous transmissions can collide",[("A group of devices sharing the same VLAN","This is a broadcast domain."),("A group of routers in OSPF","This is not a collision domain."),("A set of devices with the same default gateway","This is not a collision domain.")],
 "Each switch port is its own collision domain.")
Q(F,"1.13","What is a broadcast domain?",
 "The set of devices that receive a Layer 2 broadcast",[("A set of devices sharing one switch port","That would be a collision domain."),("A single IP subnet mask","This is not a broadcast domain."),("A list of VLAN names","This is not a broadcast domain.")],
 "VLANs and routers define broadcast domain boundaries.")
# ===== 2.1 VLANs =====
Q(A,"2.1","Which command creates VLAN 20 named Sales on a Cisco switch?",
 "vlan 20 then name Sales",[("interface vlan 20 name Sales","This creates an SVI."),("switchport vlan 20 name Sales","This is not valid syntax."),("vtp domain 20 name Sales","This is not VLAN creation.")],
 "Enter VLAN configuration with vlan 20 and then name Sales.")
Q(A,"2.1","Which commands place an interface in VLAN 20 as an access port?",
 "switchport mode access and switchport access vlan 20",[("switchport mode trunk and switchport trunk allowed vlan 20","This creates a trunk."),("vlan 20 access","This is not valid."),("interface vlan 20 mode access","This is not valid.")],
 "Access ports belong to one VLAN.")
Q(A,"2.1","Which command displays the VLANs and which ports belong to them?",
 "show vlan brief",[("show interfaces trunk","This shows trunk ports."),("show spanning-tree","This shows STP."),("show ip route","This shows routes.")],
 "show vlan brief lists VLAN IDs, names and access ports.")
Q(A,"2.1","What is the default native VLAN on a Cisco switch trunk?",
 "VLAN 1",[("VLAN 0","This is reserved."),("VLAN 1005","This is reserved for legacy."),("VLAN 4094","This is the top of the extended range.")],
 "Untagged frames on a trunk belong to the native VLAN, which defaults to 1.")
Q(A,"2.1","What range of VLAN IDs is considered the normal range?",
 "1 to 1005",[("1 to 4094","This includes the extended range."),("0 to 255","This is not the VLAN range."),("100 to 999","This is not the VLAN range.")],
 "Normal range is 1 to 1005; extended is 1006 to 4094.")
Q(A,"2.1","Two hosts in different VLANs on the same switch need to communicate. What is required?",
 "A Layer 3 device to route between the VLANs",[("A longer cable","This does not help."),("A second DHCP server only","This does not provide routing."),("A hub","This does not provide routing.")],
 "Inter-VLAN routing needs a router or Layer 3 switch.")
Q(A,"2.1","What is a voice VLAN used for?",
 "Keeping IP phone traffic in its own VLAN",[("Increasing cable length","This is unrelated."),("Replacing the native VLAN","This is not its purpose."),("Disabling QoS","It supports QoS.")],
 "A voice VLAN lets phones and PCs share a port while keeping traffic separate.")
# ===== 2.2 Interswitch connectivity =====
Q(A,"2.2","Which protocol tags Ethernet frames with VLAN IDs on trunk links?",
 "IEEE 802.1Q",[("IEEE 802.3ad","This is link aggregation."),("IEEE 802.1X","This is port-based authentication."),("IEEE 802.11","This is wireless.")],
 "802.1Q inserts a 4-byte tag containing the VLAN ID.")
Q(A,"2.2","Which command configures an interface as a static 802.1Q trunk?",
 "switchport mode trunk",[("switchport mode access","This is for access ports."),("switchport trunk native","This is not complete."),("spanning-tree trunk","This is not valid.")],
 "On some platforms switchport trunk encapsulation dot1q is also needed.")
Q(A,"2.2","Which command shows which VLANs are allowed and active on trunk ports?",
 "show interfaces trunk",[("show vlan brief","This lists VLANs and access ports."),("show mac address-table","This lists MAC addresses."),("show ip ospf neighbor","This shows OSPF neighbours.")],
 "show interfaces trunk lists trunking ports, native VLAN and allowed VLANs.")
Q(A,"2.2","What happens if the native VLAN differs on the two ends of a trunk?",
 "A mismatch is reported and frames land in the wrong VLAN",[("The trunk becomes an access port","The trunk stays up."),("STP is disabled","STP is not disabled."),("Nothing at all","Mismatches cause warnings and errors.")],
 "CDP and STP report native VLAN mismatches and security risks arise.")
Q(A,"2.2","Which command restricts a trunk to carry only VLANs 10 and 20?",
 "switchport trunk allowed vlan 10,20",[("switchport access vlan 10,20","This is for access ports."),("vlan allowed 10,20","This is not valid."),("switchport trunk native vlan 10,20","This sets one native VLAN.")],
 "Limiting allowed VLANs reduces exposure.")
# ===== 2.3 Discovery protocols =====
Q(A,"2.3","Which command shows directly connected Cisco devices discovered by CDP?",
 "show cdp neighbors",[("show lldp","This is for LLDP."),("show arp","This shows IP and MAC mappings."),("show version","This shows platform information.")],
 "CDP is a Cisco-proprietary Layer 2 discovery protocol.")
Q(A,"2.3","Which discovery protocol is vendor neutral?",
 "LLDP",[("CDP","This is Cisco proprietary."),("VTP","This distributes VLAN information."),("DTP","This negotiates trunking.")],
 "LLDP (IEEE 802.1AB) works across vendors.")
Q(A,"2.3","Which command enables LLDP globally on a Cisco device?",
 "lldp run",[("cdp run","This enables CDP."),("lldp enable","This is not the Cisco global command."),("enable lldp","This is not valid.")],
 "Use lldp run in global configuration mode.")
Q(A,"2.3","What type of information does CDP typically provide about neighbours?",
 "Device ID, platform and ports",[("Passwords and encryption keys","CDP does not share these."),("Full routing tables and ARP caches","CDP does not share these."),("User account names and group lists","CDP does not share these.")],
 "CDP advertises device ID, capabilities, platform and port.")
# ===== 2.4 EtherChannel =====
Q(A,"2.4","Which protocol is the IEEE standard for negotiating EtherChannel?",
 "LACP",[("PAgP","This is Cisco proprietary."),("STP","This prevents loops."),("VTP","This distributes VLANs.")],
 "LACP (802.3ad/802.1AX) bundles links across vendors.")
Q(A,"2.4","Which LACP modes will successfully form an EtherChannel?",
 "Active and passive, or active and active",[("Passive and passive","Neither side initiates."),("On and active","On does not negotiate."),("Auto and desirable","This is PAgP.")],
 "At least one side must be active for LACP to negotiate.")
Q(A,"2.4","Which command bundles interfaces into a Layer 2 EtherChannel using LACP?",
 "channel-group 1 mode active",[("channel-protocol pagp","This selects PAgP."),("port-channel 1 trunk","This is not valid."),("etherchannel on 1","This is not valid.")],
 "Interfaces join a channel group; the Port-channel interface is created.")
Q(A,"2.4","What is a benefit of EtherChannel?",
 "Combined bandwidth and link redundancy",[("Longer cable distance","This is unrelated."),("Wireless coverage","This is unrelated."),("Faster DHCP","This is unrelated.")],
 "STP treats the bundle as a single logical link.")
Q(A,"2.4","Which command verifies the state and members of EtherChannels?",
 "show etherchannel summary",[("show interfaces status","This shows port status."),("show ip route","This shows routes."),("show vlan","This lists VLANs.")],
 "The summary lists port-channel flags and member ports.")
# ===== 2.5 Rapid PVST+ =====
Q(A,"2.5","How is the root bridge elected in STP?",
 "The switch with the lowest bridge ID",[("The switch with the highest MAC address","The lowest wins."),("The switch with the most ports","Port count is irrelevant."),("The switch with the newest IOS","IOS version is irrelevant.")],
 "Bridge ID is priority plus MAC; lower is better.")
Q(A,"2.5","What is the default STP bridge priority on Cisco switches?",
 "32768",[("4096","This is a valid but non-default value."),("0","This is the lowest."),("65535","This is not a valid priority.")],
 "The default is 32768 plus the VLAN ID in PVST+.")
Q(A,"2.5","Which port role forwards traffic toward the root bridge from a non-root switch?",
 "Root port",[("Designated port","This forwards away from the root on a segment."),("Alternate port","This provides a backup path."),("Disabled port","This is administratively down.")],
 "Each non-root switch selects one root port with the lowest path cost to the root.")
Q(A,"2.5","Which feature allows an access port to go directly to forwarding and is used on ports connected to end hosts?",
 "PortFast",[("BPDU filter","This stops BPDUs."),("Root guard","This protects root placement."),("UplinkFast","This speeds convergence on uplinks.")],
 "PortFast skips listening and learning states on edge ports.")
Q(A,"2.5","What does BPDU Guard do on a PortFast port?",
 "Places the port in err-disabled if a BPDU is received",[("Forwards BPDUs faster","It does not forward them."),("Blocks all traffic permanently","It reacts only to BPDUs."),("Changes the root bridge","It does not change the root.")],
 "BPDU Guard protects the topology from unexpected switches.")
Q(A,"2.5","Which STP variant provides faster convergence than 802.1D?",
 "Rapid PVST+",[("PVST","This is the slower per-VLAN version."),("CST only","This is a single instance."),("VTP","This is not STP.")],
 "Rapid PVST+ uses 802.1w per VLAN.")
# ===== 2.6 Wireless architectures =====
Q(A,"2.6","In which AP mode does the AP operate independently with no controller?",
 "Autonomous",[("Lightweight","This needs a controller."),("Local","This is a controller-based mode."),("Bridge","This is for point-to-point links.")],
 "Autonomous APs are configured individually.")
Q(A,"2.6","Which AP mode is used to monitor the RF environment and detect rogue devices without serving clients?",
 "Monitor",[("Local","This serves clients."),("FlexConnect","This switches traffic locally at branches."),("Sniffer","This captures packets for analysis.")],
 "Monitor mode scans channels for IDS and location services.")
Q(A,"2.6","Which protocol do lightweight APs use to tunnel to a WLC?",
 "CAPWAP",[("LACP","This bundles links."),("VTP","This distributes VLAN info."),("DTP","This negotiates trunking.")],
 "CAPWAP carries control and data between APs and WLCs.")
Q(A,"2.6","Which AP mode allows a branch AP to switch client traffic locally if the WAN link to the WLC fails?",
 "FlexConnect",[("Local","This tunnels traffic to the WLC."),("Monitor","This does not serve clients."),("Rogue detector","This detects rogue devices.")],
 "FlexConnect supports local switching and survives WAN failures.")
# ===== 2.7 / 2.8 / 2.9 =====
Q(A,"2.7","Which switch port type does a lightweight AP typically connect to?",
 "An access port in the AP management VLAN",[("A trunk port only","FlexConnect may use trunks."),("A console port","This is for management."),("An unused shutdown port","The AP needs power and connectivity.")],
 "Local-mode APs usually connect to access ports; PoE supplies power.")
Q(A,"2.8","Which method provides secure remote command-line access to a switch?",
 "SSH",[("Telnet","This is unencrypted."),("TFTP","This is for file transfer."),("HTTP","This is unencrypted web access.")],
 "SSH encrypts management sessions.")
Q(A,"2.8","Which command sets a password required for privileged EXEC mode and stores it hashed?",
 "enable secret",[("enable password","This stores in clear text by default."),("line vty 0 4","This enters line configuration."),("service password-encryption","This weakly obscures passwords.")],
 "enable secret uses a stronger hash than enable password.")
Q(A,"2.9","In the WLC GUI, which setting enables a WLAN so clients can connect?",
 "Setting the WLAN status to Enabled",[("Disabling the interface","This blocks clients."),("Changing the controller hostname","This does not enable the WLAN."),("Lowering the AP count","This does not enable the WLAN.")],
 "A WLAN must have its status enabled and be mapped to an interface.")
Q(A,"2.9","Which WLAN setting maps wireless clients to a particular VLAN on the controller?",
 "Interface or VLAN mapping",[("The SSID broadcast","This controls name visibility."),("QoS profile","This sets priority."),("Channel width","This is an RF setting.")],
 "Each WLAN is bound to a dynamic interface that corresponds to a VLAN.")
