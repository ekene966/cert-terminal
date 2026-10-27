from qlib import Q
N="A1-Net"
# ===== 2.4 Services provided by networked hosts =====
Q(N,"2.4","A company wants one central server to hold user home folders that employees map as network drives. Which server role is this?",
 "File server",[("Print server","It manages shared printers."),("Mail server","It handles email."),("DNS server","It resolves names.")],
 "A file server stores and shares files, with permissions controlling access.")
Q(N,"2.4","An office has twelve users sharing two network printers and wants to queue and track jobs centrally. Which server role fits best?",
 "Print server",[("Web server","It serves web pages."),("Syslog server","It collects logs."),("DHCP server","It leases addresses.")],
 "A print server hosts shared printers, queues jobs and applies permissions.")
Q(N,"2.4","A network administrator wants to centralize device logs from routers, switches and firewalls for troubleshooting. Which server type should be deployed?",
 "Syslog server",[("Web server","It serves pages to browsers."),("Proxy server","It brokers client requests."),("Mail server","It routes email.")],
 "Syslog collects event messages from many devices in one place.")
Q(N,"2.4","Which server provides centralized authentication, authorization and accounting for network access?",
 "AAA server (such as RADIUS or TACACS+)",[("DHCP server","It leases addresses only."),("NTP server","It provides time."),("DNS server","It resolves names.")],
 "AAA servers verify users, decide what they can access and record activity.")
Q(N,"2.4","A user types a company website name and gets the correct page. Which server translated the name to an IP address?",
 "DNS server",[("DHCP server","It assigns addresses."),("File server","It stores files."),("Mail server","It handles email.")],
 "A DNS server resolves hostnames to IP addresses.")
Q(N,"2.4","Which server type caches web pages and filters content on behalf of internal clients?",
 "Proxy server",[("Syslog server","It collects logs."),("File server","It stores files."),("DHCP server","It leases addresses.")],
 "A proxy sits between clients and the Internet, caching and filtering requests.")
Q(N,"2.4","What is the main purpose of a DHCP reservation?",
 "To always give the same IP to a device with a specific MAC address",[("To block a MAC address from the network","Blocking is done differently."),("To assign IPv6 prefixes only","Reservations apply to IPv4 and IPv6."),("To extend the lease time to infinity for all clients","It applies to a single device.")],
 "A reservation ties an address to a MAC so a printer or server keeps a predictable IP.")
Q(N,"2.4","A company wants to block unsolicited email and detect phishing before messages reach users. Which tool is placed in front of the mail server?",
 "Spam gateway",[("Print server","It does not scan mail."),("NTP server","It provides time."),("Syslog server","It stores logs.")],
 "Spam gateways filter inbound mail for spam, malware and phishing.")
Q(N,"2.4","Which service resolves hostnames on an internal network and also allows local name records for servers?",
 "Internal DNS",[("NAT","It translates addresses."),("DHCP relay","It forwards DHCP requests."),("PoE","It supplies power.")],
 "An internal DNS server hosts records for local resources such as printers and file servers.")
Q(N,"2.4","A manager asks what an authentication server protects against when remote users connect through a VPN. What is the best answer?",
 "Unauthorized access by verifying identity before granting entry",[("Packet loss on the WAN","It does not fix packet loss."),("Interference on the wireless channel","It does not affect radio quality."),("Printer jams","Printers are unrelated.")],
 "Authentication servers confirm who is connecting before access is allowed.")
Q(N,"2.4","Which of the following devices commonly uses a dedicated embedded web server and is managed using a browser?",
 "Network printer or router admin page",[("Optical drive","It has no network interface."),("Keyboard","It has no web server."),("Mouse","It has no web server.")],
 "Many network devices expose management pages over HTTP/HTTPS.")
Q(N,"2.4","A technician wants a server role that distributes IP addresses, subnet masks and gateways to workstations automatically. Which should be installed?",
 "DHCP",[("DNS","It resolves names."),("FTP","It transfers files."),("SMTP","It sends mail.")],
 "DHCP simplifies addressing by leasing settings automatically.")
