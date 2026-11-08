"""CCNA round 11: the objectives with the fewest long-scenario questions (WLAN GUI, SSH, DHCP relay, syslog, SNMP, NTP, controllers, automation, virtualization, IPv4/IPv6 address types, wireless security, password and device access, JSON, topologies). Original. Wrong options are 'text|reason'."""
from qlib import Q,M
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
def X(dom,obj,q,cs,w,why):
    M(dom,obj,q,cs,[tuple(t.split("|",1)) for t in w],why)
F="Fundamentals";A="Access";C="Connectivity";V="Services";N="Net-Security";U="Automation"
# ---- 5.10 WLAN with WPA2-PSK in the GUI
S(N,"5.10","An engineer creates a new WLAN in the controller GUI for a small office. Staff will share one passphrase and the security must be WPA2 with AES. Which Layer 2 security setting BEST fits?",
 "WPA2 with PSK and AES (CCMP)",["WPA2 Enterprise with 802.1X|It needs a RADIUS server instead of a shared passphrase.","Open authentication with MAC filtering|It does not encrypt traffic.","WEP with a 40-bit key|It is obsolete and easy to break."],
 "WPA2-Personal uses a pre-shared key with AES-CCMP encryption.")
S(N,"5.10","After a WLAN was created with WPA2-PSK, a client sees the SSID with a strong signal but cannot join. The passphrase was typed correctly. Which controller setting should be checked FIRST?",
 "The WLAN status and its Layer 2 security type",["Only the AP transmit power|Weak power reduces range, it does not block association at a strong signal.","The NTP server address|Time sync does not affect joining.","The native VLAN on the router|It is unrelated to association."],
 "A disabled WLAN or a security type that differs from what the client expects stops association.")
S(N,"5.10","The WPA2-PSK passphrase of a company WLAN was shared with former contractors. Which action BEST limits the risk?",
 "Rotate the passphrase for current users",["Hide the SSID|Anyone who knows the passphrase can still join.","Change only the SSID name|The old passphrase may still work on the same WLAN settings.","Increase the AP transmit power|It does nothing about who can join."],
 "A shared key must be rotated when it is no longer secret.")
# ---- 2.9 Interpreting the WLAN GUI
S(A,"2.9","A WLAN profile 'Guests' is enabled with SSID CorpGuest and security WPA2-PSK, mapped to the dynamic interface 'staff-vlan'. Guests connect but receive addresses from the staff subnet. Which setting is MOST likely wrong?",
 "The interface (VLAN) mapped to the WLAN",["The SSID name|Names do not decide which subnet clients land in.","The security type|It affects joining, not the subnet.","The AP model|It does not map clients to VLANs."],
 "The WLAN-to-interface mapping decides which VLAN and subnet clients use.")
S(A,"2.9","Which controller GUI setting controls whether the SSID name is advertised in beacon frames?",
 "Broadcast SSID",["Admin status|It enables or disables the whole WLAN.","Radio policy|It selects the allowed bands.","Session timeout|It controls how long a client stays connected."],
 "Turning off broadcast SSID hides the name from passive scans but is not real security.")
S(A,"2.9","A WLAN is configured on the controller, yet clients on 5 GHz cannot see it while 2.4 GHz clients can. Which WLAN setting should be reviewed?",
 "The radio policy (which bands the WLAN uses)",["The WPA2 encryption type|It would block joining, not visibility.","The SNMP community string|It is unrelated to client access.","The DHCP server override|It affects addressing, not visibility."],
 "The radio policy limits the WLAN to certain bands.")
S(A,"2.9","A WLAN is mapped to the controller's management interface. Why is this usually discouraged?",
 "User traffic would share the network used to manage the controller",["The WLAN would stop broadcasting|Broadcasting is unrelated.","APs could no longer join the controller|Joining is not affected by this mapping.","Clients would lose 5 GHz support|Bands are unrelated."],
 "User VLANs should be separate from management for security and clarity.")
# ---- 4.8 SSH
S(V,"4.8","An engineer must enable SSH on a new router named R1 that has no domain name. Which command must be entered BEFORE generating the RSA keys?",
 "ip domain-name",["line vty 0 15|It can be done after the keys exist.","enable secret|It sets the privileged password only.","ip ssh version 2|It can be entered after the keys exist."],
 "RSA keys need a hostname and a domain name to form the key name.")
