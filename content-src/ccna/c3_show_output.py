from qlib import Q
C="Connectivity";F="Fundamentals";A="Access";S="Services";N="Net-Security"

# ===== 3.1 reading the routing table =====
RT1="""R1# show ip route
Gateway of last resort is 10.0.12.2 to network 0.0.0.0

S*    0.0.0.0/0 [1/0] via 10.0.12.2
      10.0.0.0/8 is variably subnetted, 2 subnets, 2 masks
C        10.0.12.0/24 is directly connected, GigabitEthernet0/0
L        10.0.12.1/32 is directly connected, GigabitEthernet0/0
O     172.16.5.0/24 [110/20] via 10.0.12.2, 00:02:11, GigabitEthernet0/0"""
Q(C,"3.1","R1 has the routing table below. Which entry does R1 use to forward a packet destined for 172.16.5.9?\n```\n"+RT1+"\n```",
 "The OSPF route to 172.16.5.0/24, because it is the longest matching prefix",
 [("The default route, because its administrative distance of 1 is lower than OSPF's 110","Administrative distance only decides between routes to the same prefix. A more specific prefix always wins first."),
  ("The connected route 10.0.12.0/24, because it is directly connected","That prefix does not contain 172.16.5.9, so it cannot match."),
  ("None of them, because there is no host route for 172.16.5.9","A host route is not required. Any prefix that contains the address can match, and the longest one wins.")],
 "Routers choose the matching route with the longest prefix length first. /24 beats /0, so the OSPF route is used. Administrative distance and metric only break ties between routes with the same prefix.")
Q(C,"3.1","What does the number 65 represent in this routing table entry?\n```\nO     192.168.50.0/24 [110/65] via 10.1.1.2, 00:00:41, Serial0/0/0\n```",
 "The OSPF cost (metric) to reach 192.168.50.0/24",
 [("The administrative distance of OSPF","The administrative distance is the first number in the brackets, 110."),
  ("The number of routers between R1 and the network","OSPF uses cost based on bandwidth, not hop count."),
  ("The age of the route in seconds","The age is the time shown after the next hop, 00:00:41.")],
 "In [AD/metric] the first number is the administrative distance (110 for OSPF) and the second is the metric, which for OSPF is the cumulative interface cost.")
Q(C,"3.1","Which route in this table is the router's own interface address?\n```\nC     192.168.1.0/24 is directly connected, GigabitEthernet0/1\nL     192.168.1.1/32 is directly connected, GigabitEthernet0/1\nS     10.9.0.0/16 [1/0] via 192.168.1.254\nO     10.8.0.0/16 [110/2] via 192.168.1.253, 00:10:02, GigabitEthernet0/1\n```",
 "The L route, 192.168.1.1/32",
 [("The C route, 192.168.1.0/24","The C route is the connected network, not a single address."),
  ("The S route, 10.9.0.0/16","This is a static route to a remote network."),
  ("The O route, 10.8.0.0/16","This is a route learned from an OSPF neighbour.")],
 "A local (L) route is a /32 host route for the address configured on the interface. The connected (C) route covers the whole subnet.")
Q(C,"3.1","The routing table has no default route. What does R1 do with a packet for 8.8.8.8?\n```\nR1# show ip route\nGateway of last resort is not set\n\nC     192.168.1.0/24 is directly connected, GigabitEthernet0/0\nL     192.168.1.1/32 is directly connected, GigabitEthernet0/0\nS     192.168.2.0/24 [1/0] via 192.168.1.2\n```",
 "It drops the packet and may send an ICMP destination unreachable",
 [("It forwards the packet out the first interface","Routers never forward without a matching route."),
  ("It sends the packet to the next hop of the static route","The static route only matches 192.168.2.0/24, not 8.8.8.8."),
  ("It floods the packet out every interface","Flooding is what a switch does with unknown frames, not what a router does with packets.")],
 "With no matching route and no gateway of last resort, the router discards the packet and typically returns an ICMP unreachable message to the sender.")