Q(N,"2.4","Which network-level appliance can inspect traffic for malicious patterns and block it before it reaches the destination?",
 "Intrusion prevention system (IPS)",[("Switch","It forwards frames."),("Print server","It queues print jobs."),("Patch panel","It is passive.")],
 "An IPS actively blocks traffic that matches attack signatures; an IDS only alerts.")
Q(N,"2.4","What does a legacy system refer to when a company still runs an old server on a network?",
 "Outdated hardware or software that is no longer patched",[("A brand-new virtual machine with current updates","It is not outdated."),("A cloud-based service managed by a vendor","It is not necessarily outdated."),("A wireless range extender in the hallway","It is a network device.")],
 "Legacy systems carry security and compatibility risks because vendors have ended support.")
Q(N,"2.4","Which type of device centrally manages and monitors sensors, thermostats and other low-power connected devices?",
 "IoT hub or controller",[("Print server","It does not manage sensors."),("DNS server","It resolves names."),("Hub","It repeats frames.")],
 "An IoT hub or controller connects and manages devices such as smart thermostats and sensors.")
# ===== 2.5 SOHO networks =====
Q(N,"2.5","A home user wants to host a game server and allow friends to connect from the Internet to a PC at 192.168.1.50. Which router feature must be configured?",
 "Port forwarding",[("DHCP reservation","It only fixes the PC's address."),("MAC filtering","It restricts devices."),("QoS","It prioritizes traffic.")],
 "Port forwarding maps an external port on the router to an internal host and port.")
Q(N,"2.5","A SOHO router lets many private devices share one public IP address. Which technology makes this possible?",
 "NAT",[("DHCP","It assigns addresses."),("DNS","It resolves names."),("VLAN","It segments broadcast domains.")],
 "Network address translation maps private addresses to a single public address.")
Q(N,"2.5","After installing a new wireless router, which first step best secures it?",
 "Change the default administrator password",[("Disable the firewall","This reduces protection."),("Use WEP encryption","WEP is insecure."),("Broadcast the admin page to the Internet","This exposes the router.")],
 "Default credentials are widely known and must be changed immediately.")
Q(N,"2.5","Which security mode should be selected on a modern SOHO access point for the strongest protection with personal credentials?",
 "WPA3-Personal",[("WEP","It is easily cracked."),("Open with no password","It provides no encryption."),("WPA-TKIP","It is older and weaker.")],
 "WPA3 uses SAE and stronger encryption. WPA2-AES is the fallback when WPA3 is unavailable.")
Q(N,"2.5","A technician wants smart cameras on a separate network from the family's laptops to limit risk if a camera is compromised. What should be configured?",
 "A guest or IoT network or VLAN",[("A longer DHCP lease","It does not isolate devices."),("A higher transmit power","It affects range."),("Wake-on-LAN","It powers devices remotely.")],
 "Segmenting IoT devices limits lateral movement if one is compromised.")
Q(N,"2.5","Which setting on a SOHO router allows devices to be configured automatically for the best streaming or gaming traffic?",
 "Quality of Service (QoS)",[("Port triggering","It opens ports on demand."),("MAC filtering","It allows or blocks devices."),("DMZ","It exposes a host to the Internet.")],
 "QoS prioritizes selected traffic such as voice or gaming over other traffic.")
Q(N,"2.5","A router feature that exposes a single internal host to all unsolicited Internet traffic is called what?",
 "DMZ host",[("VPN passthrough","It allows tunnels through NAT."),("WPS","It simplifies Wi-Fi pairing."),("UPnP","It lets apps open ports automatically.")],
 "A DMZ host receives all inbound traffic not otherwise mapped. This is risky and should be avoided.")
Q(N,"2.5","Which router feature automatically opens ports for applications and is often disabled for security reasons?",
 "UPnP",[("NAT","It translates addresses."),("DHCP","It assigns addresses."),("DNS","It resolves names.")],
 "Universal Plug and Play lets devices request port mappings but can be abused by malware.")