S(V,"4.8","SSH works, but the vty lines still accept Telnet. Which configuration allows ONLY SSH on the vty lines?",
 "transport input ssh on the vty lines",["ip ssh version 2 alone|It selects the SSH version, not the allowed protocols.","no ip http server|It affects the web interface.","login local on the console|It affects the console line."],
 "transport input controls which protocols the lines accept.")
S(V,"4.8","Which command shows the enabled SSH version and the authentication timeout on a router?",
 "show ip ssh",["show ip interface brief|It shows interface status.","show users|It lists active sessions, not the SSH settings.","show version|It shows software and hardware details."],
 "show ip ssh summarises the SSH server settings.")
S(V,"4.8","Telnet works but SSH attempts are refused, and show ip ssh reports SSH disabled. Which step is MOST likely missing?",
 "Generating the RSA key pair",["Setting the clock|It does not enable SSH.","Configuring a login banner|It is cosmetic.","Enabling IP routing|It is unrelated to the SSH server."],
 "The SSH server stays disabled until an RSA key pair exists.")
# ---- 6.1 Automation impact
S(U,"6.1","A team edits the same VLAN on 80 switches by hand and occasionally misses devices. Which benefit of automation BEST addresses this problem?",
 "Consistent, repeatable configuration across devices",["Removing the need for network knowledge|Engineers must still design and verify.","Guaranteeing there will be no outages|Automation can also spread mistakes.","Replacing all physical cabling|It does not change cabling."],
 "Automation applies the same change the same way everywhere.")
S(U,"6.1","A change must be applied to 300 devices overnight within a short window. Which automation advantage MOST directly helps?",
 "Speed and scale of deployment",["Cheaper cabling|It is unrelated.","Automatic redesign of the topology|Tools apply what you define.","Removal of the need for testing|Testing is still needed."],
 "Automation lets one change run on many devices quickly.")
S(U,"6.1","Which is a RISK of automating configuration changes without testing them first?",
 "A faulty change can spread to many devices very quickly",["Changes take much longer to roll out|Automation is faster, not slower.","More typing mistakes per device|Scripts reduce manual typing errors.","Less ability to repeat a change|Repeatability improves."],
 "Speed cuts both ways: bad changes also propagate fast.")
# ---- 1.7 Private IPv4
S(F,"1.7","A company uses 172.31.200.5 on internal hosts with no NAT. A technician says it is a private address. Is that correct?",
 "Yes, 172.16.0.0 through 172.31.255.255 is private",["No, only 172.16.0.0/16 is private|The private block is 172.16.0.0/12.","No, private space starts at 192.168|There are three private ranges.","Yes, all of 172.0.0.0/8 is private|Only 172.16 to 172.31 is."],
 "RFC 1918 reserves 172.16.0.0/12, which ends at 172.31.255.255.")
S(F,"1.7","Which of these addresses is NOT a private IPv4 address?",
 "172.32.1.1",["10.255.255.254|It is inside 10.0.0.0/8, which is private.","192.168.100.1|It is inside 192.168.0.0/16, which is private.","172.20.5.9|It is inside 172.16.0.0/12, which is private."],
 "172.32.0.0 is outside the 172.16.0.0/12 private block.")
S(F,"1.7","Hosts addressed from 10.10.0.0/16 need to reach the internet. Which technology lets many private hosts share public addresses?",
 "NAT with port translation (PAT)",["DHCP snooping|It protects DHCP, it does not translate.","Spanning Tree Protocol|It prevents loops.","VLAN trunking|It carries VLANs between switches."],
 "Private addresses are not routable on the internet, so NAT translates them.")
# ---- 1.9 IPv6 address types
S(F,"1.9","An interface shows an address beginning FE80::. What type of address is it and where is it used?",
 "Link-local, used only on the local link",["Global unicast, routable on the internet|Global unicast starts with 2000::/3.","Unique local, routable inside an organization|Unique local starts with FC00::/7.","Multicast, sent to a group|Multicast starts with FF00::/8."],
 "FE80::/10 addresses are link-local and not forwarded by routers.")
