from qlib import Q
N="A1-Net"
# ===== 2.8 Networking tools =====
Q(N,"2.8","A technician has finished terminating an RJ45 cable and wants to confirm every wire is connected in the right order. Which tool should be used?",
 "Cable tester",[("Tone generator","It traces a cable path."),("Punchdown tool","It terminates wires in a panel."),("Loopback plug","It tests a port, not a cable run.")],
 "A cable tester checks continuity, shorts and wire-map order on a cable.")
Q(N,"2.8","Which tool is used to attach RJ45 connectors to the end of twisted-pair cable?",
 "Crimper",[("Punchdown tool","It seats wires into a patch panel or jack."),("Cable stripper","It removes the jacket."),("Multimeter","It measures electrical values.")],
 "A crimper compresses the RJ45 plug contacts onto the wires.")
Q(N,"2.8","A technician is terminating cable runs on the back of a patch panel. Which tool seats and trims the wires in the insulation-displacement slots?",
 "Punchdown tool",[("Crimper","It works on plugs."),("Loopback plug","It tests ports."),("Tone generator","It identifies cables.")],
 "Punchdown tools push conductors into 110 or Krone blocks and cut the excess.")
Q(N,"2.8","Several unlabeled cables run into a wiring closet. Which two tools together can trace a specific cable to its wall jack?",
 "Tone generator and probe",[("Crimper and stripper","These terminate cables."),("Loopback plug and multimeter","They test ports and voltage."),("Punchdown tool and cable tester","They terminate and verify wiring.")],
 "A tone generator sends a signal along the wire that a probe detects at the other end.")
Q(N,"2.8","Which tool verifies that a network interface card can send and receive by looping its transmit signals back to its receive pins?",
 "Loopback plug",[("Cable tester","It tests cable wires."),("Tone generator","It traces cables."),("Crimper","It attaches connectors.")],
 "A loopback plug simulates a link partner to test a port.")
Q(N,"2.8","A technician needs to survey a building to find weak Wi-Fi coverage and channel overlap. Which tool is most appropriate?",
 "Wi-Fi analyzer",[("Tone generator","It traces wired cables."),("Cable tester","It tests wired continuity."),("Punchdown tool","It terminates cables.")],
 "Wi-Fi analyzers show signal strength, channels and interference.")
Q(N,"2.8","A technician needs to measure voltage on an AC adapter and check the continuity of a patch cable's wires. Which tool is the best choice?",
 "Multimeter",[("Crimper","It attaches connectors."),("Tone generator","It traces cables."),("Wi-Fi analyzer","It assesses wireless signals.")],
 "A multimeter measures voltage, current, resistance and continuity.")
Q(N,"2.8","Which Windows command shows the IP address, subnet mask and gateway configured on a computer?",
 "ipconfig",[("nslookup","It queries DNS."),("tracert","It traces the route."),("netstat","It lists connections.")],
 "ipconfig shows IP settings; ipconfig /all adds DNS and MAC details.")
Q(N,"2.8","Which command forces a Windows client to request a new address from DHCP after releasing the current one?",
 "ipconfig /renew",[("ipconfig /flushdns","It clears the DNS cache."),("ipconfig /displaydns","It shows the cache."),("netsh winsock reset","It resets socket settings.")],
 "Use ipconfig /release then ipconfig /renew to request a fresh lease.")
Q(N,"2.8","A user cannot resolve names after a DNS record changed. Which command clears the local DNS cache on Windows?",
 "ipconfig /flushdns",[("ipconfig /renew","It requests a new lease."),("ping -t","It pings continuously."),("arp -a","It shows the ARP cache.")],
 "Flushing the DNS resolver cache forces fresh lookups.")
Q(N,"2.8","Which command displays the path packets take to a destination on Windows, including each hop?",
 "tracert",[("ping","It tests reachability only."),("nslookup","It resolves names."),("netstat","It shows connections.")],
 "tracert lists each router along the route and the delay to it.")
