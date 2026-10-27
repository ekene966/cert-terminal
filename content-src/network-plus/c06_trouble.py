from qlib import Q,Facts
T="N-Trouble"
METH=[("Identify the problem","Gather information, duplicate the problem, question users and identify symptoms"),("Establish a theory of probable cause","Question the obvious and consider multiple approaches"),("Test the theory to determine the cause","Confirm the theory or return to establish a new one"),("Establish a plan of action","Decide the steps and consider the impact before acting"),("Implement the solution or escalate","Apply the fix or pass the problem to someone else"),("Verify full system functionality","Confirm everything works and implement preventive measures"),("Document findings and outcomes","Record the symptoms, actions and results")]
Facts(T,"5.1",METH,"In the CompTIA troubleshooting method, which activity belongs to the step '{a}'?","Which troubleshooting step involves: {b}?",why="{a}: {b}.")
TOOLS=[("ping","Tests reachability and round-trip time using ICMP echo"),("traceroute","Shows each hop on the path to a destination on Linux and macOS"),("tracert","Shows each hop on the path to a destination on Windows"),("pathping","Combines ping and tracert statistics on Windows"),("nslookup","Queries DNS servers for records"),("dig","Flexible DNS query tool on Linux and macOS"),("ipconfig /all","Shows full IP configuration on Windows"),("ifconfig or ip addr","Shows interface configuration on Linux"),("arp -a","Shows the ARP cache"),("netstat","Lists connections and listening ports"),("nmap","Scans hosts for open ports and services"),("tcpdump","Command-line packet capture"),("Wireshark","Graphical packet analyzer"),("route print","Displays the routing table on Windows"),("ipconfig /flushdns","Clears the DNS resolver cache on Windows"),("ipconfig /release and /renew","Drops and requests a new DHCP lease"),("show interfaces","Cisco command displaying interface status and counters"),("show ip route","Cisco command displaying the routing table"),("show running-config","Cisco command displaying the active configuration"),("show vlan brief","Cisco command listing VLANs and ports"),("show mac address-table","Cisco command listing learned MAC addresses"),("Cable tester","Verifies continuity, wire map and pair order"),("Tone generator and probe","Finds a cable in a bundle or wall"),("Loopback adapter","Tests a port by connecting transmit to receive"),("Optical time-domain reflectometer","Finds breaks and loss in fiber links"),("Multimeter","Measures voltage, resistance and continuity"),("Spectrum analyzer","Shows RF signals and interference"),("Wi-Fi analyzer","Shows channel usage and signal strength"),("Protocol analyzer","Captures and decodes network traffic"),("Light meter","Measures optical power on fiber links"),("Crimper","Attaches connectors to cable ends"),("Punch-down tool","Terminates wires on a patch panel or block"),("Cable stripper","Removes the outer jacket from cable"),("Fusion splicer","Joins fiber strands permanently"),("Network taps","Provide passive copies of traffic for analysis"),("iperf","Measures throughput between two hosts")]
Facts(T,"5.5",TOOLS,"What is '{a}' used for?","Which tool or command is described as: {b}?",why="{a}: {b}.")
CAB=[("Attenuation","Signal weakens with distance"),("Crosstalk","Signal on one pair interferes with another"),("Near-end crosstalk","Interference measured at the transmitting end"),("Electromagnetic interference","Noise from motors, lights and power lines"),("Open","Break in a wire so there is no continuity"),("Short","Conductors touching that should not touch"),("Split pair","Wires paired incorrectly although continuity passes"),("Reversed pair","Transmit and receive wires swapped"),("Incorrect pinout","Wires not following T568A or T568B at both ends"),("Bend radius violation","Cable bent too tightly and degraded"),("Transceiver mismatch","Module type or wavelength does not match its partner"),("Dirty fiber connector","Dust on the ferrule causing signal loss"),("Duplex mismatch","One side full duplex and the other half, causing collisions and slow throughput"),("Speed mismatch","Ports set to incompatible speeds"),("Excessive cable length","Copper run longer than 100 metres"),("Bad port","Failed switch or NIC interface"),("PoE power budget exceeded","Switch cannot supply power to all devices"),("Incorrect cable category","Cable not rated for the speed required"),("Damaged cable or connector","Physical damage to the cable or plug"),("Bad SFP","Faulty pluggable module")]
Facts(T,"5.2",CAB,"What is meant by '{a}' in cabling troubleshooting?","Which cabling or interface problem is described as: {b}?",why="{a}: {b}.")
CNT=[("Runts","Frames smaller than the 64-byte minimum"),("Giants","Frames larger than the maximum allowed size"),("CRC errors","Frames that fail the checksum, often cabling or duplex issues"),("Late collisions","Collisions after 64 bytes, often a duplex fault"),("Input errors","Total frames received with problems"),("Output drops","Frames dropped because the transmit queue was full"),("Interface flapping","Interface repeatedly goes up and down"),("Err-disabled","Port shut down by a protective feature"),("Up/down status","Physical link up but protocol down"),("Administratively down","Port shut down by configuration"),("Collisions","Frames colliding on a shared or half-duplex segment")]
Facts(T,"5.2",CNT,"What do '{a}' indicate on a switch interface?","Which interface status or counter is described as: {b}?",why="{a}: {b}.")
Q(T,"5.1","A user reports no Internet. Before changing anything, what is the first troubleshooting step?",
 "Identify the problem by gathering information",[("Replace the user's switch port","This is a fix without a diagnosis."),("Document the resolution","That's the final step."),("Implement a preventive measure","That comes after verification.")],
 "Start by identifying the problem and its symptoms.")
