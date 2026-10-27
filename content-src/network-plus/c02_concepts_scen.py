from qlib import Q
C="N-Concepts"
Q(C,"1.1","A technician captures a frame and sees source and destination MAC addresses but no IP header yet. Which OSI layer is being examined?",
 "Data link layer",[("Network layer","IP addresses and routing are layer 3."),("Transport layer","Ports and segments are layer 4."),("Session layer","Session control is not a framing layer.")],
 "MAC addressing and frames are layer 2.")
Q(C,"1.1","Two hosts can ping each other but a web page will not load. A firewall rule blocks TCP 443. At which OSI layer does the filter act?",
 "Transport layer",[("Physical layer","The cabling and link are working."),("Data link layer","MAC forwarding is not the issue."),("Presentation layer","Encryption format is not filtered by port number.")],
 "Port numbers belong to the transport layer; ping works because ICMP is allowed.")
Q(C,"1.1","A user's laptop shows a link light but no IP address. Which statement correctly places this fault in the OSI model?",
 "Layers 1 and 2 are up while layer 3 configuration is missing",[("Layer 7 has failed while layers 1 to 3 work","A missing IP address is below the application layer."),("Layer 1 has failed because there is no link","A link light shows the physical layer is working."),("Layer 4 ports are blocked on the laptop","No ports are involved before an address exists.")],
 "A link light means the physical connection works; the missing address is a layer 3 problem such as DHCP.")
Q(C,"1.1","Which statement describes encapsulation as data moves down the OSI model on a sending host?",
 "Each layer adds its own header around the data",[("Each layer removes the header of the layer above it","That describes de-encapsulation on the receiver."),("The data is split into frames before any headers exist","Headers are added at each layer."),("Only the application layer adds a header","Every layer contributes information.")],
 "Encapsulation wraps data with headers (and a trailer at layer 2) at each layer.")
Q(C,"1.2","A company wants employees' web requests to be checked against a category blocklist and cached to save bandwidth. Which device fits best?",
 "Forward proxy server",[("Reverse proxy","A reverse proxy protects servers, not client browsing."),("Layer 2 switch","A switch doesn't inspect web categories."),("VoIP gateway","A gateway handles voice traffic.")],
 "A forward proxy filters and caches outbound client requests.")
Q(C,"1.2","A web application runs on four identical servers. Traffic must be shared among them and failed servers removed from rotation automatically. Which device fits?",
 "Load balancer",[("Layer 2 bridge","A bridge joins segments; it does not distribute requests."),("Media converter","It only changes cable type."),("Wireless LAN controller","It manages access points, not web servers.")],
 "A load balancer distributes requests and uses health checks to remove failed servers.")
Q(C,"1.2","An administrator needs one place to push SSID and security settings to forty access points. What should be deployed?",
 "Wireless LAN controller",[("Network access control server","NAC checks devices, it does not configure radios."),("Reverse proxy","It fronts servers."),("Additional DHCP server","It leases addresses, not wireless settings.")],
 "A WLC manages many lightweight access points centrally.")
Q(C,"1.2","A security team wants a device that sits inline and drops traffic matching known exploit signatures. Which device is this?",
 "Intrusion prevention system",[("Intrusion detection system","An IDS alerts but does not block inline."),("Layer 3 switch","It routes between VLANs."),("Content delivery network","It caches content near users.")],
 "An IPS works inline and can block malicious traffic.")
Q(C,"1.2","Which device would connect a copper Ethernet switch uplink to a fiber run between two buildings?",
 "Media converter",[("Wireless access point","It connects wireless clients."),("Voice gateway","It converts voice signalling."),("Load balancer","It distributes sessions across servers.")],
 "A media converter translates between copper and fiber media.")
Q(C,"1.3","A company needs a private, dedicated, non-Internet link from its data center to a cloud provider for consistent latency. Which option fits?",
 "Direct connect style private circuit",[("Site-to-site VPN over the Internet","It rides the public Internet, so latency varies."),("Client-to-site VPN","It connects individual users."),("Public Wi-Fi tunnel","It's not dedicated.")],
 "A private circuit to the provider offers predictable performance.")
Q(C,"1.3","Cloud servers in a private subnet must download patches but must not accept inbound connections from the Internet. What should be used?",
 "NAT gateway",[("Internet gateway with a public IP on each server","That would allow inbound reachability."),("Load balancer in front of the subnet","It publishes services inbound."),("Transit gateway","It links networks together and doesn't provide outbound NAT.")],
 "A NAT gateway permits outbound-only access for private instances.")