S(F,"1.9","A designer wants IPv6 addresses that work inside the company but are never routed on the public internet. Which address type fits?",
 "Unique local addresses",["Global unicast addresses|They are routable on the internet.","Link-local addresses|They work only on one link, not across the company.","Multicast addresses|They address groups, not individual hosts."],
 "Unique local addresses (FC00::/7) are the private-style range for IPv6.")
S(F,"1.9","A host sends a packet to FF02::1. Which devices receive it?",
 "All IPv6 nodes on the local link",["All routers on the local link|That group is FF02::2.","Only the DHCP server|No such group exists.","Every host on the internet|Link-local multicast stays on the link."],
 "FF02::1 is the all-nodes link-local multicast group.")
# ---- 2.7 Physical connections of WLAN components
S(A,"2.7","A lightweight AP must join the wired network and receive power over the same cable. Which connection BEST supports this?",
 "An Ethernet cable to a PoE switch port",["A console cable to the switch|It is for management, not data or power.","A fibre uplink without power injection|Fibre cannot carry power.","A crossover cable to a PC|It neither powers the AP nor reaches the network."],
 "Power over Ethernet supplies power and data on one cable.")
S(A,"2.7","A lightweight AP in local mode connects to a switch. How should the switch port be configured?",
 "As an access port in the AP management VLAN",["As an 802.1Q trunk carrying every VLAN|Local mode tunnels user traffic to the controller over CAPWAP.","As a routed port with no VLAN|The AP needs a VLAN-based address.","As an EtherChannel with the controller|The AP has one link."],
 "In local mode the AP only needs its management VLAN because client traffic rides the CAPWAP tunnel.")
S(A,"2.7","Which device terminates the CAPWAP tunnels from lightweight access points?",
 "The wireless LAN controller",["The access layer switch|It forwards the tunnel packets only.","The DHCP server|It only assigns addresses.","The edge firewall|It does not terminate the tunnels."],
 "CAPWAP runs between each AP and the controller.")
# ---- 4.6 DHCP client and relay
S(V,"4.6","Clients in VLAN 20 cannot get addresses. The DHCP server is on another subnet and the router interface for VLAN 20 has no relay. Which interface command is BEST?",
 "ip helper-address on the interface",["ip dhcp pool VLAN20|It creates a pool on this router and does not relay.","ip address dhcp|It makes the interface itself a DHCP client.","ip nat inside|It marks an interface for NAT."],
 "DHCP discovers are broadcasts, so a relay forwards them to the server as unicast.")
S(V,"4.6","Which interface command makes a router interface obtain its IPv4 address from a DHCP server?",
 "ip address dhcp",["ip helper-address|It relays client broadcasts.","ip dhcp pool|It defines a server pool.","ip dhcp snooping|It protects against rogue servers."],
 "ip address dhcp turns the interface into a DHCP client.")
S(V,"4.6","A PC shows the address 169.254.33.8 and no default gateway. Which conclusion is MOST likely?",
 "The PC received no reply from a DHCP server",["The DHCP server assigned a reserved address|Reserved leases are normal addresses.","DNS failed to resolve a name|DNS does not assign addresses.","The default gateway is down|The PC would still keep its leased address."],
 "169.254.0.0/16 is the automatic link-local range used when DHCP fails.")
# ---- 6.4 AI and ML
S(U,"6.4","A tool studies months of interface error counters to predict which link will fail soon. Which type of AI is this?",
 "Predictive AI",["Generative AI|It creates new content.","A static threshold alarm|It does not learn from history.","A manual audit|It involves no model."],
 "Predictive models use historical data to forecast events.")
S(U,"6.4","An engineer asks an assistant to draft a configuration template for new branch routers. Which type of AI produces this output?",
 "Generative AI",["Predictive AI|It forecasts outcomes.","A rule-based script|It follows fixed rules.","A packet capture tool|It records traffic."],
 "Generative AI creates new text or code from prompts.")
S(U,"6.4","A team hesitates to paste production device configurations into a public AI assistant. What is the MAIN concern?",
 "Sensitive details such as credentials or topology could leak",["The assistant slows the router|It does not touch the router.","The configuration will stop working|Pasting does not change devices.","The assistant needs more VLANs|It is unrelated."],
 "Anything pasted into an external service leaves your control.")