Q(C,"3.3","A floating static route is configured and appears in the table as shown. What does the 200 mean?\n```\nR1# show ip route 192.168.2.0\nRouting entry for 192.168.2.0/24\n  Known via \"static\", distance 200, metric 0\n  Routing Descriptor Blocks:\n  * 10.0.13.3\n```",
 "The route is used only if no route with a lower distance exists",
 [("The route has a metric of 200 and is always preferred","200 here is the administrative distance, and a higher distance is less preferred."),
  ("The next hop is 200 milliseconds away","Distance is not a time measurement."),
  ("The route expires after 200 seconds","Static routes do not expire on their own.")],
 "The default administrative distance for a static route is 1. Setting it higher than the primary route's distance makes it a backup that appears in the table only when the better route is removed.")
Q(C,"3.2","R1 has an OSPF route and a static route to the same prefix. Which route enters the routing table?\n```\nip route 10.20.0.0 255.255.0.0 10.1.1.9\n! OSPF also learns 10.20.0.0/16 via 10.1.1.2 with distance 110\n```",
 "The static route, because 1 is a lower administrative distance than 110",
 [("The OSPF route, because dynamic routes are always preferred","Static routes have a lower default distance than OSPF."),
  ("Both, and the router balances traffic equally","Load balancing happens only between equal routes from the same source."),
  ("Neither, because the two routes conflict","The router simply picks the lower distance. Conflicts are normal.")],
 "When different sources offer the same prefix, the lowest administrative distance wins: connected 0, static 1, EIGRP 90, OSPF 110, RIP 120.")
Q(C,"3.1","Which statement about this OSPF route is correct?\n```\nO IA  10.5.0.0/16 [110/75] via 10.0.0.2, 00:03:15, GigabitEthernet0/0\n```",
 "The network was learned from OSPF and is in a different area",
 [("The network was learned from a RIP neighbour","The O code means OSPF. RIP is R."),
  ("The network is directly connected to this router","Connected networks use the C code."),
  ("The route is an external route redistributed into OSPF","External routes use E1 or E2.")],
 "O IA means OSPF inter-area: the destination is in another OSPF area of the same autonomous system.")

# ===== 1.4 interface status =====
IB="""R1# show ip interface brief
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0     192.168.1.1     YES manual up                    up
GigabitEthernet0/1     10.0.0.1        YES manual administratively down down
GigabitEthernet0/2     10.0.1.1        YES manual down                  down
GigabitEthernet0/3     10.0.2.1        YES manual up                    down"""
Q(F,"1.4","Why is GigabitEthernet0/1 not working?\n```\n"+IB+"\n```",
 "An administrator entered the shutdown command on the interface",
 [("The cable is unplugged or damaged","A physical fault shows as down/down, not administratively down."),
  ("There is a duplex mismatch with the neighbour","A mismatch lets the interface come up and then causes errors."),
  ("The interface has no IP address","The interface has the address 10.0.0.1.")],
 "Administratively down means the interface was disabled with the shutdown command. Fix it with no shutdown in interface configuration mode.")
Q(F,"1.4","GigabitEthernet0/2 shows down/down. Which problem fits best?\n```\n"+IB+"\n```",
 "A Layer 1 problem such as a missing or faulty cable, or a powered-off neighbour",
 [("A Layer 2 encapsulation mismatch","That is the up/down case, where the line is up but the protocol is down."),
  ("The interface was shut down by an administrator","That would read administratively down."),
  ("A wrong default gateway on the connected host","The status codes reflect the link, not the end host's settings.")],
 "Status down with protocol down means no physical signal is detected. Check the cable, the port at the other end, and whether the neighbour is powered on and enabled.")
Q(F,"1.4","GigabitEthernet0/3 shows up/down. What kind of problem does this usually indicate?\n```\n"+IB+"\n```",
 "A Layer 2 problem such as an encapsulation or keepalive mismatch",
 [("A Layer 1 problem such as an unplugged cable","An unplugged cable gives down/down, because there is no carrier."),
  ("A routing protocol misconfiguration","Routing protocols do not change the interface status codes."),
  ("An IP address overlap with another interface","An overlap is rejected when you configure it and does not produce up/down.")],
 "The first status word is the physical line (Layer 1) and the protocol column is Layer 2. Up/down means signal is present but the data link protocol is not working, for example mismatched encapsulation or clocking on a serial link.")
Q(F,"1.4","Which interface in this output can currently forward traffic?\n```\n"+IB+"\n```",
 "Only GigabitEthernet0/0, which is up/up",
 [("All four interfaces, because they all have IP addresses","An address alone does not make an interface usable."),
  ("GigabitEthernet0/0 and GigabitEthernet0/3, because their status is up","Both the status and the protocol must be up."),
  ("GigabitEthernet0/1 and GigabitEthernet0/2, because they are configured","Neither is up, so neither forwards traffic.")],
 "An interface is operational only when both the status and the protocol columns say up.")