Q(C,"1.3","A business runs its payroll system on its own hardware but uses a provider for its web store. Which cloud model describes this?",
 "Hybrid cloud",[("Public cloud only","Payroll isn't in the public cloud."),("Community cloud","It's shared by similar organizations."),("Private cloud only","The web store uses a provider.")],
 "A mix of private and public resources is hybrid cloud.")
Q(C,"1.3","A startup wants to deploy virtual machines and control the operating system and networking without buying hardware. Which service model applies?",
 "Infrastructure as a Service",[("Software as a Service","SaaS gives a finished application."),("Platform as a Service","PaaS hides the operating system."),("Desktop as a Service","DaaS delivers desktops.")],
 "IaaS provides virtual machines and networks you manage yourself.")
Q(C,"1.4","An administrator must permit secure remote command-line management of a switch and block the unencrypted alternative. Which ports should be allowed and denied?",
 "Allow TCP 22, deny TCP 23",[("Allow TCP 23, deny TCP 22","This is reversed; Telnet is clear text."),("Allow TCP 21, deny TCP 22","21 is FTP control."),("Allow UDP 69, deny TCP 80","These aren't management ports for CLI access.")],
 "SSH uses TCP 22; Telnet uses TCP 23 and sends data in clear text.")
Q(C,"1.4","A mail client must send outgoing mail to the server using an encrypted submission channel. Which port is the standard choice?",
 "TCP 587",[("TCP 110","POP3 retrieves mail."),("TCP 143","IMAP retrieves mail."),("UDP 161","SNMP monitors devices.")],
 "SMTP submission uses TCP 587, normally with STARTTLS.")
Q(C,"1.4","Which protocol and port pair should be allowed so that clients can synchronize their clocks with an internal time server?",
 "UDP 123",[("TCP 123","NTP uses UDP."),("UDP 161","SNMP, not time."),("TCP 389","LDAP, not time.")],
 "NTP uses UDP port 123.")
Q(C,"1.4","A video conference suffers when packets are delayed. Which transport protocol is typically used for the real-time media stream and why?",
 "UDP, because it avoids retransmission delay",[("TCP, because it guarantees ordered delivery","Retransmissions would add delay to real-time media."),("ICMP, because it measures latency","ICMP carries diagnostics, not media."),("TCP, because it has lower overhead","TCP has more overhead.")],
 "Real-time media prefers UDP to avoid waiting for retransmission.")
Q(C,"1.4","A server sends a single stream that only subscribed hosts receive, such as an IPTV channel. Which traffic type is this?",
 "Multicast",[("Unicast","Unicast goes to one host only."),("Broadcast","Broadcast goes to everyone in the domain."),("Anycast","Anycast goes to the nearest of several servers.")],
 "Multicast delivers to a group of interested receivers.")
Q(C,"1.5","A 10 Gbps link must run 300 metres between two buildings with no electrical interference concerns. Which media is most suitable?",
 "Multimode fiber",[("Cat 6a copper","Copper is limited to 100 m."),("Coaxial cable","Coax isn't used for 10 Gbps Ethernet runs."),("Cat 5e copper","It can't reach 300 m.")],
 "Multimode fiber supports 10 Gbps for several hundred metres; copper stops at 100 m.")
Q(C,"1.5","A link must span 40 km between two sites. Which media is required?",
 "Single-mode fiber with long-range optics",[("Multimode fiber with SR optics","Multimode short-reach optics are limited to a few hundred metres."),("Cat 6a with a repeater at each end","Copper Ethernet is limited to 100 m per segment."),("Twinaxial direct attach cable","It is only for a few metres in a rack.")],
 "Long-distance links use single-mode fiber.")
Q(C,"1.5","Which transceiver type would a technician install in a switch port that supports 10 Gbps?",
 "SFP+",[("SFP","SFP is 1 Gbps."),("RJ-11 module","It's a telephone connector."),("GBIC","GBIC is an older 1 Gbps module.")],
 "SFP+ supports 10 Gbps.")
Q(C,"1.5","Cable run goes through the air-handling space above a ceiling. Which cable jacket must be used?",
 "Plenum-rated",[("PVC riser only","It can give off toxic fumes in a fire."),("Outdoor direct-burial","It's meant for underground use."),("Patch cord with a flat jacket","It's not a fire-rating category.")],
 "Plenum-rated cable is required in air-handling spaces.")