Q(N,"2.8","On Linux or macOS, which command traces the route to a destination?",
 "traceroute",[("tracert","It's the Windows version."),("ipconfig","It's a Windows command."),("nbtstat","It's a Windows NetBIOS tool.")],
 "traceroute is the UNIX-like equivalent of tracert.")
Q(N,"2.8","Which command shows the IP configuration on a Linux or macOS system?",
 "ifconfig or ip addr",[("ipconfig /all","It's Windows only."),("tracert -d","It traces routes."),("net use","It maps drives on Windows.")],
 "ifconfig (and the newer ip command) display interface settings on UNIX-like systems.")
Q(N,"2.8","A technician needs to query a specific DNS server for the IP address of a hostname. Which tool should be used?",
 "nslookup",[("netstat","It shows connections."),("tracert","It traces routes."),("ipconfig /release","It releases a lease.")],
 "nslookup queries DNS servers directly.")
Q(N,"2.8","Which command lists active TCP connections and listening ports on a Windows host?",
 "netstat",[("nslookup","It queries DNS."),("ping","It checks reachability."),("net user","It manages accounts.")],
 "netstat -an shows connections and listening ports; -b shows the process.")
Q(N,"2.8","Which command displays the table that maps IP addresses to MAC addresses on the local segment?",
 "arp -a",[("route print","It shows the routing table."),("ipconfig /all","It shows interface settings."),("nbtstat -n","It shows NetBIOS names.")],
 "arp -a lists the ARP cache.")
Q(N,"2.8","Which command is used to test whether a remote host is reachable and measure the round-trip time?",
 "ping",[("nslookup","It checks DNS."),("netstat","It lists sockets."),("pathping","It adds hop statistics but is not the basic test.")],
 "ping sends ICMP echo requests and reports the reply time.")
Q(N,"2.8","A technician wants a Windows command that combines tracert with per-hop packet-loss statistics. Which should be used?",
 "pathping",[("ping -t","It continues pinging one target."),("netstat -r","It displays the routing table."),("nbtstat","It displays NetBIOS statistics.")],
 "pathping reports loss and latency at each hop over a period of time.")
Q(N,"2.8","How can a technician stop a continuous ping started with the -t switch in a Windows command prompt?",
 "Press Ctrl+C",[("Press Ctrl+Alt+Delete","It opens the security options."),("Close the network adapter","It disrupts connectivity."),("Type exit twice","It would end the shell, not necessarily the ping.")],
 "Ctrl+C interrupts a running command and shows the statistics.")
Q(N,"2.8","Which Windows command shows the local routing table?",
 "route print",[("arp -d","It deletes ARP entries."),("ipconfig /displaydns","It shows the cache."),("nslookup -type=mx","It queries mail records.")],
 "route print (or netstat -r) displays routes and metrics.")
Q(N,"2.8","A technician wants to measure the link speed and see wired port statistics on a managed switch. What tool provides this without leaving the desk?",
 "The switch's management interface",[("A tone generator","It traces cabling."),("A crimper","It builds cables."),("A loopback plug","It tests a single port.")],
 "Managed switches show port speed, errors and utilization.")
Q(N,"2.8","A cable certification tester reports 'NEXT' failure on a new Cat 6 run. What does this indicate?",
 "Crosstalk between pairs near the end",[("A missing DNS server on the network","It's not a cabling problem."),("A bad SSID on the wireless network","It's a wireless concept."),("An expired DHCP lease for the host","It's not a cabling test result.")],
 "Near-end crosstalk is interference between pairs, often from poor termination or untwisting.")
Q(N,"2.8","A technician needs to strip the outer jacket from twisted-pair cable without nicking the inner wires. Which tool is designed for the job?",
 "Cable stripper",[("Punchdown tool","It seats conductors."),("Multimeter","It measures electricity."),("Wi-Fi analyzer","It evaluates wireless networks.")],
 "A cable stripper cuts the jacket at a controlled depth.")