Q(F,"1.4","The switch port shows these counters. What is the most likely cause?\n```\nSW1# show interfaces fa0/3\nFastEthernet0/3 is up, line protocol is up (connected)\n  Half-duplex, 100Mb/s, media type is 10/100BaseTX\n     0 runts, 0 giants, 0 throttles\n     2150 late collision, 0 deferred\n```",
 "A duplex mismatch with the connected device",
 [("The port is assigned to the wrong VLAN for the connected user","VLAN membership does not produce collision counters."),
  ("The switch is running out of memory and dropping frames","Memory problems would show other symptoms, not late collisions on a single port."),
  ("A routing loop sends the same packets back and forth","Routing loops are a Layer 3 problem and do not create collision counters.")],
 "Late collisions on a half-duplex port are a classic sign of a duplex mismatch: the full-duplex neighbour sends whenever it wants. Set both ends to the same speed and duplex, or use auto-negotiation on both.")
Q(F,"1.4","A port shows many CRC errors but no collisions. Which cause is most likely?\n```\nSW1# show interfaces gi0/5\n  Full-duplex, 1000Mb/s\n     8420 input errors, 8420 CRC, 0 frame, 0 overrun\n     0 collisions, 0 late collision\n```",
 "A damaged cable, a bad connector, or electrical interference",
 [("A VLAN mismatch between the two switches","A VLAN mismatch does not corrupt frames."),
  ("The interface has been shut down","A shutdown interface would not be counting input."),
  ("A missing default gateway","The gateway is a Layer 3 setting and has no effect on CRC counters.")],
 "CRC errors mean frames arrived damaged. On a full-duplex link with no collisions, the usual causes are bad cabling, connectors or interference.")
Q(F,"1.4","A ping shows this result. What does the first dot mean?\n```\nR1# ping 192.168.1.20\nType escape sequence to abort.\nSending 5, 100-byte ICMP Echos to 192.168.1.20, timeout is 2 seconds:\n.!!!!\nSuccess rate is 80 percent (4/5)\n```",
 "The first echo timed out while the router resolved the address with ARP",
 [("The destination is a router that dropped the packet","A router returning an error would show U."),
  ("The link is failing and will drop more packets","The remaining four succeeded, which is normal behaviour."),
  ("The packet exceeded the MTU","An MTU problem would not hit only the first packet.")],
 "The first ping often fails because the router has no ARP entry yet. After ARP completes, the following replies (!) succeed. A dot means timeout, ! means a reply, U means unreachable.")
Q(C,"3.2","What does this ping output tell you?\n```\nR1# ping 10.50.0.9\nSending 5, 100-byte ICMP Echos to 10.50.0.9, timeout is 2 seconds:\nUUUUU\nSuccess rate is 0 percent (0/5)\n```",
 "A router replied that the destination is unreachable",
 [("The destination host is powered off and silent","A silent host gives timeouts (dots), not unreachable messages."),
  ("Only the first packet was lost while ARP completed","That pattern is a single dot followed by exclamation marks."),
  ("The replies are arriving later than the timeout","Delay is shown as dots, not as U.")],
 "U means an ICMP destination unreachable message came back, typically from a router that has no route to the destination. Check the routing table with show ip route.")

# ===== 2.1 / 2.2 VLANs and trunks =====
VB="""SW1# show vlan brief
VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Fa0/5, Fa0/6, Fa0/7, Fa0/8
10   SALES                            active    Fa0/1, Fa0/2
20   ENGINEERING                      active    Fa0/3
99   NATIVE                           active"""
Q(A,"2.1","A PC on Fa0/4 cannot reach anything and Fa0/4 is not listed under any VLAN. What is the most likely reason?\n```\n"+VB+"\n```",
 "The port is a trunk, which this command does not list",
 [("The port has been shut down by an administrator","Shut down access ports are still listed under their VLAN."),
  ("The port is a member of the default VLAN 1","Ports in VLAN 1 would be listed next to Fa0/5 and so on."),
  ("The port belongs to VLAN 30, which does not exist","The output does not show a port assigned to VLAN 30.")],
 "show vlan brief lists access ports by VLAN. Trunk ports do not appear, so a missing port is usually a trunk (or a routed port). Check it with show interfaces trunk.")