Q(T,"5.1","After confirming the theory that a faulty patch cable is the cause, what is the next step?",
 "Establish a plan of action",[("Verify full system functionality","This comes after implementing the fix."),("Document findings","This is the last step."),("Establish a new theory","The theory has been confirmed.")],
 "After testing the theory, plan the action, then implement.")
Q(T,"5.1","A theory about a bad router interface is tested and proven wrong. What should the technician do?",
 "Establish a new theory or escalate",[("Implement the solution anyway","The theory was disproven."),("Document and close the ticket","The problem remains."),("Reboot every device","This is not a structured approach.")],
 "If the theory is not confirmed, form a new one or escalate.")
Q(T,"5.1","After fixing a link, the technician tests connectivity from several hosts and informs the user. Which step is this?",
 "Verify full system functionality",[("Identify the problem","It was done earlier."),("Establish a plan of action","It was done before the fix."),("Test the theory","It came before the fix.")],
 "Verification confirms the fix and may include preventive measures.")
Q(T,"5.2","A link light is on, but the port shows many CRC errors and late collisions. One side is hard-coded 100/full and the other is auto-negotiating. What is the likely cause?",
 "Duplex mismatch",[("DNS failure","DNS doesn't cause late collisions."),("VLAN missing on the trunk","It wouldn't create CRC errors."),("DHCP exhaustion","It affects addressing only.")],
 "A hard-coded side and an auto side often produce a duplex mismatch.")
Q(T,"5.2","A newly built patch cable passes continuity but the link negotiates only 100 Mbps and shows crosstalk. The tester reports a split pair. What is the problem?",
 "Wires are paired incorrectly although each is connected",[("The cable has an open on one wire","An open would fail continuity."),("The connector is not an RJ-45","It would not plug in."),("The cable is too long","Length doesn't cause a split pair.")],
 "A split pair maintains continuity but ruins twisted-pair noise cancellation.")
Q(T,"5.2","A fiber link between two switches stays down. The transceivers are both SFP+ but one is 1310 nm and the other 850 nm. What is wrong?",
 "Mismatched transceiver types",[("Excessive cable bending only","Wavelength mismatch is the clear issue."),("DHCP failure","It's unrelated to a physical link."),("A routing loop","Loops don't bring the link down.")],
 "Both ends must use compatible optics and wavelength.")