# ---- 4.5 Syslog
S(V,"4.5","An engineer wants messages of severity warning (4) and more severe to be sent to a syslog server. Which command sets that level?",
 "logging trap warnings",["logging buffered 4096|It stores messages locally in RAM.","logging console informational|It affects only the console.","service timestamps log datetime|It adds timestamps to messages."],
 "logging trap sets the severity sent to remote syslog servers.")
S(V,"4.5","Which syslog level name matches severity number 3?",
 "Errors",["Warnings|That is level 4.","Alerts|That is level 1.","Notifications|That is level 5."],
 "Levels run 0 emergencies, 1 alerts, 2 critical, 3 errors, 4 warnings, 5 notifications, 6 informational, 7 debugging.")
S(V,"4.5","In a syslog message, what does the facility identify?",
 "The category or source of the message",["The severity of the message|That is the level.","The destination server address|That is configured separately.","The time the message was created|That is the timestamp."],
 "Facility describes the type of process that generated the message.")
# ---- 6.3 Controller-based architecture
S(U,"6.3","In a software-defined design a controller pushes policy to switches and routers. Which interface does it use to talk to the devices?",
 "The southbound API",["The northbound API|It connects applications to the controller.","An east-west API|It links controllers to each other.","The console port|It is a local management port."],
 "Southbound APIs carry instructions from the controller down to the devices.")
S(U,"6.3","A network application asks the controller for a new path using a REST call. Which interface does it use?",
 "The northbound API",["The southbound API|It faces the devices.","The management plane|It is not an API.","The data plane|It forwards traffic."],
 "Northbound APIs expose controller functions to applications.")
S(U,"6.3","Which plane does an SDN controller centralise?",
 "The control plane",["The data plane|Forwarding stays on the devices.","The physical plane|It is not a network plane.","The power plane|It is not a network plane."],
 "The controller makes decisions centrally while devices keep forwarding.")
# ---- 1.12 Virtualization
S(F,"1.12","A company runs several virtual servers on one physical host that share CPU and memory. Which software layer allocates the resources?",
 "The hypervisor",["The default gateway|It routes traffic.","The DHCP server|It assigns addresses.","The spanning tree root|It prevents loops."],
 "The hypervisor creates and manages virtual machines on a host.")
S(F,"1.12","Which hypervisor type runs directly on the server hardware with no host operating system?",
 "Type 1",["Type 2|It runs on top of a host operating system.","A container engine|It shares the host kernel.","A virtual switch|It connects virtual machines."],
 "Type 1 hypervisors run on bare metal and are common in data centres.")
S(F,"1.12","A developer wants lightweight, isolated application environments that share the host kernel and start in seconds. Which technology fits?",
 "Containers",["Full virtual machines|Each has its own guest operating system and starts slowly.","Bare-metal servers|They are physical machines.","VLANs|They segment networks."],
 "Containers package apps on a shared kernel and are lighter than virtual machines.")
S(F,"1.12","Which component connects the virtual NICs of virtual machines to the physical network?",
 "A virtual switch with an uplink NIC",["A console server|It provides serial access.","A DHCP relay|It forwards DHCP requests.","A load balancer only|It spreads traffic between servers."],
 "Virtual switches inside the host link VMs to each other and to the uplink.")
# ---- 5.9 Wireless security protocols
S(N,"5.9","Which wireless security protocol replaces the PSK exchange with SAE and adds forward secrecy for personal networks?",
 "WPA3-Personal",["WPA2-Personal|It uses the PSK four-way handshake.","WEP|It is obsolete.","WPA with TKIP|It is the older generation."],
 "WPA3-Personal uses Simultaneous Authentication of Equals.")
S(N,"5.9","A security review says a WLAN must use the encryption defined for WPA2 and not the older TKIP. Which setting should be selected?",
 "AES with CCMP",["TKIP with RC4|It is the older method the review rejects.","WEP with a long key|It is obsolete.","DES|It is not used for Wi-Fi."],
 "WPA2 mandates AES-CCMP; TKIP belongs to the original WPA.")
S(N,"5.9","A company needs per-user authentication with credentials or certificates for employees on Wi-Fi. Which choice BEST fits?",
 "WPA2 or WPA3 Enterprise with 802.1X",["WPA2-Personal|It uses one shared key.","Open network with a captive portal only|It does not encrypt traffic.","WEP|It is obsolete and has no per-user keys."],
 "Enterprise mode authenticates each user through an authentication server.")