Q(A,"2.1","Fa0/3 should be in the same VLAN as Fa0/1 and Fa0/2 but its user cannot reach them. What fixes it?\n```\n"+VB+"\n```",
 "Move Fa0/3 to VLAN 10 with switchport access vlan 10",
 [("Create VLAN 20 on the switch","VLAN 20 already exists and is active."),
  ("Change Fa0/3 to a trunk port","A trunk would not place the PC in a VLAN."),
  ("Add Fa0/3 to the native VLAN 99","The native VLAN is for untagged trunk traffic, not user access.")],
 "Ports in different VLANs are in different broadcast domains. Fa0/3 is in VLAN 20 while Fa0/1 and Fa0/2 are in VLAN 10.")
TR="""SW1# show interfaces trunk
Port        Mode         Encapsulation  Status        Native vlan
Gi0/1       on           802.1q         trunking      99

Port        Vlans allowed on trunk
Gi0/1       10,20,99

Port        Vlans allowed and active in management domain
Gi0/1       10,99

Port        Vlans in spanning tree forwarding state and not pruned
Gi0/1       10,99"""
Q(A,"2.2","Hosts in VLAN 20 cannot cross the trunk, although VLAN 20 is in the allowed list. Why?\n```\n"+TR+"\n```",
 "VLAN 20 does not exist on this switch, so it is not active on the trunk",
 [("The native VLAN must be 20 for the trunk to carry it","The native VLAN only affects untagged traffic."),
  ("The trunk encapsulation is wrong","The trunk is up and uses 802.1Q."),
  ("Spanning tree has shut the trunk port down","The port is trunking and VLAN 10 is forwarding.")],
 "A VLAN must be both allowed and created to pass over a trunk. VLAN 20 is allowed but missing from the active list, so create it on SW1 with vlan 20.")
Q(A,"2.2","What does this log message mean?\n```\n%CDP-4-NATIVE_VLAN_MISMATCH: Native VLAN mismatch discovered on GigabitEthernet0/1 (1), with SW2 GigabitEthernet0/1 (99).\n```",
 "The two ends of the trunk use different native VLANs",
 [("The trunk allows too many VLANs","The message is about the native VLAN, not the allowed list."),
  ("The access VLAN on the port is missing","The message refers to a trunk link."),
  ("The switch ports have mismatched speeds","Speed mismatch is reported differently.")],
 "CDP found that one side has native VLAN 1 and the other VLAN 99. Configure the same native VLAN on both ends with switchport trunk native vlan 99.")
Q(A,"2.2","A trunk carries VLANs 10 and 20. An administrator enters the following command. What is the result?\n```\nSW1(config)# interface gi0/1\nSW1(config-if)# switchport trunk allowed vlan 30\n```",
 "Only VLAN 30 is allowed, replacing the previous list",
 [("VLAN 30 is added to VLANs 10 and 20","Adding requires the add keyword."),
  ("The command is rejected because VLAN 30 is new","The command accepts any VLAN number in the allowed list."),
  ("All VLANs are allowed again","The reset command is switchport trunk allowed vlan all (or no switchport trunk allowed vlan).")],
 "switchport trunk allowed vlan replaces the whole list. Use switchport trunk allowed vlan add 30 to extend it.")

# ===== 3.4 OSPF =====
ON="""R1# show ip ospf neighbor
Neighbor ID     Pri   State           Dead Time   Address         Interface
2.2.2.2           1   FULL/DR         00:00:36    10.0.0.2        GigabitEthernet0/0
3.3.3.3           1   2WAY/DROTHER    00:00:33    10.0.0.3        GigabitEthernet0/0
4.4.4.4           1   FULL/BDR        00:00:31    10.0.0.4        GigabitEthernet0/0"""
Q(C,"3.4","Neighbor 3.3.3.3 stays in the 2WAY state. Is something wrong?\n```\n"+ON+"\n```",
 "No, two DROTHERs on one segment stay in 2WAY",
 [("Yes, the hello timers do not match between the routers","A hello mismatch would prevent the neighbour from appearing at all."),
  ("Yes, the MTU does not match on the two interfaces","An MTU mismatch usually leaves a neighbour in EXSTART or EXCHANGE."),
  ("Yes, the neighbour is configured in a different area","An area mismatch prevents the adjacency from forming.")],
 "On a multi-access segment OSPF routers form full adjacencies only with the DR and BDR. Two DROTHER routers stop at 2WAY, which is normal.")
