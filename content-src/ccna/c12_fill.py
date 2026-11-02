"""Fill thin CCNA objectives. Correct options kept short. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
F="Fundamentals";A="Access";V="Services";N="Net-Security";U="Automation"
# 1.7 private IPv4
S(F,"1.7","A branch uses 10.20.0.0/16 internally and reaches the internet through NAT. Why is this address range acceptable?",
 "It is private and not routed on the internet",["It is reserved for multicast|Multicast is 224.0.0.0/4.","It is a public block owned by the branch|10/8 is private space.","It is link-local|Link-local is 169.254/16."],
 "RFC 1918 ranges are for internal use only.")
S(F,"1.7","Which address range is NOT part of the RFC 1918 private space?",
 "172.32.0.0/12",["10.0.0.0/8|Private.","172.16.0.0/12|Private.","192.168.0.0/16|Private."],
 "The 172 private block is 172.16.0.0 to 172.31.255.255.")
S(F,"1.7","Which statement about private IPv4 addresses is true?",
 "They need NAT to reach the internet",["They are routed by ISPs|ISPs drop them.","They are unique worldwide|Many networks reuse them.","They cannot be subnetted|They can be subnetted."],
 "NAT translates private sources to public ones.")
S(F,"1.7","Two companies both use 192.168.1.0/24 and connect with a VPN. What problem appears?",
 "Overlapping ranges conflict",["The VPN cannot encrypt|Encryption still works.","DNS stops working|Not the direct issue.","The ISP blocks both|Not the issue."],
 "Overlapping private ranges need renumbering or NAT.")
# 1.10 verify IP parameters client OS
S(F,"1.10","Which Windows command shows a PC's IP address, mask, gateway and DNS server?",
 "ipconfig /all",["ifconfig|Linux and macOS.","show ip interface|Cisco IOS.","netstat -r|Shows routes, not all settings."],
 "ipconfig /all lists adapter settings.")
S(F,"1.10","Which command on Linux shows interface addresses using the modern iproute2 tools?",
 "ip addr",["ipconfig|Windows.","show interfaces|Cisco IOS.","netsh interface|Windows."],
 "ip addr lists addresses on Linux.")
S(F,"1.10","On macOS, which command shows interface addresses?",
 "ifconfig",["ipconfig /all|Windows.","show ip route|IOS.","nbtstat|Windows NetBIOS."],
 "macOS includes ifconfig.")
S(F,"1.10","A PC shows 169.254.33.5. What does it indicate?",
 "It could not get an address from DHCP",["It is on a /8 network|Not indicated.","It uses a static address|APIPA is automatic.","It is a loopback address|Loopback is 127/8."],
 "APIPA is used when DHCP fails.")
# 2.7 WLAN physical connections
S(A,"2.7","Which port type on a switch typically connects a lightweight AP in local mode?",
 "An access port in the AP's VLAN",["A trunk port with all VLANs|Only for FlexConnect.","A console port|Not for data.","A routed port with no VLAN|Not typical."],
 "Local-mode APs tunnel to the WLC, so one VLAN is enough.")
S(A,"2.7","Which switch port type connects an AP in FlexConnect mode that serves several WLANs locally?",
 "A trunk port",["An access port|Only one VLAN.","A console port|Not for data.","A PoE-only port with no data|Needs data."],
 "FlexConnect locally switches several VLANs.")
S(A,"2.7","A WLC connects to a switch with multiple links bundled together. What is this bundle called?",
 "A LAG (link aggregation group)",["A VLAN|A broadcast domain.","A DMZ|A network zone.","A hub|A repeater."],
 "WLCs use LAG to combine uplinks.")
S(A,"2.7","Which cable and power method is common for an AP in a ceiling?",
 "Ethernet with PoE",["Serial with AC adapter|Not typical.","Coaxial with a battery|Not typical.","Fibre with PoE|Fibre cannot carry PoE."],
 "PoE delivers power and data over one cable.")
# 2.9 WLAN GUI
S(A,"2.9","In the WLC GUI, which setting names the wireless network clients see?",
 "SSID",["VLAN ID|Maps traffic.","Interface group|Not the name.","Security policy|Not the name."],
 "The SSID is the network name.")
S(A,"2.9","Which Layer 2 security choice should be selected for a WLAN using a shared passphrase?",
 "WPA2-PSK",["WPA2-Enterprise|Uses RADIUS.","Open|No security.","WEP|Obsolete."],
 "PSK uses a pre-shared key.")
S(A,"2.9","Clients join the WLAN but get no IP address. Which WLAN setting is the likely culprit?",
 "The interface/VLAN mapping",["The beacon interval|Not related.","The transmit power|Not related.","The AP name|Not related."],
 "The WLAN must map to a VLAN with DHCP.")
S(A,"2.9","Which WLAN option decides whether the SSID is advertised in beacons?",
 "Broadcast SSID",["Admin status|Enables the WLAN.","Radio policy|Chooses bands.","Session timeout|Sets duration."],
 "Disabling it hides the name but is not a security control.")
# 4.5 syslog
S(V,"4.5","Which syslog severity level is 3?",
 "Error",["Warning|Level 4.","Critical|Level 2.","Notice|Level 5."],
 "0 emergency, 1 alert, 2 critical, 3 error, 4 warning.")
S(V,"4.5","A device is set to 'logging trap warnings'. Which messages are sent to the server?",
 "Levels 0 through 4",["Levels 4 through 7 only|Higher numbers are less severe.","Only level 4|It includes more severe levels.","All levels 0 through 7|That is debugging.",],
 "A severity setting includes that level and more severe ones.")
S(V,"4.5","Which command sends logs to a syslog server at 10.0.0.9?",
 "logging host 10.0.0.9",["snmp-server host 10.0.0.9|SNMP.","ntp server 10.0.0.9|Time.","ip name-server 10.0.0.9|DNS."],
 "logging host defines the syslog destination.")
S(V,"4.5","What does a syslog facility describe?",
 "The source category of the message",["The severity of the message|That is the level.","The size of the log|Not its meaning.","The encryption used|Not its meaning."],
 "Facilities group messages by origin.")
# 4.6 DHCP client and relay
S(V,"4.6","A router uplink connects to an ISP that hands out addresses automatically. Which interface command enables this?",
 "ip address dhcp",["ip dhcp client|Not a command.","ip helper-address dhcp|Not valid.","dhcp enable|Not IOS syntax."],
 "ip address dhcp turns the interface into a client.")
S(V,"4.6","A DHCP server sits on another subnet. Which interface command relays client requests to it?",
 "ip helper-address 10.0.0.5",["ip dhcp pool 10.0.0.5|Creates a pool.","ip relay 10.0.0.5|Not IOS.","dhcp server 10.0.0.5|Not IOS."],
 "The helper address forwards broadcasts.")
S(V,"4.6","On which interface should ip helper-address be applied?",
 "The interface facing the clients",["The interface facing the server|Wrong side.","The console line|Not an interface.","The loopback only|Not facing clients."],
 "Relay is configured where client broadcasts arrive.")
S(V,"4.6","Which command verifies DHCP leases on a router acting as a server?",
 "show ip dhcp binding",["show ip route|Routes.","show dhcp lease only|Client side.","show arp|ARP table."],
 "Bindings list leased addresses.")
# 4.8 SSH
S(V,"4.8","Which command generates the keys needed for SSH on IOS?",
 "crypto key generate rsa",["ssh generate key|Not IOS.","enable ssh|Not IOS.","ip ssh version 2 only|Sets version only."],
 "RSA keys are required before SSH works.")
S(V,"4.8","Which line configuration allows only SSH logins?",
 "transport input ssh",["transport output ssh|Outgoing.","login local only|Authentication.","exec-timeout 0 0|Disables timeout."],
 "transport input restricts the inbound protocol.")
S(V,"4.8","Before generating RSA keys on a router, which two items must be set?",
 "A hostname and a domain name",["A banner and a MOTD|Not required.","A VLAN and a trunk|Not required.","An NTP server and a clock|Not required."],
 "Key names are built from hostname and domain.")
S(V,"4.8","Which SSH version should be forced for better security?",
 "Version 2",["Version 1|Weaker.","Version 0|Not valid.","Telnet|Not SSH."],
 "ip ssh version 2 enforces SSHv2.")
# 5.2 security program elements
S(N,"5.2","Which security program element teaches staff to recognise phishing?",
 "User awareness",["Physical access control|Locks and badges.","Network segmentation|Design.","Patch management|Updates."],
 "Awareness changes behaviour.")
S(N,"5.2","Which element includes door locks and badge readers?",
 "Physical access control",["User training|Teaches people.","Encryption|Protects data.","VPNs|Protects traffic."],
 "Physical controls stop unauthorised entry.")
S(N,"5.2","Which program element is a formal course with assessments on security duties?",
 "Training",["Awareness posters only|Informal.","A firewall rule|Technical.","A routing policy|Technical."],
 "Training builds skills and records completion.")
S(N,"5.2","A visitor follows an employee through a secure door. Which element failed?",
 "Physical access control and awareness",["Spanning tree|Layer 2.","DHCP snooping|Layer 2.","Route summarisation|Routing."],
 "Tailgating defeats access control when staff are unaware.")
# 5.3 local passwords
S(N,"5.3","Which command sets an encrypted password for privileged EXEC mode?",
 "enable secret",["enable password|Weaker.","line con 0 password|Console.","service timestamps|Logging."],
 "enable secret stores a hash.")
S(N,"5.3","Which line command applies a local username database to VTY logins?",
 "login local",["login|Uses line password.","no login|No check.","password local|Not valid."],
 "login local checks local usernames.")
S(N,"5.3","What does 'service password-encryption' do?",
 "Obscures plain-text passwords in the config",["Creates strong hashes for all|It is weak.","Encrypts traffic|It does not.","Disables passwords|It does not."],
 "It applies type 7 reversible encoding.")
S(N,"5.3","Which command creates a local user with a hashed password?",
 "username admin secret Cisco123",["user admin Cisco123|Not valid.","login admin Cisco123|Not valid.","aaa user admin|Not valid."],
 "username ... secret stores a hash.")
# 5.4 password policy
S(N,"5.4","Which password policy element requires a mix of letters, numbers and symbols?",
 "Complexity",["Management|Handling.","Alternatives|Other methods.","Expiry|Age."],
 "Complexity rules raise guessing difficulty.")
S(N,"5.4","Which is a password alternative that uses something you have?",
 "A smart card or token",["A longer passphrase|Knowledge.","A security question|Knowledge.","A fingerprint|Something you are."],
 "Possession factors are tokens and cards.")
S(N,"5.4","Which practice improves password management for staff?",
 "A password manager with unique passwords",["Reusing a password|Unsafe.","Writing on notes|Unsafe.","Sharing by email|Unsafe."],
 "Unique stored passwords reduce reuse.")
S(N,"5.4","Which is a biometric authentication factor?",
 "Fingerprint",["PIN|Knowledge.","Token|Possession.","Password|Knowledge."],
 "Biometrics are something you are.")
# 5.10 WLAN WPA2 PSK
S(N,"5.10","In the WLC GUI, which Layer 2 option sets a WPA2 pre-shared key?",
 "WPA+WPA2 with PSK auth key management",["802.1X only|Enterprise.","Open|No encryption.","Static WEP|Obsolete."],
 "PSK is chosen under authentication key management.")
S(N,"5.10","Which cipher should be chosen with WPA2-PSK for strong encryption?",
 "AES (CCMP)",["TKIP|Weak.","RC4 only|Weak.","None|Open."],
 "AES-CCMP is the strong choice.")
S(N,"5.10","A client fails to join a WPA2-PSK WLAN. Which setting is the most likely cause?",
 "A mistyped passphrase",["The AP's serial number|Irrelevant.","The router's hostname|Irrelevant.","The switch's VLAN name|Irrelevant."],
 "PSK mismatches stop the handshake.")
S(N,"5.10","Why avoid TKIP on new WLANs?",
 "It is deprecated and weaker than AES",["It is faster than AES|Not true.","It needs a RADIUS server|Not true.","It is only for wired links|Not true."],
 "TKIP has known weaknesses.")
# 6.1 automation impact
S(U,"6.1","Which benefit does automation bring to network management?",
 "Consistent, repeatable changes",["More manual typing|Opposite.","Longer outages|Opposite.","Higher inconsistency|Opposite."],
 "Scripts reduce human error.")
S(U,"6.1","Why does automation reduce configuration drift?",
 "Intended state is reapplied each time",["It disables devices|No.","It removes monitoring|No.","It randomises settings|No."],
 "Declared state is enforced repeatedly.")
S(U,"6.1","Which task is best suited to automation?",
 "Applying the same ACL to 200 switches",["Designing a new campus|Needs people.","Choosing vendors|Needs people.","Negotiating contracts|Needs people."],
 "Repetitive tasks benefit most.")
S(U,"6.1","Which skill do engineers need most as automation grows?",
 "Scripting and working with APIs",["Only cabling|Still needed but not enough.","Only racking|Still needed but not enough.","Only soldering|Not relevant."],
 "Programmability is increasingly expected.")
# 6.3 SDN
S(U,"6.3","In SDN, which plane makes forwarding decisions centrally?",
 "The control plane in a controller",["The data plane in each switch|It forwards.","The management plane only|Not forwarding.","The physical layer|No.",],
 "A controller centralises control-plane logic.")
S(U,"6.3","Which term describes the physical network that carries overlay traffic?",
 "Underlay",["Overlay|Virtual.","Fabric edge|A role.","Control plane|Logic."],
 "The underlay provides IP reachability.")
S(U,"6.3","Which API connects an SDN controller to applications above it?",
 "Northbound API",["Southbound API|To devices.","Eastbound API|Not standard.","Serial API|Not standard."],
 "Northbound interfaces face applications.")
S(U,"6.3","Which API connects an SDN controller to network devices?",
 "Southbound API",["Northbound API|To apps.","Westbound API|Not standard.","Console API|Not standard."],
 "Southbound uses protocols like NETCONF.")
