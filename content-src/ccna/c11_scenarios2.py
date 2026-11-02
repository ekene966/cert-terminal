"""CCNA scenarios batch 2. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
F="Fundamentals";A="Access";C="Connectivity";V="Services";N="Net-Security";U="Automation"
S(F,"1.6","Which subnet does host 172.16.37.200/21 belong to?",
 "172.16.32.0/21",["172.16.37.0/21|The /21 block size is 8 in the third octet, so it starts at 32.","172.16.36.0/21|36 is not a /21 boundary.","172.16.40.0/21|40 starts the next block."],
 "A /21 uses blocks of 8 in the third octet; 37 falls in 32 to 39.")
S(F,"1.6","A network needs 500 hosts per subnet. Which mask is the smallest that fits?",
 "255.255.254.0",["255.255.255.0|This supports only 254 hosts.","255.255.252.0|This works but is larger than needed.","255.255.255.128|This supports only 126 hosts."],
 "A /23 offers 510 usable hosts.")
S(F,"1.6","How many usable hosts does a /28 subnet provide?",
 "14",["16|This counts the network and broadcast addresses.","30|This is a /27.","6|This is a /29."],
 "A /28 has 16 addresses, with 2 reserved.")
S(F,"1.8","A router interface is configured with the address below. Which prefix identifies its link-local address type?\n```\ninterface Gi0/0\n ipv6 address fe80::1 link-local\n```",
 "fe80::/10",["fc00::/7|This is unique local space.","2000::/3|This is global unicast space.","ff00::/8|This is multicast space."],
 "Link-local addresses come from fe80::/10.")
S(F,"1.2","A PC can ping its default gateway but not a server on another subnet. The gateway can ping the server. What should be checked first on the PC?",
 "The default gateway setting and the subnet mask",["The server's duplex setting|The gateway already reaches the server.","The spanning-tree root bridge|The PC can reach its gateway.","The router's NTP stratum|Time is not involved."],
 "Reaching the gateway but not beyond points at a PC gateway or mask problem.")
S(F,"1.3","A cable tester shows pins 1 and 2 on one end connect to pins 3 and 6 on the other. Which cable type is this?",
 "A crossover cable",["A straight-through cable|Pins match one to one.","A rollover cable|This reverses all eight pins.","A fibre patch cable|It is not copper pins."],
 "Crossover cables swap the transmit and receive pairs.")
S(F,"1.9","Which wireless standard feature lets a 6 GHz-capable access point serve many clients simultaneously with lower latency?",
 "Wi-Fi 6E with OFDMA",["802.11b|This is an old 2.4 GHz standard.","802.11a at 5 GHz|This is older and lacks OFDMA.","Bluetooth Low Energy|This is a personal area technology."],
 "Wi-Fi 6 and 6E use OFDMA to serve multiple clients efficiently.")
S(A,"2.1","A technician creates VLAN 50 but PCs in it get no connectivity. The configuration is shown. What is missing?\n```\nSW1(config)# vlan 50\nSW1(config-vlan)# name STAFF\nSW1(config)# interface Fa0/9\nSW1(config-if)# switchport mode access\n```",
 "switchport access vlan 50 on the interface",["switchport mode trunk on the interface|The port is meant for an access host.","spanning-tree vlan 50 root|This sets the root bridge.","ip routing on the switch|Layer 3 routing is not the gap."],
 "The port must be assigned to the VLAN.")
S(A,"2.1","Which command shows only which ports are assigned to each VLAN?",
 "show vlan brief",["show interfaces trunk|This shows trunk ports.","show mac address-table|This lists learned MACs.","show spanning-tree|This shows the tree."],
 "show vlan brief lists VLANs and their access ports.")
S(A,"2.2","Two switches are connected by a trunk. One end is set to dynamic desirable and the other to access. What is the result?",
 "No trunk forms, and the link works as an access link",["A trunk forms automatically|An access port does not negotiate.","The link is err-disabled|This is not what DTP does here.","Both ends become routed ports|DTP does not create routed ports."],
 "An access port does not agree to trunk, so the link stays an access link.")
S(A,"2.4","Both ends of an EtherChannel are set as shown, but the bundle does not form. Why?\n```\nSW1: channel-group 1 mode active   (LACP)\nSW2: channel-group 1 mode on\n```",
 "LACP on one side and static on the other do not negotiate",["Both sides use PAgP|LACP is configured on SW1.","Active and on modes work together|They do not negotiate.","The channel group numbers must differ|They match here."],
 "The 'on' mode does not send LACP packets.")
S(A,"2.5","Which STP port role carries traffic toward the root bridge on a non-root switch?",
 "Root port",["Designated port|This forwards for a segment away from the root.","Blocked port|This does not forward.","Alternate port|This is a backup path."],
 "Each non-root switch selects one root port.")
S(A,"2.5","A PC plugged into an access port waits 30 seconds before network access. Which feature removes the delay safely?",
 "PortFast on the access port with BPDU guard",["Root guard on the access port|This protects the root role.","Loop guard on the access port|This protects against unidirectional links.","Trunk mode on the port|This is wrong for a PC."],
 "PortFast puts edge ports straight into forwarding.")
S(A,"2.7","Which protocol advertises a device's name, model and connected port to neighbours and is vendor neutral?",
 "LLDP",["CDP|This is Cisco proprietary.","NTP|This sets time.","SNMP|This is for monitoring."],
 "LLDP is the IEEE standard neighbour discovery protocol.")
S(A,"2.6","An AP in FlexConnect mode loses its link to the WLC. What happens to local clients?",
 "They can keep using locally switched WLANs",["All clients are disconnected immediately|Local switching can continue.","The AP reboots every minute|It does not.","The AP becomes a router|It does not."],
 "FlexConnect allows local switching and operation during WAN loss.")
S(C,"3.1","A router has two routes to the same prefix, one from OSPF and one from EIGRP. Which is installed?",
 "The EIGRP route, because its administrative distance is lower",["The OSPF route because it uses cost|Metrics are compared only within a protocol.","Both routes always|Load balancing needs equal AD and metric within a protocol.","Neither, because of conflict|The lowest AD wins."],
 "Internal EIGRP has AD 90 and OSPF has 110.")
S(C,"3.1","Which route in the output is a candidate default route?\n```\nS*   0.0.0.0/0 [1/0] via 203.0.113.1\nC    10.0.0.0/24 is directly connected, Gi0/0\nO    10.1.0.0/16 [110/20] via 10.0.0.2\n```",
 "The static route to 0.0.0.0/0 marked with an asterisk",["The connected route to 10.0.0.0/24|It is a directly connected network.","The OSPF route to 10.1.0.0/16|It is a specific route.","None, since defaults are never shown|The asterisk marks the candidate default."],
 "An asterisk marks the candidate default route.")
S(C,"3.3","A static route to 192.168.50.0/24 uses next hop 10.0.0.2, but pings fail while the next hop is reachable. What else may be wrong?",
 "The remote router has no return route to the source network",["The router needs a newer IOS|This is unlikely.","The static route needs a lower metric|Metric is not the issue.","The interface needs a longer cable|Reachability to the next hop already works."],
 "Two-way communication needs routes in both directions.")
S(C,"3.4","Which OSPF setting must match between two routers on a link for them to become neighbours?",
 "Area ID and hello and dead timers",["The router ID|Router IDs must be unique.","The interface description|Descriptions do not matter.","The hostname|Hostnames do not matter."],
 "Hello and dead timers, area and authentication must match.")
S(C,"3.4","On a multi-access segment, which router becomes the OSPF DR?",
 "The router with the highest priority, then highest router ID",["The router with the lowest router ID|Higher wins.","The router with the most OSPF neighbours|The number of neighbours does not decide the election.","The router with the most interfaces|Interfaces do not decide."],
 "DR election uses highest priority, then highest router ID.")
S(C,"3.5","A router in an HSRP group stops being active after its uplink fails. Which setting made the standby router take over?",
 "Interface tracking that lowers the priority",["A longer hello timer on the interface|This slows detection.","A new VLAN on the access switch|This is unrelated.","DHCP snooping on the access switch|This is unrelated."],
 "Tracking reduces priority so the standby preempts.")
S(V,"4.1","An inside host 10.0.0.5 reaches the internet and the translation table is shown. What type of NAT is this?\n```\nPro Inside global        Inside local\ntcp 203.0.113.9:1025     10.0.0.5:51000\ntcp 203.0.113.9:1026     10.0.0.6:51002\n```",
 "PAT, with many hosts sharing one global address",["Static one-to-one NAT for every host|Different inside hosts share one global address.","Dynamic NAT with a pool only for each host|Ports differ, showing overload.","No NAT|Translations are clearly present."],
 "PAT maps many hosts to one address using different ports.")
S(V,"4.3","A client sends a DHCP Discover. In what order do the next messages occur?",
 "Offer, Request, Acknowledge",["Request, Offer, Acknowledge|The server offers before the client requests.","Acknowledge, Offer, Request|Acknowledge comes last.","Offer, Acknowledge, Request|Acknowledge follows the request."],
 "DORA: Discover, Offer, Request, Acknowledge.")
S(V,"4.2","A router must use 192.0.2.10 as its time source. Which command does this?",
 "ntp server 192.0.2.10",["ntp master 3|This makes it a source.","clock set 192.0.2.10|This sets a manual time.","snmp-server host 192.0.2.10|This sends traps."],
 "ntp server points a device at an upstream source.")
S(V,"4.4","An engineer wants only warning and more severe messages sent to a syslog server. Which command achieves this?",
 "logging trap warnings",["logging console debugging|This sends debug to the console.","logging buffered 4096|This sets the buffer size.","service timestamps log datetime|This adds timestamps."],
 "logging trap sets the minimum severity sent to the server.")
S(V,"4.5","An administrator wants SNMP polling that is authenticated and encrypted. Which version and level should be used?",
 "SNMPv3 with authPriv",["SNMPv2c with a community string|Community strings are clear text.","SNMPv1 with a read-only community|This is clear text.","SNMPv3 with noAuthNoPriv|This has no security."],
 "authPriv provides authentication and privacy.")
S(V,"4.6","A switch must be reachable by a name, and a DNS server is at 8.8.8.8. Which commands are needed?",
 "ip name-server 8.8.8.8 and ip domain-lookup",["ip dns server only|This makes the router a DNS server.","ntp server 8.8.8.8|This configures time.","ip helper-address 8.8.8.8|This forwards broadcasts."],
 "Name resolution needs a server and lookup enabled.")
S(V,"4.7","Which QoS mechanism guarantees a share of bandwidth to voice during congestion by placing it in a strict-priority queue?",
 "LLQ",["WRED|This drops packets to avoid congestion.","FIFO|There is no priority.","Policing|This limits rates."],
 "Low latency queuing gives strict priority to voice.")
S(V,"4.8","Two routers use HSRPv2. Which multicast address do hello packets use?",
 "224.0.0.102",["224.0.0.5|This is OSPF.","224.0.0.9|This is RIPv2.","224.0.0.10|This is EIGRP."],
 "HSRPv2 uses 224.0.0.102.")
S(N,"5.1","An attacker sends many DHCP requests with spoofed MAC addresses to exhaust the pool. Which switch feature mitigates this?",
 "DHCP snooping with rate limiting",["Root guard|This protects STP.","Port mirroring|This copies traffic.","NTP authentication|This protects time."],
 "DHCP snooping limits untrusted DHCP traffic.")
S(N,"5.7","Which feature validates ARP replies against the DHCP snooping binding table?",
 "Dynamic ARP inspection",["Port security|This limits MACs.","BPDU guard|This protects STP.","VTP pruning|This limits VLAN traffic."],
 "DAI blocks forged ARP responses.")
S(N,"5.7","Which feature shuts a port that receives BPDUs when it is configured as an edge port?",
 "BPDU guard",["Root guard|This blocks superior BPDUs.","Loop guard|This watches for lost BPDUs.","Port security|This tracks MAC addresses."],
 "BPDU guard disables PortFast ports on BPDU arrival.")
S(N,"5.5","Which IPsec protocol provides both encryption and authentication of the payload?",
 "ESP",["AH|This authenticates but does not encrypt.","GRE|This only encapsulates.","IKE phase 1 only|This negotiates keys."],
 "ESP provides confidentiality and integrity.")
S(N,"5.6","Which ACL type can filter on source and destination addresses and ports, and is normally placed close to the source?",
 "Extended ACL",["Standard ACL|This matches source only.","Named standard ACL|This still matches the source address only.","VLAN map ACL|This applies to VLAN traffic."],
 "Extended ACLs match more fields and are placed close to the source.")
S(N,"5.6","A standard ACL is applied outbound but blocks traffic from the wrong hosts. Which rule of thumb explains the misplacement?",
 "Standard ACLs should be placed close to the destination",["They should be placed near the source|This is for extended ACLs.","They must be applied on VTY lines|They can be applied to interfaces.","They need an implicit permit|There is an implicit deny."],
 "Standard ACLs match only source, so are placed near the destination.")
S(N,"5.9","A company wants to ensure that users cannot connect an unmanaged switch to an access port. Which feature helps?",
 "Port security with a MAC limit",["Increasing VTP version|This is not relevant.","OSPF authentication|This is for routing.","Proxy ARP|This is not a control."],
 "Limiting MACs per port blocks extra devices.")
S(U,"6.1","Which management approach uses a central controller to push policy to devices, replacing per-device CLI?",
 "Software-defined networking",["Spanning tree|This prevents loops.","NAT overload|This translates addresses.","DHCP relay|This forwards requests."],
 "SDN centralises control and policy.")
S(U,"6.3","Which tool is agentless and uses SSH with YAML playbooks to configure devices?",
 "Ansible",["Puppet agent mode|This uses agents.","Chef client|This uses agents.","SNMP trap|This is for events."],
 "Ansible connects over SSH and uses YAML playbooks.")
S(U,"6.4","Which northbound interface style uses HTTP verbs and URLs to manage resources?",
 "REST API",["SNMPv1|This is a polling protocol.","CLI over console|This is not an API.","ARP|This resolves addresses."],
 "REST uses HTTP methods on resources.")
S(U,"6.5","Which HTTP method is normally used to create a new resource through a REST API?",
 "POST",["GET|This reads.","DELETE|This removes.","HEAD|This reads headers."],
 "POST creates resources.")
S(U,"6.6","A network team wants to store device configurations in a repository with history and review. Which concept does this describe?",
 "Version control with a source of truth",["Spanning tree|This is a Layer 2 protocol.","DHCP|This assigns addresses.","Port mirroring|This copies traffic."],
 "Version control tracks configuration changes over time.")