Q(C,"3.4","Which router is the Designated Router on this segment?\n```\n"+ON+"\n```",
 "2.2.2.2",
 [("3.3.3.3","This neighbour is a DROTHER."),
  ("4.4.4.4","This neighbour is the BDR."),
  ("R1, because it has the lowest priority","The output states the state of each neighbour, and R1's own role is not the DR.")],
 "The state column shows FULL/DR for the neighbour that is the DR. FULL/BDR is the backup and 2WAY/DROTHER is a router that is neither.")
Q(C,"3.4","A neighbour is stuck as shown. What is the most common cause?\n```\nR1# show ip ospf neighbor\nNeighbor ID     Pri   State           Dead Time   Address         Interface\n3.3.3.3           0   EXSTART/-       00:00:37    10.0.13.3       GigabitEthernet0/1\n```",
 "An MTU mismatch between the two interfaces",
 [("Different OSPF process IDs on the routers","Process IDs are locally significant and do not stop adjacency."),
  ("A different router priority on the neighbour","Priority only affects DR election."),
  ("A different interface cost on the link","Cost affects path choice, not whether the adjacency forms.")],
 "Stuck in EXSTART or EXCHANGE is the classic sign of an MTU mismatch, because the database description packets cannot be exchanged.")
Q(C,"3.4","Which mismatch prevents two OSPF routers from becoming neighbours?",
 "A different hello interval on the shared link",
 [("A different OSPF process ID on each router","Process IDs are only locally significant."),
  ("A different router ID format on each router","Each router just needs a unique router ID."),
  ("A different interface cost on each end","Cost can differ and does not stop the adjacency.")],
 "Hello and dead intervals, area ID, subnet and mask, authentication and stub flags must match on both ends. Process ID, cost and priority do not have to match.")
Q(C,"3.4","No router-id command is configured on R1. Which router ID does OSPF choose?\n```\nR1# show ip interface brief\nInterface              IP-Address      OK? Method Status                Protocol\nGigabitEthernet0/0     10.0.12.1       YES manual up                    up\nGigabitEthernet0/1     192.168.1.1     YES manual up                    up\nLoopback0              10.255.255.1    YES manual up                    up\n```",
 "10.255.255.1, because a loopback address is preferred",
 [("192.168.1.1, because it is the highest address","A loopback address is considered before physical interfaces, even when it is lower."),
  ("10.0.12.1, because it is the lowest address","OSPF does not choose the lowest address."),
  ("0.0.0.0, because none was configured","Without a configured ID, OSPF picks an address automatically.")],
 "OSPF uses a configured router-id first, then the highest loopback IP, then the highest active physical interface IP. Setting router-id explicitly avoids surprises.")

# ===== 5.6 ACLs =====
Q(N,"5.6","Host 192.168.1.50 is still permitted. Why?\n```\nR1# show access-lists\nStandard IP access list 5\n    10 permit 192.168.1.0, wildcard bits 0.0.0.255\n    20 deny   192.168.1.50\n```",
 "Line 10 permits the whole subnet first, so line 20 is never reached",
 [("The wildcard mask must be replaced by a subnet mask","Wildcard masks are correct for ACLs."),
  ("Standard ACLs cannot deny a single host address","A host entry works fine when it comes first."),
  ("The implicit deny at the end overrides line 20","The implicit deny is only at the end and applies to unmatched packets.")],
 "ACLs are processed top down and stop at the first match. Put the specific deny before the broader permit, or remove and re-add the lines in the right order.")
Q(N,"5.6","Users report that nothing works after this ACL is applied inbound on the LAN interface. What is the cause?\n```\nR1# show access-lists\nExtended IP access list BLOCK_FTP\n    10 deny tcp any any eq ftp\n```",
 "The implicit deny any at the end drops all other traffic",
 [("FTP uses UDP so the rule is invalid","FTP uses TCP, so the rule is valid."),
  ("Extended ACLs cannot be named","Named extended ACLs are allowed."),
  ("The ACL needs a higher sequence number","The sequence number does not matter here.")],
 "Every ACL ends with an invisible deny. A list that only has deny entries blocks everything. Add permit ip any any at the end.")