Q(T,"5.2","An Ethernet run to a printer is 130 metres and the link drops intermittently. What is the most likely cause?",
 "The copper run exceeds the 100 m limit",[("The printer has the wrong DNS server","DNS wouldn't drop the link."),("A duplicate IP address","It would cause conflicts, not link drops."),("The VLAN is missing","It would not drop the link.")],
 "Twisted-pair Ethernet is limited to 100 metres.")
Q(T,"5.2","Several PoE phones reboot when another phone is plugged in to the same switch. What should be checked?",
 "Switch PoE power budget",[("The DHCP scope size","It does not affect power."),("The NTP server","It does not affect power."),("The STP root bridge","It does not affect power.")],
 "The switch may be exceeding its total PoE capacity.")
Q(T,"5.2","A fiber link has high loss, and a visual inspection shows dust on the connector ends. What is the correct fix?",
 "Clean the connectors with the proper fiber cleaning tool",[("Replace the switch chassis immediately","The dust on the connector is the cause, not the switch."),("Raise the MTU on both ends of the link","MTU does not change optical loss."),("Reconfigure the trunk VLAN list on both ports","VLANs do not cause optical loss.")],
 "Dirty ferrules cause signal loss.")
Q(T,"5.3","A client has a 169.254.x.x address and cannot reach the network. DHCP works for other clients. What should be checked first?",
 "Connectivity between the client and the DHCP server or relay",[("The DNS A records for the DHCP server","Name records don't affect lease requests."),("The mail exchanger records for the domain","MX records concern mail only."),("The NTP stratum on the access switch","Time sync does not affect lease requests.")],
 "APIPA means no lease was obtained.")
Q(T,"5.3","Clients get leases that include the wrong default gateway, and some report slow or odd redirects. Which rogue device might be responsible?",
 "A rogue DHCP server",[("A rogue NTP server","It would affect time."),("A rogue syslog server","It would receive logs."),("A load balancer","It's not the cause by itself.")],
 "Multiple servers can hand out conflicting settings; DHCP snooping prevents this.")
Q(T,"5.3","A user can browse by IP address but not by hostname. What is the likely cause?",
 "DNS misconfiguration or failure",[("Bad cable","A bad cable would stop both."),("Duplex mismatch","It would slow all traffic."),("Wrong VLAN","It would prevent all communication.")],
 "IP access works, so name resolution is failing.")
Q(T,"5.3","Two hosts report an IP address conflict. Which is the most probable cause?",
 "A static address was assigned inside the DHCP scope",[("A failing patch cable between the two hosts","A cable fault would not cause address conflicts."),("An expired certificate on the DHCP server","Certificates don't cause duplicate addresses."),("A mismatched MTU on the access trunk uplink","MTU does not duplicate addresses.")],
 "Static addresses should be excluded from the scope or reserved.")
Q(T,"5.3","Hosts on VLAN 20 can ping each other but cannot reach other subnets. The default gateway is set correctly. What should be checked next?",
 "Inter-VLAN routing and the gateway interface status",[("The cable category in the wiring closet","Local pings already work."),("The printer queue on the print server","Printing is unrelated."),("The monitor refresh rate on workstations","Display settings are unrelated.")],
 "Local traffic works, so the issue is routing off the subnet.")
Q(T,"5.3","A host's subnet mask is 255.255.255.0 but it should be 255.255.0.0. What symptom is likely?",
 "It can reach some internal hosts but not others on the larger network",[("It cannot get a link light on its switch port","A mask error does not stop the link."),("Its DNS records disappear from the zone file","The mask doesn't alter DNS data."),("Its wireless channel changes to a new number","The mask isn't a wireless setting.")],
 "A wrong mask makes the host treat remote hosts as off-subnet.")