# ---- 6.2 Traditional vs controller-based
S(U,"6.2","Each device in a traditional network holds its own control plane. Which is a major operational difference in a controller-based design?",
 "Policy and configuration can be pushed from one central point",["Every switch needs its own full configuration by hand|That describes the traditional approach.","Routers no longer forward packets|Devices still forward traffic.","Cabling is replaced by wireless links|It does not change the media."],
 "Controllers centralise intent and configuration.")
S(U,"6.2","Which problem is MORE common in traditional networks than in controller-based ones?",
 "Configuration drift because each device is managed separately",["A single controller outage stopping all forwarding|Devices keep forwarding.","Mandatory use of REST APIs|Traditional gear is managed by CLI.","Fewer devices to configure|The number of devices is unchanged."],
 "Managing each device by hand makes configurations diverge.")
S(U,"6.2","In an SDN design, what does the data plane keep doing on the network devices?",
 "Forwarding traffic",["Deciding policy for the whole network|The controller does that.","Storing the global topology|The controller does that.","Running the northbound API|The controller exposes that."],
 "The data plane forwards packets based on decisions made elsewhere.")
# ---- 4.4 SNMP
S(V,"4.4","A management station polls a router for interface counters. Which SNMP component on the router answers the request?",
 "The SNMP agent",["The MIB browser|It runs on the manager.","The trap receiver|It runs on the manager.","The syslog server|It is a different service."],
 "The agent holds management data and responds to the manager.")
S(V,"4.4","A new standard requires SNMP monitoring with user authentication and encrypted payloads. Which version must be deployed?",
 "SNMPv3",["SNMPv1|It uses clear-text community strings.","SNMPv2c|It still uses clear-text community strings.","SNMP over Telnet|It is not an SNMP version."],
 "Only SNMPv3 adds user-based authentication and privacy.")
S(V,"4.4","A router sends an unsolicited message to the management station when an interface goes down. What is this message called?",
 "An SNMP trap",["An SNMP get request|It is sent by the manager.","An SNMP set request|It changes values from the manager.","A syslog facility|It is a category label."],
 "Traps are agent-initiated notifications.")
S(V,"4.4","A network uses SNMPv2c with the community string 'public'. What is the main risk?",
 "Anyone who guesses the string can read device data",["Data is encrypted with a weak key|v2c does not encrypt.","The agent stops replying to polls|It continues to reply.","Traps are blocked|Traps are unaffected."],
 "Community strings act like clear-text passwords.")
# ---- 5.2 Security program elements
S(N,"5.2","Management wants employees to recognise phishing emails and report them. Which security program element is this?",
 "User awareness and training",["Physical access control|It protects buildings and rooms.","Penetration testing|It tests defences.","Intrusion prevention|It blocks network attacks."],
 "Awareness programs teach people to spot and report threats.")
S(N,"5.2","Visitors to a data centre must sign in, wear badges and be escorted. Which program element does this represent?",
 "Physical access control",["User awareness|It educates staff.","Password policy|It governs credentials.","VPN access|It protects remote connections."],
 "Controls on who can enter a space are physical access controls.")
# ---- 5.4 Password policy
S(N,"5.4","An administrator wants to stop users from reusing their last ten passwords. Which policy element does this?",
 "Password history",["Complexity requirements|They control character types.","Account lockout threshold|It controls failed attempts.","Minimum password age|It limits how soon a password can be changed again."],
 "History remembers past passwords so they cannot be reused.")
S(N,"5.4","Several accounts are locked after repeated wrong attempts. Which setting controls this behaviour?",
 "The account lockout threshold",["Password history|It blocks reuse.","Complexity|It controls password content.","Maximum password age|It controls expiry."],
 "The threshold sets how many failures trigger a lock.")
S(N,"5.4","Which policy element BEST prevents users from choosing a password such as 123456?",
 "Length and complexity rules",["Account lockout|It limits guessing but not weak choices.","Password history|It prevents reuse only.","A login banner|It displays a message."],
 "Length and complexity rules reject weak passwords.")
# ---- 1.2 Topologies
S(F,"1.2","In a campus design, which layer aggregates the access switches and applies policy?",
 "The distribution layer",["The access layer|It connects end devices.","The core layer|It provides fast backbone transport.","The WAN edge|It connects to external networks."],
 "Distribution switches aggregate access switches and enforce policy.")