Q(N,"5.6","Which traffic does ACL 10 filter on GigabitEthernet0/1?\n```\nR1# show ip interface gi0/1\n  Outgoing access list is 10\n  Inbound  access list is not set\n```",
 "Packets leaving the router through GigabitEthernet0/1",
 [("Packets arriving on GigabitEthernet0/1","That would be an inbound list."),
  ("Packets in both directions on the interface","Only the outgoing direction has a list."),
  ("Packets generated by the router itself","Router-originated traffic is not filtered by outbound ACLs on interfaces.")],
 "Outgoing access list means the ACL is checked as traffic leaves through that interface. Inbound is checked as traffic enters.")

# ===== 4.1 NAT =====
NT="""R1# show ip nat translations
Pro Inside global      Inside local       Outside local      Outside global
tcp 203.0.113.2:1024   192.168.1.10:1024  8.8.8.8:80         8.8.8.8:80
tcp 203.0.113.2:1025   192.168.1.11:1025  8.8.8.8:80         8.8.8.8:80"""
Q(S,"4.1","Which column shows the private address of the inside host?\n```\n"+NT+"\n```",
 "Inside local",
 [("Inside global","This is the public address that the outside world sees."),
  ("Outside local","This is the destination as seen from the inside."),
  ("Outside global","This is the destination as seen from the outside.")],
 "Inside local is the real address of the host on the inside network. Inside global is the translated address used on the outside.")
Q(S,"4.1","Which type of NAT produced these translations?\n```\n"+NT+"\n```",
 "PAT (overload), because many hosts share one address using different ports",
 [("Static NAT, because each host has a fixed mapping","Static NAT maps one address to one address without port changes."),
  ("Dynamic NAT with a pool of public addresses","Dynamic NAT uses several addresses. Here only 203.0.113.2 is used."),
  ("NAT64, because ports are translated","NAT64 translates between IPv6 and IPv4.")],
 "Both translations use the same inside global address with different port numbers. That is PAT, configured with the overload keyword.")
Q(S,"4.1","Inside hosts cannot reach the internet and the translation table is empty. Which problem fits?\n```\nip nat inside source list 1 interface gi0/1 overload\naccess-list 1 permit 10.1.1.0 0.0.0.255\n! the LAN uses 192.168.1.0/24\n```",
 "ACL 1 does not match the inside network, so nothing is translated",
 [("Overload cannot be used with an interface address","Overload with an interface is the standard PAT configuration."),
  ("The NAT command must use a pool","A pool is not required for PAT."),
  ("Standard ACLs cannot be used for NAT","Standard ACLs are used for NAT all the time.")],
 "The NAT rule only translates traffic that the ACL permits. The ACL permits 10.1.1.0/24 but the hosts are in 192.168.1.0/24, so nothing matches.")

# ===== 2.5 spanning tree =====
ST="""SW1# show spanning-tree vlan 1
VLAN0001
  Spanning tree enabled protocol rstp
  Root ID    Priority    32769
             Address     0019.e8a1.0001
             Cost        4
             Port        1 (GigabitEthernet0/1)
  Bridge ID  Priority    32769  (priority 32768 sys-id-ext 1)
             Address     0019.e8a1.00aa

Interface   Role Sts Cost      Prio.Nbr Type
Gi0/1       Root FWD 4         128.1    P2p
Gi0/2       Desg FWD 4         128.2    P2p
Fa0/3       Altn BLK 19        128.5    P2p"""
Q(A,"2.5","Is SW1 the root bridge for VLAN 1?\n```\n"+ST+"\n```",
 "No, the root bridge is reached through Gi0/1",
 [("Yes, because it has several forwarding ports in use","Many non-root switches have forwarding ports."),
  ("Yes, because its priority is 32769 like the root","The priority is the same on the root and on SW1."),
  ("No, because spanning tree is disabled on this VLAN","The output says spanning tree is enabled.")],
 "The Root ID address (0019.e8a1.0001) is different from the Bridge ID address (0019.e8a1.00aa), and the Root port points to Gi0/1. A root bridge would show the same address and the message This bridge is the root.")