Q(T,"5.3","Traffic to a remote office stops after an engineer adds a new ACL on the WAN router. What is the most likely issue?",
 "The ACL's implicit deny is blocking the traffic",[("A dirty fiber connector on the WAN link","The change was an ACL, not an optical fault."),("The NTP time is off by a few seconds","Time drift would not block routing."),("The DNS TTL is set too long on records","TTL wouldn't block all the traffic.")],
 "A missing permit statement is dropped by the implicit deny.")
Q(T,"5.3","Two switches show different VLAN information after a change, and some users can't reach resources. Which setting should be checked on the trunk?",
 "Allowed VLAN list and native VLAN",[("The PoE class","It's unrelated."),("Jumbo frame count","It's unrelated."),("The SNMP community","It's unrelated.")],
 "The trunk must allow the VLAN and agree on the native VLAN.")
Q(T,"5.3","A route to a branch network exists in the routing table but traffic is sent to the wrong place. A less specific route is also present. Which behaviour explains this?",
 "Longest prefix match picks the most specific route",[("The route with the lowest bandwidth always wins","Bandwidth is not the first selection factor."),("The oldest route in the table always wins","Age is not a selection criterion."),("The route listed first alphabetically wins","Routers don't sort routes by name.")],
 "A more specific prefix always wins over a broader one.")
Q(T,"5.3","Users report certificate errors only on a few clients, which also have the wrong date. Which service most likely needs attention?",
 "NTP",[("DHCP relay","It is unrelated."),("PoE","It is unrelated."),("SNMP trap","It is unrelated.")],
 "Incorrect system time causes certificate validation to fail.")
Q(T,"5.4","A VoIP call is choppy with variable delays between packets but little loss. Which metric is poor?",
 "Jitter",[("Throughput","It is the data rate."),("Uptime","It is the availability."),("MTU","It's the maximum frame size.")],
 "Jitter is variation in latency.")
Q(T,"5.4","File transfers over a WAN are slower than the link rate would suggest. Monitoring shows high latency and packet loss on the carrier circuit. What should be done first?",
 "Engage the provider with the measurement data",[("Replace all workstation NICs","The issue is on the WAN."),("Reset every user password","It is unrelated."),("Change the switch hostnames","It is unrelated.")],
 "Evidence of carrier loss should go to the provider.")
Q(T,"5.4","Wireless users in a lobby experience poor performance. A Wi-Fi analyzer shows many neighboring networks on the same channel. What is the best remedy?",
 "Move the access point to a less congested channel",[("Increase the DHCP lease time for the lobby","Leases don't affect RF interference."),("Add an extra firewall rule for the SSID","Rules don't reduce co-channel noise."),("Disable DNS on the wireless controller","It would break name resolution instead.")],
 "Co-channel interference is fixed by changing channels or bands.")
Q(T,"5.4","A single user's Wi-Fi connects and then drops every time they walk to the far end of the floor. Signal strength there is very low. What is the most likely cause?",
 "Insufficient coverage or signal attenuation",[("A wrong DNS server in the DHCP options","DNS wouldn't depend on location."),("A duplicate IP address on the network","It would affect all locations equally."),("An expired RADIUS certificate on the server","It would fail at every location.")],
 "Low signal indicates range or obstruction problems.")
Q(T,"5.4","Traffic on a link sees heavy bursts, and output drops climb at peak times. What is the most appropriate response?",
 "Apply QoS or add bandwidth",[("Disable the interface","The service would be lost."),("Change the NTP server","It is unrelated."),("Swap to a longer cable","It would not help.")],
 "Congestion needs prioritisation or more capacity.")
Q(T,"5.4","Large file transfers across a VPN fail while small ones succeed. Pings with the do-not-fragment bit and large size fail. What is the likely issue?",
 "MTU mismatch",[("DNS cache poisoning","It would affect name resolution."),("Wrong NTP stratum","It does not matter."),("PoE overload","It is unrelated.")],
 "Tunnels reduce the effective MTU; packets get dropped without fragmentation.")