Q(N,"2.8","Which tool is best suited to see the packets passing over a network to troubleshoot a protocol problem?",
 "Packet sniffer such as Wireshark",[("Crimper","It connects plugs."),("Cable stripper","It strips jackets."),("Loopback plug","It tests a port.")],
 "A protocol analyzer captures and decodes traffic.")
Q(N,"2.8","A technician wants to test whether TCP port 443 is reachable on a server from a Windows PC. Which approach works?",
 "Test-NetConnection with the -Port option",[("ipconfig with the /all switch","It shows local settings."),("arp with the -a switch only","It shows the ARP cache."),("tracert limited to five hops","It traces routes.")],
 "PowerShell's Test-NetConnection can check a TCP port.")
Q(N,"2.8","An unterminated twisted-pair cable's wires must be placed in a specific order when making a straight-through Ethernet cable. Which standard defines the wire order?",
 "T568A or T568B",[("RFC 1918","It defines private IPs."),("802.11ac","It's a wireless standard."),("IEEE 1394","It's FireWire.")],
 "T568A/B define pinouts. A straight-through cable uses the same standard on both ends.")
Q(N,"2.8","A crossover cable is needed to connect two PCs directly with older NICs. How are the ends wired?",
 "One end T568A and the other end T568B",[("Both ends T568B","That is a straight-through cable."),("Both ends T568A","That is a straight-through cable."),("Only two wires on one end","That is not a standard cable.")],
 "A crossover swaps transmit and receive pairs by mixing the two standards.")
Q(N,"2.8","A Wi-Fi analyzer shows a client with a signal of -85 dBm. How would this be described?",
 "Poor signal strength",[("Excellent signal strength","Excellent is closer to -50 dBm."),("A wired connection","Wi-Fi analyzers show wireless only."),("A DHCP failure","It is not an addressing issue.")],
 "More negative dBm means weaker signal. About -67 dBm or better is good for streaming.")
# ===== More networking scenarios across 2.x =====
Q(N,"2.1","A security policy requires that all web traffic to an internal portal use encryption. Which change meets this?",
 "Redirect HTTP port 80 to HTTPS port 443",[("Open Telnet port 23","It is unencrypted."),("Disable DNS","It would break name lookups."),("Block port 443","It would stop encrypted traffic.")],
 "Redirecting to 443 forces TLS-protected sessions.")
Q(N,"2.1","A firewall rule allows inbound TCP 25. What type of traffic is being permitted?",
 "SMTP mail delivery between servers",[("Remote desktop","That uses 3389."),("DNS lookups","That uses port 53."),("Secure shell","That uses port 22.")],
 "TCP 25 is used for server-to-server SMTP mail transfer.")
Q(N,"2.1","Which port is used for secure email retrieval using IMAP over TLS?",
 "TCP 993",[("TCP 143","It's plain IMAP."),("TCP 110","It's plain POP3."),("TCP 25","It's SMTP.")],
 "IMAPS runs on 993, and POP3S on 995.")
Q(N,"2.1","Which port does the Windows Remote Desktop alternative VNC commonly use?",
 "TCP 5900",[("TCP 3389","It's RDP."),("TCP 445","It's SMB."),("TCP 123","It's NTP.")],
 "VNC uses 5900 and above by default.")
Q(N,"2.1","Which protocol and port provide a secure alternative to HTTP and use TLS?",
 "HTTPS on TCP 443",[("HTTP on TCP 8080","It's unencrypted alternate HTTP."),("FTP on TCP 21","It's unencrypted."),("Telnet on TCP 23","It's unencrypted.")],
 "HTTPS adds TLS encryption to HTTP traffic.")
Q(N,"2.2","Which device creates a boundary between a company's internal network and the Internet and applies rules to traffic?",
 "Firewall",[("Patch panel","It is passive."),("Repeater","It boosts signals."),("Hub","It repeats frames.")],
 "A perimeter firewall enforces the security policy between trust zones.")