Q(A,"2.5","What is the role of Fa0/3?\n```\n"+ST+"\n```",
 "Alternate port, blocking so a loop is prevented while it stays ready as a backup path",
 [("Root port, used to reach the root bridge","The root port is Gi0/1."),
  ("Designated port, forwarding frames onto its segment","Designated ports are forwarding, and Fa0/3 is blocking."),
  ("Disabled port, administratively shut down","A disabled port would not appear with the BLK state.")],
 "Altn BLK means an alternate port in discarding/blocking state. It provides a backup path to the root and takes over if the root port fails.")
Q(A,"2.5","Why is the bridge priority 32769 instead of 32768?\n```\nBridge ID  Priority    32769  (priority 32768 sys-id-ext 1)\n```",
 "The VLAN number (1) is added as the system ID extension",
 [("The switch has one more port than expected","The priority does not depend on the port count."),
  ("A penalty is added for being a non-root bridge","There is no such penalty."),
  ("The default priority differs for each switch model","The default is 32768 plus the VLAN ID.")],
 "With Rapid PVST+ the bridge priority is the configured value plus the VLAN ID. For VLAN 1 the value shown is 32768 + 1 = 32769.")
Q(A,"2.5","Which switch becomes the root bridge?\n```\nSwitch   Priority   MAC address\nSW-A     32769      0019.e8a1.0001\nSW-B     32769      0019.e8a1.00aa\nSW-C     4097       0019.e8ff.00cc\nSW-D     32769      0019.e8a1.0000\n```",
 "SW-C, because it has the lowest bridge priority",
 [("SW-D, because it has the lowest MAC address","The MAC address is only a tie-breaker after priority."),
  ("SW-A, because it is listed first","The order of the list has no effect."),
  ("SW-B, because it has the highest MAC address","The root is the lowest bridge ID, not the highest.")],
 "The root bridge has the lowest bridge ID, which is compared by priority first and MAC address second. SW-C has priority 4097 (4096 + VLAN 1).")

# ===== 2.4 EtherChannel =====
EC="""SW1# show etherchannel summary
Group  Port-channel  Protocol    Ports
------+-------------+-----------+---------------------------
1      Po1(SD)         LACP      Gi0/1(D)    Gi0/2(D)
2      Po2(SU)         LACP      Gi0/3(P)    Gi0/4(P)"""
Q(A,"2.4","What does Po1(SD) mean?\n```\n"+EC+"\n```",
 "It is a Layer 2 EtherChannel that is down",
 [("It is a Layer 3 EtherChannel that is in use","S stands for Layer 2, and Layer 3 would be R."),
  ("It is a Layer 2 EtherChannel that is in use","In use would be U, and D means down."),
  ("It is shut down and the member ports are suspended","Suspended members would use s, and the D flag means the members are down.")],
 "The first flag (S) means Layer 2 and the second (D) means down. Po2 is SU: Layer 2 and in use, with both members bundled (P).")
Q(A,"2.4","Both ends of a link are configured as shown. What is the result?\n```\nSW1(config-if)# channel-group 1 mode passive\nSW2(config-if)# channel-group 1 mode passive\n```",
 "No EtherChannel forms, because neither side initiates LACP negotiation",
 [("An EtherChannel forms using PAgP","Passive is an LACP mode, and PAgP uses auto and desirable."),
  ("An EtherChannel forms because passive accepts any request","A passive end only responds to LACP packets, and neither side sends them."),
  ("The ports form a trunk instead","A channel group does not turn into a trunk on its own.")],
 "LACP needs at least one end set to active. Active/active and active/passive work, while passive/passive does not.")

# ===== 2.3 CDP =====
Q(A,"2.3","Which statement about the first entry is correct?\n```\nSW1# show cdp neighbors\nDevice ID  Local Intrfce  Holdtme  Capability  Platform  Port ID\nR1         Gig 0/1        150      R S I       ISR4331   Gig 0/0\nSW2        Fas 0/24       165      S I         WS-C2960  Fas 0/24\n```",
 "SW1 reaches R1 on its Gig 0/1 port, and R1 uses its Gig 0/0 port",
 [("R1 reaches SW1 on its Gig 0/1 port","Local Intrfce is the port on the device where you ran the command."),
  ("R1 is a host because its capability code is R","R stands for router. A host would use H."),
  ("The neighbour is 150 hops away","Holdtme is the number of seconds before the entry expires.")],
 "Local Intrfce is the port on SW1. Port ID is the neighbour's port. Capability R means router, S means switch, H means host, and holdtime is in seconds.")