Q(T,"5.4","An application works slowly only for users behind a particular access switch. Interface counters show high utilization on its uplink. What should be done?",
 "Add uplink capacity with link aggregation",[("Remove the VLAN from the access switch","Users would lose service."),("Turn off spanning tree on the uplink","Loops could take down the network."),("Reduce the DHCP pool for that switch","The pool size doesn't change uplink load.")],
 "Aggregating uplinks adds bandwidth and resilience.")
Q(T,"5.5","Which tool shows each router hop along the path to a destination on Windows?",
 "tracert",[("nslookup","It queries DNS."),("netstat","It lists connections."),("ipconfig","It shows local configuration.")],
 "tracert maps the path hop by hop.")
Q(T,"5.5","A technician wants to see which ports are listening on a server. Which command is suitable?",
 "netstat -an",[("ping -t","It tests reachability."),("tracert","It shows hops."),("arp -a","It shows MAC mappings.")],
 "netstat lists listening ports and connections.")
Q(T,"5.5","Which command displays the DNS record for a hostname using a specific DNS server?",
 "nslookup host server",[("ipconfig /release","It drops a DHCP lease."),("ping -a","It only resolves the address."),("route add","It edits routes.")],
 "nslookup queries a chosen server.")
Q(T,"5.5","An administrator must locate which switch port a MAC address is on. Which Cisco command helps?",
 "show mac address-table",[("show version","It shows the software."),("show clock","It shows time."),("show startup-config","It displays saved settings.")],
 "The MAC table maps addresses to ports.")
Q(T,"5.5","A technician needs to locate a specific cable inside a wall bundle without cutting. Which tools are used?",
 "Tone generator and probe",[("Crimper and stripper","They terminate cables."),("OTDR","It tests fiber."),("Loopback plug","It tests a port.")],
 "A tone generator and probe trace a cable.")
Q(T,"5.5","Where in a fiber link a break occurred must be found. Which instrument gives the distance to the fault?",
 "OTDR",[("Cable crimper","It terminates copper."),("Multimeter","It tests electrical values."),("Wi-Fi analyzer","It shows wireless signals.")],
 "An optical time-domain reflectometer locates fiber faults.")
Q(T,"5.5","A technician wants to verify a switch port itself works without a link partner. What can be used?",
 "A loopback adapter",[("A tone probe","It traces cables."),("A punch-down tool","It terminates wires."),("A cable stripper","It prepares cable.")],
 "A loopback plug connects transmit to receive to test the port.")
Q(T,"5.5","Which command renews a DHCP lease on a Windows client?",
 "ipconfig /renew",[("ipconfig /flushdns","It clears DNS cache."),("netsh winsock reset","It resets sockets."),("arp -d","It deletes ARP entries.")],
 "Release then renew requests a new lease.")
Q(T,"5.5","A technician suspects a port scan came from a particular host and wants to see open ports on a server. Which tool is designed for this?",
 "nmap",[("tracert","It shows hops."),("nslookup","It queries DNS."),("ping","It tests reachability.")],
 "nmap discovers hosts and open ports.")
Q(T,"5.5","Which tool would a technician use to capture and decode packets to verify whether a TCP handshake completes?",
 "Wireshark",[("Multimeter","It measures electrical values."),("Crimper","It attaches connectors."),("OTDR","It tests fiber.")],
 "A protocol analyzer decodes captured traffic.")
Q(T,"5.5","Which command shows the Cisco routing table?",
 "show ip route",[("show vlan brief","It lists VLANs."),("show interfaces","It shows port status."),("show version","It shows software details.")],
 "show ip route displays learned routes.")
Q(T,"5.5","To measure the maximum TCP throughput between two hosts, which tool is appropriate?",
 "iperf",[("traceroute","It shows hops."),("nslookup","It resolves names."),("arp","It shows ARP entries.")],
 "iperf generates test traffic to measure throughput.")