Q(N,"2.2","What standard describes 'PoE+' that delivers up to 30 watts per port?",
 "IEEE 802.3at",[("IEEE 802.11ac","This is Wi-Fi 5."),("IEEE 802.1Q","This is VLAN tagging."),("IEEE 802.1X","This is port authentication.")],
 "802.3af gives 15.4 W, 802.3at 30 W, and 802.3bt up to 60-100 W.")
Q(N,"2.2","Which standard provides port-based network access control, requiring users to authenticate before a switch port forwards traffic?",
 "802.1X",[("802.3af","It's PoE."),("802.11n","It's Wi-Fi 4."),("802.1Q","It's VLAN tagging.")],
 "802.1X uses a supplicant, authenticator and RADIUS server.")
Q(N,"2.2","Which switch feature allows one cable to carry traffic for multiple VLANs between two switches?",
 "Trunking (802.1Q)",[("PoE","It provides power."),("Port mirroring","It copies traffic to a port."),("STP","It prevents loops.")],
 "802.1Q trunks tag frames with VLAN IDs on a shared link.")
Q(N,"2.2","What does Spanning Tree Protocol prevent on a switched network with redundant links?",
 "Switching loops that cause broadcast storms",[("Wi-Fi interference between access points","It's a wireless matter."),("Malware infections spreading on hosts","It's not a security tool."),("DNS cache poisoning by an attacker","STP doesn't affect DNS.")],
 "STP blocks redundant paths to prevent loops, and unblocks them on failure.")
Q(N,"2.3","A user wants the best range through walls and doesn't need the highest speed. Which band is the better choice?",
 "2.4 GHz",[("5 GHz","It has a shorter range."),("6 GHz","It's even shorter range."),("60 GHz","It's nearly line of sight.")],
 "Lower frequencies penetrate obstacles better, so 2.4 GHz covers a wider area.")
Q(N,"2.3","Which Wi-Fi band introduced with Wi-Fi 6E offers many wide, uncongested channels but a shorter range?",
 "6 GHz",[("900 MHz","It's used by other devices."),("2.4 GHz","It's the most congested."),("1.8 GHz","It's a cellular band.")],
 "6 GHz opened new spectrum with less interference.")
Q(N,"2.5","Which tool in a SOHO router's security settings can be used to block specific websites for kids' devices?",
 "Content filtering or parental controls",[("PoE","It provides power."),("Trunking","It carries VLANs."),("Link aggregation","It combines ports.")],
 "Content filters restrict access to categories or domains.")
Q(N,"2.5","What is the benefit of changing a router's default SSID?",
 "It avoids revealing the router make and model",[("It doubles the speed","SSID doesn't affect speed."),("It removes the need for a password","Passwords are still needed."),("It prevents all hacking","It does not stop attacks.")],
 "Default SSIDs disclose brand information that attackers can use.")
Q(N,"2.6","A new network needs to have 30 usable host addresses on one subnet. Which mask provides enough addresses with the least waste?",
 "255.255.255.224",[("255.255.255.240","This gives only 14 hosts."),("255.255.255.192","This gives 62 hosts."),("255.255.255.0","This gives 254 hosts.")],
 "A /27 provides 32 addresses, of which 30 are usable.")
Q(N,"2.6","What is the broadcast address of the network 192.168.10.0/24?",
 "192.168.10.255",[("192.168.10.0","This is the network address."),("192.168.10.1","This is usually the gateway."),("192.168.255.255","This is another network's broadcast.")],
 "The last address in the subnet is the broadcast.")
Q(N,"2.6","Which IPv6 address is the loopback address?",
 "::1",[("fe80::1","It is link-local."),("::","It is the unspecified address."),("ff02::1","It is all-nodes multicast.")],
 "::1 is the IPv6 equivalent of 127.0.0.1.")
Q(N,"2.7","Which of these Internet connection types is typically symmetrical, with the same upload and download speeds?",
 "Fibre",[("DSL","Typically asymmetric."),("Cable","Typically asymmetric."),("Satellite","Typically asymmetric.")],
 "Fibre plans often offer matching upload and download speeds.")