S(F,"1.2","A medium-sized site combines the core and distribution functions on the same switches. Which design is this?",
 "A two-tier (collapsed core) design",["A three-tier design|It uses separate core and distribution layers.","A spine-leaf design|It is used in data centres.","A full-mesh WAN|It links sites, not layers."],
 "Collapsed core merges two layers to save cost.")
S(F,"1.2","Every leaf switch connects to every spine switch in a topology. In which environment is this MOST common?",
 "A data centre",["A small home network|It rarely needs this design.","A branch office WAN|Branches use hub-and-spoke or similar.","A wireless site survey|It is not a topology."],
 "Spine-leaf gives predictable paths between servers.")
S(F,"1.2","Branch offices connect only to a central site and not to each other. Which WAN topology is this?",
 "Hub-and-spoke",["Full mesh|Every site connects to every other site.","Partial mesh|Some sites interconnect.","Point-to-point|It joins only two sites."],
 "Hub-and-spoke routes branch traffic through the hub.")
# ---- 1.10 Client IP parameters
S(F,"1.10","Which Windows command shows the DHCP server address and the DNS servers in use?",
 "ipconfig /all",["ipconfig|It shows only the basic address details.","netstat -r|It prints the routing table.","arp -a|It lists the ARP cache."],
 "ipconfig /all lists detailed adapter settings.")
S(F,"1.10","Which Linux command replaces ifconfig for showing interface addresses?",
 "ip addr",["ip route|It shows routes.","ping|It tests reachability.","nslookup|It queries DNS."],
 "ip addr displays and manages interface addresses.")
S(F,"1.10","A PC has the correct address and mask but cannot reach any other subnet. Which parameter is MOST likely wrong or missing?",
 "The default gateway",["The hostname|It does not affect routing.","The DNS suffix|It affects name resolution only.","The MAC address|It is burned in and not set by hand."],
 "Traffic for other subnets goes to the default gateway.")
# ---- 5.3 Device access control
S(N,"5.3","Which vty line configuration requires a username and password from the local database?",
 "login local, with usernames configured",["login|It uses the password set on the line.","no login|It removes authentication.","transport input telnet|It selects the protocol, not the authentication."],
 "login local checks the local username database.")
S(N,"5.3","Passwords in the running configuration appear in clear text. Which command masks them with a weak, reversible encryption?",
 "service password-encryption",["enable secret|It hashes only the privileged EXEC password.","crypto key generate rsa|It creates keys for SSH.","ip ssh version 2|It selects the SSH version."],
 "service password-encryption obscures stored line and user passwords.")
S(N,"5.3","Which command provides the stronger protection for the privileged EXEC password?",
 "enable secret",["enable password|It stores the password in a weak form.","username privilege 15|It sets a user privilege level.","line console 0|It enters console configuration."],
 "enable secret stores a salted hash and takes precedence over enable password.")
# ---- 6.7 JSON
J1='{"interface":{"name":"Gi0/1","enabled":true,"mtu":1500,"ips":["10.1.1.1","10.1.1.2"]}}'
S(U,"6.7","How many IP addresses are in the 'ips' list of this JSON?\n```\n"+J1+"\n```",
 "Two",["One|The list holds two elements.","Four|There are only two strings.","None|The list is not empty."],
 "The 'ips' value is an array with two strings.")
S(U,"6.7","In the JSON above, what is the data type of the value of 'enabled'?\n```\n"+J1+"\n```",
 "Boolean",["String|It has no quotation marks.","Number|It is true, not a numeral.","Array|It has no brackets."],
 "true and false without quotes are Boolean values.")
S(U,"6.7","Which JSON structure is enclosed in square brackets?",
 "An array (ordered list)",["An object of key-value pairs|Objects use braces.","A comment|JSON has no comments.","A string|Strings use double quotes."],
 "Arrays use square brackets and objects use braces.")
# ---- 2.6 AP modes
S(A,"2.6","An AP at a remote site must keep switching client traffic locally if the WAN link to the controller fails. Which AP mode is designed for this?",
 "FlexConnect",["Local mode|It tunnels client traffic to the controller.","Monitor mode|It does not serve clients.","Sniffer mode|It captures traffic for analysis."],
 "FlexConnect can switch traffic locally at the branch.")