Q(N,"2.5","A user complains that Wi-Fi pairing by pushing a button on a router and a device is risky. What is this feature?",
 "WPS",[("QoS","It prioritizes traffic."),("NAT","It translates addresses."),("SSID broadcast","It announces the network name.")],
 "Wi-Fi Protected Setup (WPS) simplifies connections but its PIN method is vulnerable and is usually disabled.")
Q(N,"2.5","A user wants to restrict a SOHO Wi-Fi network to only the family's known devices. Which feature can help, although it is not a strong control?",
 "MAC address filtering",[("SSID broadcast","It announces the network."),("WPS push button","It eases connection."),("Port forwarding","It exposes services.")],
 "MAC filtering lists allowed hardware addresses, but addresses can be spoofed.")
Q(N,"2.5","Which task should be done to apply a security fix to a router's operating software?",
 "Update the firmware",[("Replace the patch cable","It doesn't update software."),("Change the SSID","It does not patch vulnerabilities."),("Enable guest Wi-Fi","It does not patch.")],
 "Firmware updates fix bugs and security holes in network devices.")
Q(N,"2.5","A small business needs to join two sites securely over the Internet. What should be configured on the routers?",
 "A site-to-site VPN",[("Port triggering","It opens ports temporarily."),("DHCP reservation","It sets fixed IPs."),("SSID hiding","It conceals a Wi-Fi name.")],
 "A site-to-site VPN encrypts traffic between locations over a public network.")
Q(N,"2.5","Which Ethernet cable category is the minimum recommended for gigabit speeds over 100 metres?",
 "Cat 5e",[("Cat 3","It supports only 10 Mbps."),("Cat 5","It is rated for 100 Mbps."),("Coax RG-6","It is not Ethernet cabling.")],
 "Cat 5e supports 1000BASE-T to 100 metres; Cat 6 and above give more headroom.")
Q(N,"2.5","A user connects a laptop to a new SOHO router by cable but cannot get online. The laptop has a 169.254.x.x address. What is the most likely problem?",
 "DHCP is not providing an address",[("The SSID is hidden","Wired devices don't use SSIDs."),("The channel is overlapped","Channels apply to wireless."),("The cable is Cat 6","Cat 6 works for Ethernet.")],
 "An APIPA address means the client could not reach a DHCP server.")
Q(N,"2.5","Which setting hides a wireless network name from casual scanning but does not provide real security?",
 "Disabling SSID broadcast",[("Using WPA3","It encrypts."),("Using a RADIUS server","It authenticates users."),("Enabling MAC filtering","It is a separate control.")],
 "Hidden SSIDs are still discoverable with simple tools.")
Q(N,"2.5","A small business needs a printer and cameras to keep the same internal IP addresses. What is the best practice?",
 "Use DHCP reservations",[("Use DNS suffix search lists","They don't fix addresses."),("Remove the default gateway","It would break routing."),("Set the lease to 1 minute","It would cause churn.")],
 "Reservations provide stable addresses while retaining central management.")
Q(N,"2.5","A technician is asked to configure a router so that a web server inside the LAN is reachable on port 80 from the Internet. Which mapping is created?",
 "External TCP 80 forwarded to the server's internal IP",[("Internal TCP 80 forwarded out to the ISP gateway","This does not provide inbound access."),("DNS port 53 translated to the web server port","Port 53 is unrelated."),("A static ARP entry created for the server","ARP is local.")],
 "Port forwarding maps inbound traffic to a defined internal host.")
# ===== 2.6 Network configuration concepts =====
Q(N,"2.6","What is the default subnet mask of a Class C IPv4 network?",
 "255.255.255.0",[("255.0.0.0","This is Class A."),("255.255.0.0","This is Class B."),("255.255.255.255","This identifies a single host.")],
 "A Class C network uses a /24 mask.")
Q(N,"2.6","Which of the following is a private IPv4 address range defined in RFC 1918?",
 "172.16.0.0 to 172.31.255.255",[("169.254.0.0 to 169.254.255.255","This is APIPA."),("127.0.0.0 to 127.255.255.255","This is loopback."),("224.0.0.0 to 239.255.255.255","This is multicast.")],
 "Private ranges are 10.0.0.0/8, 172.16.0.0/12 and 192.168.0.0/16.")
