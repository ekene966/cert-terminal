"""CCNA round 10: remaining topics (trunk negotiation, LACP/PAgP, IPv6 routing, EUI-64, config tools, verification commands, topologies). Original. Wrong options are 'text|reason'."""
from qlib import Q,M
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
def X(dom,obj,q,cs,w,why):
    M(dom,obj,q,cs,[tuple(t.split("|",1)) for t in w],why)
F="Fundamentals";A="Access";C="Connectivity";V="Services";N="Net-Security";U="Automation"
S(A,"2.2","Two switches are connected. SW1 is set to 'switchport mode dynamic desirable' and SW2 to 'switchport mode access'. What is the result?",
 "The link operates as an access port, not a trunk",["A trunk forms|Access mode does not negotiate a trunk.","The link goes down|Mismatched modes do not shut it.","VLANs are merged automatically|They remain separate."],
 "An access port does not trunk even if the peer is desirable.")
S(A,"2.2","An engineer wants to stop DTP negotiation on a trunk port and make it a permanent trunk. Which commands are BEST?",
 "mode trunk plus nonegotiate",["switchport mode access|It disables trunking.","spanning-tree portfast|It affects STP only.","switchport port-security|It limits MACs."],
 "A static trunk with nonegotiate prevents DTP frames.")
S(A,"2.4","An administrator sets one side of an EtherChannel to 'channel-group 1 mode desirable' and the other to 'channel-group 1 mode auto'. What happens?",
 "A PAgP EtherChannel forms",["No channel forms because both sides must be desirable|Auto and desirable can bundle.","An LACP channel forms|Desirable and auto are PAgP modes.","The ports go err-disabled|They bundle normally."],
 "PAgP forms a channel when at least one side is desirable.")
S(A,"2.4","Which EtherChannel mode pair uses the open-standard protocol and will form a bundle?",
 "Active and passive",["Desirable and auto|These are PAgP modes.","On and desirable|They are not compatible.","Auto and auto|Neither side initiates."],
 "LACP active and passive form a channel; at least one side must be active.")
S(F,"1.8","A host uses stateless address autoconfiguration with EUI-64 and the MAC address 0011.2233.4455. What is the interface ID?",
 "0211:22FF:FE33:4455",["0011:2233:4455:0000|It is not EUI-64.","FF11:2233:FE44:5500|It is not EUI-64.","0011:22FF:FE33:4455|The universal bit must be flipped."],
 "EUI-64 inserts FFFE and flips the seventh bit of the first byte.")
S(C,"3.3","An engineer needs an IPv6 static route to 2001:db8:50::/64 through the next hop 2001:db8:1::2. Which command is correct?",
 "ipv6 route 2001:db8:50::/64 2001:db8:1::2",["ip route 2001:db8:50::/64 2001:db8:1::2|It is the IPv4 command.","ipv6 route 2001:db8:1::2 2001:db8:50::/64|The arguments are reversed.","route ipv6 add 2001:db8:50::/64|It is not Cisco syntax."],
 "IPv6 static routes use ipv6 route with the prefix then the next hop.")
S(C,"3.2","A router receives a packet with a destination that matches no route and there is no default route. What does the router do?",
 "Drops the packet and may send an ICMP unreachable",["Floods it out all interfaces|Routers do not flood.","Sends it to the nearest switch|Switches do not receive it as a gateway.","Holds it until a route appears|It does not queue it."],
 "Without a matching route the packet is discarded.")
S(C,"3.4","OSPF routers calculate cost using reference bandwidth. A link is 100 Mb/s and the default reference is 100 Mb/s. What is the OSPF cost?",
 "1",["10|It would be for 10 Mb/s.","100|It is not the calculation.","1000|It is not the calculation."],
 "Cost equals reference bandwidth divided by interface bandwidth.")
S(V,"4.9","An engineer wants to transfer a configuration file from a router to a server using a protocol that authenticates and encrypts the session. Which is BEST?",
 "SCP or SFTP",["TFTP|It has no security.","Telnet|It is unencrypted.","HTTP|It is unencrypted."],
 "SCP and SFTP run over SSH.")
S(N,"5.4","An administrator wants to limit the damage if the running configuration is viewed, so passwords for enable mode use a one-way hash. Which command is BEST?",
 "enable secret",["enable password|It is stored in clear text unless encrypted.","service timestamps|It affects logs.","username only|It sets accounts, not enable."],
 "The secret password is hashed.")
S(N,"5.3","An engineer wants to secure console access so that a username and password are required. Which line configuration is BEST?",
 "line console 0 with login local and a local user",["line vty 0 4 with no password|It does not secure the console.","interface g0/0 with login|It is not a line.","router ospf 1 with login|It is a routing process."],
 "login local on the console line uses locally defined users.")
S(F,"1.10","A technician runs a command to test whether a remote host is reachable and to measure round-trip time. Which command is BEST?",
 "ping",["show vlan brief|It lists VLANs.","show mac address-table|It lists MACs.","show running-config|It shows the configuration."],
 "Ping tests reachability and latency using ICMP echo.")