S(A,"2.6","An AP is dedicated to scanning the air for rogue devices and does not serve clients. Which mode is it in?",
 "Monitor mode",["Local mode|It serves clients.","FlexConnect|It serves clients.","Bridge mode|It links remote networks."],
 "Monitor mode APs only listen.")
# ---- 2.8 Management access
S(A,"2.8","Which management protocol sends usernames and passwords in clear text?",
 "Telnet",["SSH|It encrypts the session.","HTTPS|It encrypts the session.","SNMPv3|It authenticates and encrypts."],
 "Telnet has no encryption, so SSH should replace it.")
S(A,"2.8","An administrator wants secure web-based management of a switch. Which should be enabled?",
 "HTTPS",["HTTP|It sends data in clear text.","Telnet|It is a clear-text CLI protocol.","TFTP|It transfers files without security."],
 "HTTPS protects the web session with TLS.")
# ---- 1.1 Network components
S(F,"1.1","Which device forwards frames within a VLAN based on destination MAC addresses?",
 "A Layer 2 switch",["A hub|It repeats frames to every port.","A router|It forwards by IP address between networks.","A firewall only|It filters traffic by policy."],
 "Switches learn MAC addresses and forward frames to the right port.")
S(F,"1.1","Which perimeter device combines stateful filtering with application awareness and an intrusion prevention engine?",
 "A next-generation firewall",["A Layer 2 switch|It forwards frames only.","A wireless access point|It provides radio access.","A hub|It repeats signals."],
 "NGFWs add application and threat inspection to stateful filtering.")
# ---- 5.5 IPsec
S(N,"5.5","A site-to-site tunnel must hide the original source and destination addresses of the protected traffic. Which IPsec mode should be used?",
 "Tunnel mode",["Transport mode|It keeps the original IP header visible.","Main mode|It is an IKE exchange style, not an IPsec mode.","Aggressive mode|It is an IKE exchange style, not an IPsec mode."],
 "Tunnel mode encapsulates the whole original packet inside a new IP header.")
S(N,"5.5","What is the purpose of IKE in an IPsec VPN?",
 "To negotiate and establish the security associations",["To compress the data|It does not compress.","To translate private addresses|NAT does that.","To assign client IP addresses by DHCP|It negotiates security parameters."],
 "IKE sets up the keys and policy used by IPsec.")
# ---- 1.11 Wireless principles
S(F,"1.11","Which set lists the non-overlapping channels in the 2.4 GHz band?",
 "Channels 1, 6 and 11",["Channels 1, 2 and 3|They overlap heavily.","Channels 4, 8 and 12|They overlap.","Channels 36, 40 and 44|They are 5 GHz channels."],
 "Only channels 1, 6 and 11 avoid overlap in common 2.4 GHz plans.")
S(F,"1.11","Compared with 2.4 GHz, which statement about 5 GHz is TRUE?",
 "It offers more channels but a shorter range",["It travels farther through walls|Higher frequencies attenuate more.","It has fewer channels|It has more.","It is less affected by interference from other bands|The statement does not hold in general."],
 "Higher frequencies give more channels and less range.")
# ---- 4.2 NTP
S(V,"4.2","Which command makes a router an NTP client of the server 10.0.0.1?",
 "ntp server 10.0.0.1",["ntp master 10.0.0.1|It makes the router a time source.","clock set 10.0.0.1|It sets the time manually.","ntp peer only|It needs an address and is for symmetric mode."],
 "ntp server points the device at an upstream time source.")
S(V,"4.2","Which command verifies that a router has synchronised with its NTP server?",
 "show ntp associations",["show clock detail only|It shows time but not the associations.","show ip route|It shows routes.","show version|It shows software details."],
 "show ntp associations lists servers and sync status.")
# ---- 5.1 Key security concepts
S(N,"5.1","A flaw in software that an attacker could use to gain access is called what?",
 "A vulnerability",["An exploit|It is the method used to take advantage of the flaw.","A threat|It is the potential cause of harm.","A mitigation|It reduces risk."],
 "A vulnerability is the weakness itself.")
