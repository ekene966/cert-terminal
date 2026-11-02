"""Fill thin objectives for CCST Networking 100-150. Correct options kept short. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
S_="CC-Std";A="CC-Addr";E="CC-End";I="CC-Infra";D="CC-Diag";Z="CC-Sec"
# 1.2 bandwidth vs throughput
S(S_,"1.2","A link is rated 1 Gbps but a file copy runs at 300 Mbps. What is the 300 Mbps called?",
 "Throughput",["Bandwidth|Bandwidth is the rated maximum.","Latency|Latency is delay.","Jitter|Jitter is delay variation."],
 "Throughput is the data rate actually achieved.")
S(S_,"1.2","Which term describes the maximum data a link can carry?",
 "Bandwidth",["Throughput|This is the actual rate.","Goodput only|This excludes overhead.","Latency|This is delay."],
 "Bandwidth is capacity.")
S(S_,"1.2","Why is throughput usually lower than bandwidth?",
 "Overhead, congestion and errors reduce it",["Cables shrink with use|They do not.","Bandwidth is always measured wrongly|It is a rating.","Routers add bandwidth|They do not."],
 "Real conditions reduce achieved speed.")
S(S_,"1.2","A user says a 100 Mbps link feels slow only at 5 pm. What is the likely cause?",
 "Congestion lowering throughput",["Bandwidth shrinking|The rating is fixed.","A bad MAC address|This would not vary by time.","Wrong time zone|Not related."],
 "Peak use competes for the same capacity.")
S(S_,"1.2","Which unit is commonly used to describe bandwidth?",
 "Bits per second",["Hertz per hop|Not a bandwidth unit.","Bytes per ping|Not a unit.","Packets per VLAN|Not a unit."],
 "Bandwidth is measured in bits per second.")
# 2.2 IPv4 addresses
S(A,"2.2","An engineer needs an address for an internal printer that must never be routed on the internet. Which one fits?",
 "172.20.4.9",["172.32.4.9|This is outside 172.16-31.","192.169.1.1|Private is 192.168.","11.0.0.1|This is public."],
 "Private ranges are 10/8, 172.16-31, 192.168/16.")
S(A,"2.2","What is the default subnet mask of a Class C network?",
 "255.255.255.0",["255.255.0.0|Class B.","255.0.0.0|Class A.","255.255.255.128|Subnetted."],
 "Class C defaults to /24.")
S(A,"2.2","A host has address 169.254.12.7. What does this usually mean?",
 "DHCP failed and it self-assigned",["It is a public address|It is link-local.","It is a multicast address|Multicast starts at 224.","It is the gateway|Not indicated."],
 "APIPA addresses are 169.254.x.x.")
S(A,"2.2","Which prefix length matches the mask 255.255.255.240?",
 "/28",["/24|This is 255.255.255.0.","/26|This is 255.255.255.192.","/30|This is 255.255.255.252."],
 "240 in the last octet is four bits, so /28.")
S(A,"2.2","How many bits are in an IPv4 address?",
 "32",["64|Not IPv4.","128|This is IPv6.","48|This is a MAC."],
 "IPv4 uses 32 bits.")
# 3.3 endpoint devices
S(E,"3.3","Which endpoint is most commonly powered through its Ethernet cable?",
 "An IP phone",["A desktop PC|It uses a mains power supply.","A rack server|It uses redundant mains supplies.","A network printer|It uses a mains adapter."],
 "Many IP phones receive power over Ethernet.")
S(E,"3.3","Which requirement is most important for a video-conferencing room system?",
 "Low latency and enough bandwidth",["A larger monitor only|Not network.","A longer power cord|Not network.","More USB ports|Not network."],
 "Real-time video needs steady speed and low delay.")
S(E,"3.3","A security camera sends continuous video to a server. Which network need does this create?",
 "Sustained upload bandwidth",["A tiny packet size|Not the issue.","No IP address|It needs one.","A wireless mouse|Unrelated."],
 "Streaming cameras use constant upstream capacity.")
S(E,"3.3","What does a smart thermostat usually need from the network?",
 "A small amount of Wi-Fi connectivity",["10 Gbps links|Far more than needed.","A fibre uplink|Not needed.","A dedicated VLAN per room|Not needed."],
 "IoT devices send little data.")
S(E,"3.3","Which device type commonly needs an IP address and a default gateway to reach other networks?",
 "A desktop computer",["A passive patch panel|No IP.","A fibre cable|No IP.","A power strip|No IP."],
 "Hosts need both settings to leave their subnet.")
# 4.1 port/interface status
S(I,"4.1","An interface shows 'administratively down'. What does this mean?",
 "An admin shut it down",["The cable is unplugged|That shows down/down.","The neighbour is off|That shows down/down.","It is running at full speed|Not indicated."],
 "The shutdown command was applied.")
S(I,"4.1","An interface shows 'up/up'. What does this mean?",
 "The link and protocol are working",["The port is disabled|That is administratively down.","The cable is missing|That is down.","The VLAN is deleted|Not shown here."],
 "Both layer 1 and layer 2 are up.")
S(I,"4.1","A switch port LED is off and the port shows down/down. What should be checked first?",
 "The cable and the far-end device",["The DNS server|Not Layer 1.","The DHCP pool|Not Layer 1.","The default gateway|Not Layer 1."],
 "Down/down points to physical connectivity.")
S(I,"4.1","Which command shows a brief status of every interface on a Cisco device?",
 "show ip interface brief",["show running-config|This shows the configuration.","show version|This shows system info.","show arp|This shows ARP entries."],
 "It lists status and addresses in one table.")
S(I,"4.1","A port is 'err-disabled'. What is the most likely reason?",
 "A security violation or error shut it",["The port is idle|That is not err-disabled.","The cable is long|Not the reason.","The VLAN is large|Not the reason."],
 "Features like port security can disable a port.")
# 4.3 network services
S(I,"4.3","Which service gives a client an IP address automatically?",
 "DHCP",["DNS|This resolves names.","NAT|This translates addresses.","NTP|This sets time."],
 "DHCP leases addresses.")
S(I,"4.3","Which service resolves www.example.com to an IP address?",
 "DNS",["DHCP|This assigns addresses.","QoS|This prioritises traffic.","NAT|This translates addresses."],
 "DNS maps names to addresses.")
S(I,"4.3","Which service lets many private hosts share one public IP address?",
 "NAT with port translation",["DHCP relay|This forwards requests.","DNS caching|This caches names.","PoE|This supplies power."],
 "PAT shares one public address.")
S(I,"4.3","Which feature gives voice traffic priority over file downloads?",
 "QoS",["NAT|This translates.","DHCP|This leases.","ARP|This resolves MACs."],
 "QoS marks and prioritises traffic.")
S(I,"4.3","Which service keeps device clocks consistent?",
 "NTP",["DNS|This resolves names.","SNMP|This monitors.","FTP|This transfers files."],
 "NTP synchronises time.")
# 4.4 VLANs trunks PoE
S(I,"4.4","What does a VLAN do?",
 "Creates separate broadcast domains",["Adds more bandwidth|It does not.","Encrypts traffic|It does not.","Replaces routers|It does not."],
 "VLANs segment Layer 2 networks.")
S(I,"4.4","What does a trunk port carry?",
 "Traffic for multiple VLANs",["Traffic for one VLAN only|That is an access port.","Only power|Not a trunk's role.","Only routing updates|Not a trunk's role."],
 "Trunks tag frames for many VLANs.")
S(I,"4.4","What does PoE provide?",
 "Power over the Ethernet cable",["More bandwidth|It does not.","Encryption|It does not.","Faster DNS|It does not."],
 "PoE powers devices like phones and APs.")
S(I,"4.4","Which standard describes VLAN tagging on trunks?",
 "802.1Q",["802.11ac|Wi-Fi.","802.3af|PoE.","802.1X|Port authentication."],
 "802.1Q inserts the VLAN tag.")
S(I,"4.4","Which device is needed for hosts in different VLANs to talk to each other?",
 "A router or Layer 3 switch",["A hub|Does not route.","A patch panel|Passive.","A repeater|Does not route."],
 "Inter-VLAN traffic needs Layer 3.")
# 4.5 cloud and virtualization
S(I,"4.5","Which cloud model gives a company virtual servers it manages itself?",
 "IaaS",["SaaS|Finished software.","PaaS|A platform.","DaaS|Desktops."],
 "IaaS provides infrastructure.")
S(I,"4.5","Which cloud model delivers finished applications such as web email?",
 "SaaS",["IaaS|Raw infrastructure.","PaaS|A platform.","On-premises|Not cloud."],
 "SaaS is ready-to-use software.")
S(I,"4.5","What does a hypervisor do?",
 "Runs many VMs on one host",["Assigns IP addresses|Not its job.","Encrypts email|Not its job.","Blocks viruses|Not its job."],
 "It shares hardware among VMs.")
S(I,"4.5","Which benefit is typical of cloud services?",
 "Pay for what you use and scale quickly",["No internet needed|It needs internet.","Fixed hardware only|It is flexible.","No security duties|You share responsibility."],
 "Cloud offers elastic, on-demand resources.")
S(I,"4.5","Which cloud type is shared by many unrelated customers?",
 "Public cloud",["Private cloud|One organisation.","On-premises data centre|Own site.","Air-gapped network|Isolated."],
 "Public clouds serve many tenants.")
# 5.1 troubleshooting methodology
S(D,"5.1","What is the first step in a standard troubleshooting method?",
 "Identify the problem",["Replace the hardware|Too early.","Close the ticket|Too early.","Reboot every device|Too early."],
 "Gather facts and define the issue first.")
S(D,"5.1","After identifying a problem, what comes next?",
 "Establish a theory of probable cause",["Document the outcome|This is last.","Implement a fix|After testing a theory.","Escalate always|Not always."],
 "Form a theory from the evidence.")
S(D,"5.1","Why is the last step 'document findings'?",
 "So others can learn from the fix",["To hide the issue|No.","To remove logs|No.","To avoid testing|No."],
 "Records speed up future repairs.")
S(D,"5.1","A user cannot reach any website, but can ping the gateway. What is a good next test?",
 "Ping a public IP address",["Replace the monitor|Not related.","Change the wallpaper|Not related.","Reboot the printer|Not related."],
 "This separates routing problems from DNS problems.")
S(D,"5.1","Which approach starts at the physical layer and moves up?",
 "Bottom-up troubleshooting",["Top-down troubleshooting|Starts at applications.","Divide and conquer|Starts in the middle.","Random swapping|Not a method."],
 "Bottom-up checks cables first.")
# 5.5 packet capture and throughput
S(D,"5.5","Which tool captures and shows packets on a network?",
 "Wireshark",["Nmap|It scans ports instead of capturing packets.","Tracert|It shows the hop path only.","Nslookup|It only resolves names."],
 "Wireshark is a packet analyser.")
S(D,"5.5","Which tool measures throughput between two hosts?",
 "iperf",["ping|Measures reachability and RTT.","traceroute|Shows hops.","nslookup|Resolves names."],
 "iperf tests achievable bandwidth.")
S(D,"5.5","A capture shows many TCP retransmissions. What does this suggest?",
 "Packet loss or congestion",["Perfect performance|Not so.","A DNS success|Not related.","A new VLAN|Not related."],
 "Retransmits happen when data is lost.")
S(D,"5.5","Which capture filter shows only traffic to or from host 10.0.0.5?",
 "host 10.0.0.5",["vlan 10.0.0.5|Not valid.","dns 10.0.0.5|Not valid.","gateway 10.0.0.5|Not valid."],
 "The host keyword filters by address.")
S(D,"5.5","Why should captured traffic be handled carefully?",
 "It can contain passwords",["It is always encrypted|Not always.","It is always empty|Not so.","It cannot be read|It can."],
 "Captures can expose sensitive data.")
# 6.2 wireless security
S(Z,"6.2","Which Wi-Fi security protocol is the current standard for home use?",
 "WPA3",["WEP|Broken.","WPA|Old.","Open network|None."],
 "WPA3 is the latest standard.")
S(Z,"6.2","Why is WEP considered unsafe?",
 "Its encryption can be cracked quickly",["It is too fast|Not so.","It needs a cable|No.","It uses fibre|No."],
 "WEP has known weaknesses.")
S(Z,"6.2","Which method uses a RADIUS server to authenticate each Wi-Fi user?",
 "802.1X (Enterprise)",["Shared passphrase (Personal)|One key for everyone.","Open authentication|No check.","MAC filtering|Weak."],
 "Enterprise mode authenticates users individually.")
S(Z,"6.2","Why should the default admin password on an access point be changed?",
 "Default passwords are widely known",["It improves signal|No.","It adds bandwidth|No.","It is required by DNS|No."],
 "Attackers try defaults first.")
S(Z,"6.2","Which setting hides the network name from casual view but gives weak security?",
 "Disabling SSID broadcast",["Using WPA3|Strong.","Changing the channel|Not hiding.","Using PoE|Not related."],
 "Hidden SSIDs are easy to discover.")
# 6.3 threats and hygiene
S(Z,"6.3","Which practice helps stop malware spreading via email attachments?",
 "Do not open unknown attachments",["Open all files|Unsafe.","Disable updates|Unsafe.","Share passwords|Unsafe."],
 "Caution plus filtering reduces infection.")
S(Z,"6.3","Which is good password hygiene?",
 "Use long unique passwords with MFA",["Reuse one password|Unsafe.","Share with a colleague|Unsafe.","Write it on a note on the monitor|Unsafe."],
 "Unique credentials limit damage.")
S(Z,"6.3","Which attack tricks people into giving up credentials?",
 "Phishing",["Port scanning|It probes services rather than tricking people.","Brute force|It guesses passwords by machine.","Packet capture|It records traffic, not people."],
 "Phishing relies on deception.")
S(Z,"6.3","Why should operating systems be updated regularly?",
 "To fix known security flaws",["To slow the PC|No.","To remove the firewall|No.","To lose data|No."],
 "Patches close known vulnerabilities.")
S(Z,"6.3","Which tool blocks unauthorised network connections to a computer?",
 "A firewall",["A UPS|It protects power, not traffic.","A patch panel|It is passive cabling.","A KVM switch|It shares peripherals, not traffic."],
 "Firewalls filter traffic.")
# 6.4 physical security
S(Z,"6.4","Which control stops unauthorised people entering a network closet?",
 "A locked door with badge access",["A cable label|Labels do not stop entry.","A spare patch cable|It does not stop entry.","A bigger switch|It does not stop entry."],
 "Physical access control protects equipment.")
S(Z,"6.4","Which device records who enters a secure area?",
 "A badge reader log",["A patch cable|None.","A UPS|Power.","A label printer|None."],
 "Logs show who entered and when.")
S(Z,"6.4","Why should unused switch ports be disabled?",
 "To stop someone plugging in a device",["To save paper|No.","To improve Wi-Fi|No.","To add VLANs|No."],
 "Open ports are easy entry points.")
S(Z,"6.4","Which practice reduces the risk of tailgating?",
 "Requiring each person to badge in",["Propping the door open|Unsafe.","Sharing one badge|Unsafe.","Removing cameras|Unsafe."],
 "Individual badging prevents following.")
S(Z,"6.4","Which item protects servers from a power loss?",
 "A UPS",["A rack shelf|It holds equipment, not power.","A cable tray|It routes cables only.","A KVM switch|It shares peripherals only."],
 "A UPS keeps power during outages.")