Q(N,"2.6","A PC reports an address of 169.254.12.7. What does it indicate?",
 "No DHCP server answered, so the PC gave itself an APIPA address",[("The PC has been given a static public address","This is not public."),("The PC is using IPv6 and has no IPv4 stack","This is an IPv4 address."),("The router is running NAT for the whole LAN","NAT doesn't produce this address.")],
 "APIPA addresses in 169.254.0.0/16 are self-assigned when DHCP fails.")
Q(N,"2.6","How many bits are in an IPv6 address?",
 "128",[("32","This is IPv4."),("48","This is a MAC address."),("64","This is half an IPv6 address.")],
 "IPv6 addresses are 128 bits written in hexadecimal groups.")
Q(N,"2.6","Which IPv6 address type is used for communication on the local link only and begins with fe80?",
 "Link-local",[("Global unicast","It is routable on the Internet."),("Multicast","It is for groups."),("Anycast","It targets the nearest node in a group.")],
 "Link-local addresses (fe80::/10) are used for neighbour discovery and local traffic.")
Q(N,"2.6","Which IPv4 address represents the loopback interface used to test a local TCP/IP stack?",
 "127.0.0.1",[("0.0.0.0","It means any or unspecified."),("255.255.255.255","This is broadcast."),("169.254.0.1","This is APIPA.")],
 "127.0.0.1 points to the local host and is used to test the stack.")
Q(N,"2.6","What is the purpose of a default gateway on a workstation?",
 "To forward traffic destined for other networks",[("To translate names to IP addresses","DNS does that."),("To assign IP addresses","DHCP does that."),("To store files","File servers do that.")],
 "Traffic for any destination outside the local subnet is sent to the gateway.")
Q(N,"2.6","A host can ping devices on its own subnet but nothing on other networks. Which setting is most likely wrong?",
 "Default gateway",[("Subnet-mask class name","The class name is not a setting."),("Wireless channel","It is irrelevant on wired."),("Hostname","It doesn't affect routing.")],
 "A missing or incorrect gateway prevents communication beyond the local subnet.")
Q(N,"2.6","What does a VLAN do?",
 "Segments a switch into separate logical broadcast domains",[("Encrypts all traffic automatically","VLANs do not encrypt."),("Increases wireless speed","VLANs are wired concepts."),("Converts IP addresses to MACs","ARP does that.")],
 "VLANs group ports into separate broadcast domains for security and traffic control.")
Q(N,"2.6","A user can reach a site by IP address but not by name. Which setting is most likely misconfigured?",
 "DNS server address",[("Subnet mask","Local connectivity would fail."),("Default gateway","Reaching the IP shows it works."),("MAC address","It is unrelated.")],
 "Connecting by IP but not by name points to a DNS problem.")
Q(N,"2.6","Which tool lets a remote worker connect to the corporate network over the Internet with an encrypted tunnel?",
 "VPN",[("VLAN","It segments locally."),("DMZ","It hosts public services."),("NAT","It translates addresses.")],
 "VPNs create encrypted tunnels across untrusted networks.")
Q(N,"2.6","In the context of DHCP, what is a lease?",
 "How long a client may keep an assigned address",[("A permanent address assignment for the client","Leases expire."),("A list of blocked clients on the server","It is not a deny list."),("A wireless channel setting on the router","Leases are about addresses.")],
 "Clients renew leases halfway through to keep their address.")
Q(N,"2.6","Which notation shows a subnet mask of 255.255.255.0 in CIDR form?",
 "/24",[("/8","This is 255.0.0.0."),("/16","This is 255.255.0.0."),("/32","This is a single host.")],
 "A /24 has 24 network bits.")
Q(N,"2.6","What is the main benefit of IPv6 over IPv4?",
 "A vastly larger address space",[("Shorter addresses","IPv6 addresses are longer."),("No need for routers","Routers are still needed."),("Eliminates all firewalls","Firewalls are still required.")],
 "IPv6 solves the address exhaustion problem with 128-bit addressing.")