S(N,"5.1","Code written to take advantage of a vulnerability is called what?",
 "An exploit",["A vulnerability|It is the weakness.","A countermeasure|It reduces risk.","An asset|It is something of value."],
 "An exploit is the technique or code used against a weakness.")
# ---- 1.5 TCP vs UDP
S(F,"1.5","Which protocol is the better fit for real-time voice, and why?",
 "UDP, because low overhead and tolerance for loss suit voice",["TCP, because retransmissions fix late packets|Late retransmitted voice is useless.","TCP, because it guarantees order|Order does not help late voice.","UDP, because it encrypts the payload|UDP does not encrypt."],
 "Real-time media prefers timeliness over retransmission.")
S(F,"1.5","Which TCP feature makes sure data arrives in the right order?",
 "Sequence numbers and acknowledgements",["The source port|It identifies the application.","A checksum only|It detects errors, not order.","Broadcast addressing|TCP is not broadcast."],
 "Sequence numbers let the receiver reassemble segments.")
# ---- 4.9 TFTP/FTP
S(V,"4.9","Which file transfer protocol uses UDP port 69 and has no authentication?",
 "TFTP",["FTP|It uses TCP and logins.","SFTP|It runs over SSH.","SCP|It runs over SSH."],
 "TFTP is simple and unauthenticated, which is why it is used inside trusted networks.")
S(V,"4.9","Which statement about FTP is TRUE?",
 "It uses TCP port 21 for control and sends credentials in clear text",["It uses UDP port 69|That is TFTP.","It encrypts the control channel by default|Plain FTP does not.","It runs inside an SSH tunnel by default|SFTP does that."],
 "Plain FTP is unencrypted; secure alternatives are SFTP and FTPS.")
# ---- choose TWO
X(N,"5.10","Which TWO settings BEST secure a small-office WLAN that uses a shared passphrase? Select TWO.",
 ["WPA2 or WPA3 personal mode with AES","A long, unique passphrase that is rotated when staff leave"],
 ["WEP for older devices|It is obsolete.","Hiding the SSID only|It is not real security.","MAC filtering as the only control|MAC addresses are easily spoofed."],
 "Strong encryption and a well-managed key are the basics for personal mode.")
X(V,"4.6","A DHCP server is on another subnet. Which TWO items are needed so clients in VLAN 20 receive addresses? Select TWO.",
 ["An ip helper-address on the VLAN 20 gateway interface","A pool on the server that covers the VLAN 20 subnet"],
 ["A second default gateway on the clients|It does not deliver DHCP.","Spanning Tree PortFast on the server port|It does not provide the relay.","A DNS server on every switch|It is not required for DHCP."],
 "The relay forwards the broadcast and the server needs a matching pool.")
X(U,"6.1","Which TWO are genuine benefits of network automation? Select TWO.",
 ["Consistent configuration across many devices","Faster rollout of changes"],
 ["No need to test changes|Testing is still required.","Elimination of all outages|Mistakes can still spread.","Automatic hardware replacement|It does not replace devices."],
 "Automation is about consistency and speed, not removing risk.")
X(N,"5.9","Which TWO statements about wireless security are TRUE? Select TWO.",
 ["WPA2 uses AES-CCMP","WPA3-Personal replaces the PSK exchange with SAE"],
 ["WEP is the strongest option|It is obsolete.","TKIP is the encryption used by WPA3|It is not.","Open networks encrypt traffic by default|They do not."],
 "WPA2 uses AES-CCMP and WPA3-Personal introduces SAE.")
X(V,"4.4","Which TWO statements about SNMP are TRUE? Select TWO.",
 ["SNMPv3 supports authentication and encryption","Traps are sent by the agent without being polled"],
 ["SNMPv2c encrypts community strings|It does not.","The manager runs the agent|The agent runs on the device.","Traps are requests from the manager|They come from the agent."],
 "v3 adds security and traps are agent-initiated.")
X(F,"1.9","Which TWO address ranges are NOT routable on the public IPv6 internet? Select TWO.",
 ["FE80::/10 (link-local)","FC00::/7 (unique local)"],
 ["2000::/3 (global unicast)|It is routable.","2400::/12|It is a global unicast block that is routable on the internet.","FF00::/8 as unicast|Multicast is not unicast."],
 "Link-local and unique local addresses are not routed on the internet.")