S(F,"1.10","A technician needs to see each router hop along a path to a destination. Which command is BEST?",
 "traceroute (tracert on Windows)",["ipconfig /all|It shows local settings.","arp -a|It shows ARP entries.","nslookup|It resolves names."],
 "Traceroute lists the hops and delays on the path.")
S(F,"1.2","A data centre uses a design where every leaf switch connects to every spine switch. Which topology is this?",
 "Spine-leaf",["Three-tier|It has access, distribution and core.","Star only|It uses one central device.","Bus|It is a shared medium."],
 "Spine-leaf offers predictable low-latency paths.")
S(F,"1.2","A small office uses one central switch connected to every PC. Which topology is this?",
 "Star",["Ring|Nodes form a circle.","Bus|A single shared cable.","Full mesh|Every node connects to every node."],
 "All devices connect to a central device.")
S(F,"1.1","A company wants a device dedicated to detecting and blocking attacks in line. Which device is BEST?",
 "An intrusion prevention system",["A hub|It repeats frames.","A wireless access point|It provides Wi-Fi.","An unmanaged switch|It forwards frames."],
 "IPS devices block malicious traffic.")
S(F,"1.1","A company wants a device that manages many lightweight access points from one place. Which device is BEST?",
 "A wireless LAN controller",["A modem|It connects to a provider.","A repeater|It extends signals.","A patch panel|It terminates cables."],
 "WLCs centrally manage access points.")
S(A,"2.1","A phone and a PC share one switch port. The phone's voice traffic should be tagged separately. Which feature is configured on the port?",
 "A voice VLAN alongside the access VLAN",["A second spanning tree instance|It does not separate voice.","Port mirroring|It copies traffic.","DHCP snooping|It protects DHCP."],
 "A voice VLAN tags phone traffic on an otherwise access port.")
S(U,"6.5","A team writes code that describes cloud and network resources and then applies it to create them. Which tool is MOST associated with this infrastructure as code approach?",
 "Terraform",["Wireshark|It captures packets.","Notepad|It is a text editor.","Traceroute|It tests paths."],
 "Terraform provisions infrastructure from declarative files.")
S(U,"6.5","Which configuration management tool uses an agent on managed nodes and a pull model with manifests?",
 "Puppet",["Ansible|It is agentless and push based.","Wireshark|It captures packets.","Postman|It tests APIs."],
 "Puppet agents pull configuration from a master.")
S(A,"2.9","A WLC administrator wants a new SSID for guests mapped to VLAN 90. Which part of the controller configuration is BEST?",
 "A WLAN on a VLAN 90 interface",["A new static route|It does not map an SSID.","A new NTP server|It does not map an SSID.","A new DHCP relay on the AP|It does not map an SSID."],
 "WLANs are mapped to interfaces and VLANs on the controller.")
S(V,"4.1","An engineer reads this configuration. What does it do?\n```\nip nat pool PUB 203.0.113.10 203.0.113.20 netmask 255.255.255.0\nip nat inside source list 1 pool PUB\n```",
 "It translates inside hosts to addresses from a pool",["It maps one inside host to one outside host permanently|That is static NAT.","It disables NAT|It enables it.","It translates ports only on one address|That is PAT with overload."],
 "A pool without overload gives each inside host an address from the pool.")
S(N,"5.6","An ACL entry is shown. What does it match?\n```\naccess-list 10 permit 10.1.1.0 0.0.0.255\n```",
 "Any host in 10.1.1.0 to 10.1.1.255",["Only the host 10.1.1.0|The wildcard allows the range.","Any host in 10.0.0.0/8|The wildcard is narrower.","No traffic|It permits the range."],
 "A wildcard of 0.0.0.255 matches the last octet.")
S(C,"3.1","What does the number 1 mean in this route?\n```\nS 10.9.0.0/24 [1/0] via 10.1.1.2\n```",
 "The administrative distance",["The hop count|Static routes do not use hops.","The OSPF cost|It is not OSPF.","The interface bandwidth|It is not bandwidth."],
 "The first value is the administrative distance.")
X(A,"2.2","Which TWO statements about 802.1Q trunks are correct? Select TWO.",
 ["Frames carry a VLAN tag","The native VLAN is sent untagged"],["Each VLAN needs a separate physical link|One trunk carries many.","Trunks work only between routers|They connect switches.","The tag is removed at every switch hop|It stays on the trunk."],
 "802.1Q tags frames, with the native VLAN untagged.")
X(V,"4.9","Which TWO protocols are commonly used to transfer files to or from network devices? Select TWO.",
 ["TFTP","SCP"],["ARP|It resolves addresses.","STP|It prevents loops.","CDP|It discovers neighbours."],
 "TFTP and SCP move files to and from devices.")
X(N,"5.4","Which TWO practices improve device password security? Select TWO.",
 ["Use enable secret instead of enable password","Use unique credentials with AAA"],["Share one password among all engineers|It lacks accountability.","Store passwords in clear text|It is insecure.","Use the default vendor password|It is widely known."],
 "Hashed secrets and individual AAA accounts improve security.")