Q(N,"2.6","Which type of address assigned by an administrator stays the same until changed manually?",
 "Static",[("Dynamic","It's leased."),("APIPA","It's self-assigned on failure."),("Multicast","It targets a group.")],
 "Static addresses are manually configured and used for servers, printers and network gear.")
Q(N,"2.6","Which type of address is used to send a packet to all hosts on a local IPv4 network?",
 "Broadcast",[("Unicast","One host."),("Multicast","A group."),("Anycast","The nearest of several.")],
 "Broadcast addresses reach all hosts on a subnet; IPv6 replaces it with multicast.")
# ===== 2.7 Internet connection types and network types =====
Q(N,"2.7","A rural home has no cable or fibre service, but needs Internet in a remote area. Which connection type is most likely available worldwide?",
 "Satellite",[("Fibre","It requires local infrastructure."),("Cable","It requires coax infrastructure."),("DSL","It requires copper phone lines nearby.")],
 "Satellite offers coverage anywhere with a clear sky, though latency is higher.")
Q(N,"2.7","Which Internet connection type uses existing telephone copper lines and speeds that drop with distance from the central office?",
 "DSL",[("Fibre","It uses glass strands."),("Cable","It uses coax."),("Satellite","It uses radio to space.")],
 "DSL speeds decrease as distance from the provider's equipment increases.")
Q(N,"2.7","Which connection provides the highest speeds with the lowest latency for home Internet?",
 "Fibre",[("Dial-up","It is extremely slow."),("DSL","Its speeds are limited."),("Satellite","It has high latency.")],
 "Fibre-optic service offers high bandwidth and low latency.")
Q(N,"2.7","A mobile employee uses a phone's carrier network as their Internet source for a laptop. This is an example of which connection type?",
 "Cellular",[("Cable","It is wired."),("Fibre","It is wired."),("DSL","It is wired.")],
 "Cellular (4G/5G) provides wireless Internet through tower coverage.")
Q(N,"2.7","Which network type covers a single building or campus?",
 "LAN",[("WAN","It spans large geographic areas."),("PAN","It covers a person's immediate devices."),("MAN","It covers a city.")],
 "A local area network connects devices in a limited area.")
Q(N,"2.7","Which network type is used to connect a smartwatch to a phone over a few metres?",
 "PAN",[("WAN","It's wide area."),("MAN","It's metropolitan."),("SAN","It connects storage.")],
 "A personal area network covers devices around one person.")
Q(N,"2.7","Which network type connects offices across multiple cities using leased lines or the Internet?",
 "WAN",[("PAN","It is personal."),("LAN","It's local."),("WLAN","It's local wireless.")],
 "A wide area network spans geographic regions.")
Q(N,"2.7","Which network type connects servers to a shared block storage array at high speed?",
 "SAN",[("PAN","It's personal."),("WLAN","It's wireless LAN."),("MAN","It's city scale.")],
 "A storage area network provides block-level access to storage devices.")
Q(N,"2.7","Which network type spans a city or large campus, tying together multiple LANs?",
 "MAN",[("PAN","It's personal."),("SAN","It's for storage."),("WLAN","It's a wireless LAN.")],
 "A metropolitan area network covers a city or large campus.")
Q(N,"2.7","Which Internet connection type shares bandwidth between neighbours on the same coax segment?",
 "Cable",[("DSL","Each line is dedicated."),("Fibre","Typically dedicated or PON."),("Dial-up","It uses one phone line per call.")],
 "Cable Internet uses a shared coax medium, so speeds can slow at busy times.")
Q(N,"2.7","A user in a remote location uses a satellite connection and complains that video calls have a noticeable delay. What best describes the cause?",
 "High latency from the signal travelling to orbit and back",[("Low bandwidth and nothing else at all","Latency is the main issue."),("Interference from a microwave oven nearby","It is unrelated."),("A failing network card in the laptop","It would not cause consistent delay.")],
 "Geostationary satellites add several hundred milliseconds of latency.")
Q(N,"2.7","What does a WLAN use to connect devices without cables?",
 "Radio signals through access points",[("Fibre strands","Those are wired."),("Telephone lines","These are wired."),("Coax","This is wired.")],
 "A wireless LAN uses Wi-Fi radio links through access points.")