Q(C,"1.6","A data center wants predictable low-latency paths where every server-facing switch is one hop from every other. Which design fits?",
 "Spine and leaf",[("Three-tier hierarchy","Traffic may travel up and down tiers."),("Bus topology","A single shared cable isn't used in data centers."),("Hub-and-spoke","It makes the hub a bottleneck.")],
 "Spine and leaf gives consistent hop counts for east-west traffic.")
Q(C,"1.6","A branch office network must keep working if any single link fails, but full mesh is too expensive. Which topology fits?",
 "Partial mesh",[("Bus","One cable failure breaks it."),("Star with one switch","The switch is a single point of failure."),("Ring with one direction only","One break can cut it off.")],
 "A partial mesh provides redundancy at lower cost than a full mesh.")
Q(C,"1.6","Traffic between servers in the same data center is growing faster than traffic leaving it. What is this traffic called?",
 "East-west traffic",[("North-south traffic","This is traffic entering or leaving."),("Out-of-band traffic","It's management traffic on a separate network."),("Broadcast traffic","It's sent to all hosts.")],
 "Server-to-server traffic inside a data center is east-west.")
Q(C,"1.7","A host has the address 169.254.12.7. What does this indicate?",
 "It could not reach a DHCP server and self-assigned an APIPA address",[("It received a valid lease from the DHCP server","DHCP doesn't hand out this range."),("It is using a public Internet address","This is a link-local range."),("It is configured with a loopback address","Loopback is 127.0.0.0/8.")],
 "169.254.0.0/16 is APIPA.")
Q(C,"1.7","How many usable host addresses are available in a /27 subnet?",
 "30",[("32","This includes network and broadcast addresses."),("62","That is a /26."),("14","That is a /28.")],
 "A /27 has 32 addresses; subtract network and broadcast to get 30.")
Q(C,"1.7","Which subnet mask is equal to /26?",
 "255.255.255.192",[("255.255.255.224","That is /27."),("255.255.255.128","That is /25."),("255.255.255.240","That is /28.")],
 "A /26 uses 26 network bits, giving 255.255.255.192.")
Q(C,"1.7","A host at 192.168.10.77/26 needs its network address. What is it?",
 "192.168.10.64",[("192.168.10.0","The /26 blocks are 0, 64, 128 and 192."),("192.168.10.128","It's the next block."),("192.168.10.96","It's not on a /26 boundary.")],
 "Block size 64: 77 falls in the block starting at 64.")
Q(C,"1.7","A department needs 50 hosts. Which is the smallest subnet that fits?",
 "/26",[("/27","Only 30 usable hosts."),("/25","Works but wastes addresses."),("/28","Only 14 usable hosts.")],
 "A /26 gives 62 usable hosts, the smallest block that holds 50.")
Q(C,"1.7","The broadcast address for 10.1.4.0/22 is?",
 "10.1.7.255",[("10.1.4.255","That's the broadcast of the first /24 only."),("10.1.5.255","That ends the second /24."),("10.1.8.255","It's outside the /22 range.")],
 "A /22 spans four /24s, 10.1.4.0 through 10.1.7.255.")
Q(C,"1.8","A company wants to centrally define branch routing policy and steer voice traffic across the best of two Internet links. Which technology fits?",
 "SD-WAN",[("Spanning tree","It prevents layer 2 loops."),("Hub-and-spoke frame relay","It's a legacy WAN technology."),("Port mirroring","It copies traffic for analysis.")],
 "SD-WAN selects paths per application using central policy.")
Q(C,"1.8","A security architect says no user or device should be trusted just because it is on the internal network. Which model is this?",
 "Zero trust",[("Defense by perimeter only","It trusts the internal network."),("Network address translation","It rewrites addresses."),("Flat network design","It has no segmentation.")],
 "Zero trust verifies each request regardless of location.")
Q(C,"1.8","A team stores router and firewall configurations in version control and deploys them with automated pipelines. What is this practice?",
 "Infrastructure as code",[("Out-of-band management","It's a separate management path."),("Manual change window","It's the opposite of automation."),("Spanning tree optimization","It affects layer 2 loops.")],
 "Infrastructure as code defines infrastructure in versioned files.")
Q(C,"1.8","Which plane in software-defined networking is responsible for forwarding packets based on instructions from the controller?",
 "Data plane",[("Control plane","It makes the decisions."),("Management plane","It is for configuration and monitoring."),("Application layer","Not a plane in this model.")],
 "The data plane forwards traffic according to controller decisions.")
