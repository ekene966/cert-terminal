from qlib import Q,Facts
I="N-Impl"
AD2=[("Connected interface","0"),("Static route","1"),("eBGP","20"),("Internal EIGRP","90"),("OSPF","110"),("RIP","120")]
Facts(I,"2.1",AD2,"Which administrative distance value does a Cisco router assign to {a} by default?","A Cisco route source carries a default distance of {b}. Which source is it?",why="{a} has an administrative distance of {b}.")
RT=[("Static routing","Routes entered manually by an administrator"),("Dynamic routing","Routers exchange information to learn routes automatically"),("OSPF","Link-state IGP using areas and cost"),("EIGRP","Cisco advanced distance-vector protocol using bandwidth and delay"),("BGP","Path-vector protocol used between autonomous systems"),("RIP","Distance-vector protocol limited to 15 hops"),("Default route","Used when no more specific route matches, 0.0.0.0/0"),("Longest prefix match","Router chooses the most specific matching route"),("Administrative distance","Trustworthiness ranking of a route source"),("Metric","Value used to compare routes from the same protocol"),("Route aggregation","Summarizes many prefixes into one advertisement"),("Next hop","Address of the next router toward the destination"),("Autonomous system","Network or group of networks under one administrative control"),("IGP","Routing protocol used within one autonomous system"),("EGP","Routing protocol used between autonomous systems"),("Convergence","Time for all routers to agree on the topology after a change"),("Link-state protocol","Every router builds a full map of the topology"),("Distance-vector protocol","Routers share their routing tables with neighbors"),("PAT","Many private hosts share one public address using ports"),("Static NAT","One-to-one fixed mapping of private to public address"),("Dynamic NAT","Maps private addresses to a pool of public ones"),("HSRP","Cisco first-hop redundancy protocol with a virtual gateway address"),("VRRP","Standard first-hop redundancy protocol"),("Subinterface","Logical interface on a router used for inter-VLAN routing"),("Router on a stick","One trunk link carrying inter-VLAN routing to a router")]
Facts(I,"2.1",RT,"What describes {a}?","Which routing term is described as: {b}?",why="{a}: {b}.")
SW=[("VLAN","Logical broadcast domain on a switch"),("Trunk port","Carries multiple VLANs using 802.1Q tags"),("Access port","Belongs to a single VLAN"),("Native VLAN","VLAN whose frames are sent untagged on a trunk"),("802.1Q","Standard for VLAN tagging"),("Voice VLAN","Separate VLAN for IP phones"),("STP","Prevents layer 2 loops by blocking redundant ports"),("RSTP","Faster version of spanning tree convergence"),("Root bridge","Switch with the lowest bridge ID in STP"),("BPDU guard","Disables a port that receives spanning tree messages"),("Root guard","Prevents a port from becoming a root port"),("Port security","Limits which or how many MAC addresses may use a port"),("LACP","Negotiates link aggregation between devices"),("Link aggregation","Combines links to increase bandwidth and redundancy"),("Port mirroring","Copies traffic to a monitoring port"),("PoE","Delivers power over Ethernet cables"),("802.3af","PoE standard providing up to 15.4 W"),("802.3at","PoE+ standard providing up to 30 W"),("802.3bt","PoE++ standard providing up to 60 or 100 W"),("Jumbo frames","Ethernet frames larger than 1500 bytes of payload"),("Flow control","Pauses a sender when a receiver is overwhelmed"),("MAC address table","Maps MAC addresses to switch ports"),("DHCP snooping","Blocks DHCP replies from untrusted ports"),("Dynamic ARP inspection","Validates ARP packets against trusted bindings"),("Switch virtual interface","Layer 3 interface for a VLAN on a multilayer switch"),("Private VLAN","Isolates hosts within the same VLAN"),("Storm control","Limits excessive broadcast or multicast traffic")]
Facts(I,"2.2",SW,"What is '{a}'?","Which switching feature is described as: {b}?",why="{a}: {b}.")
WL=[("802.11b","2.4 GHz, up to 11 Mbps"),("802.11a","5 GHz, up to 54 Mbps"),("802.11g","2.4 GHz, up to 54 Mbps"),("802.11n","Wi-Fi 4, 2.4 and 5 GHz, MIMO"),("802.11ac","Wi-Fi 5, 5 GHz, MU-MIMO"),("802.11ax","Wi-Fi 6, OFDMA, 2.4 and 5 GHz; Wi-Fi 6E adds 6 GHz"),("802.11be","Wi-Fi 7 with 320 MHz channels and multi-link operation"),("2.4 GHz band","Longer range, three non-overlapping channels, more interference"),("5 GHz band","More channels, shorter range, less interference"),("6 GHz band","Wi-Fi 6E and 7 spectrum with wide, clean channels"),("Channels 1, 6 and 11","Non-overlapping 2.4 GHz channels in North America"),("MIMO","Multiple antennas send and receive simultaneously"),("MU-MIMO","Serves multiple clients at the same time"),("OFDMA","Divides a channel into resource units for several clients"),("Channel bonding","Combines channels for greater throughput"),("SSID","Name that identifies a wireless network"),("BSSID","MAC address of an access point radio"),("ESSID","Same SSID across multiple access points"),("Roaming","Client moves between access points without losing connection"),("Omnidirectional antenna","Radiates in all horizontal directions"),("Directional antenna","Focuses signal in one direction for long links"),("Yagi antenna","Highly directional antenna for point-to-point links"),("Patch antenna","Directional antenna that covers a wall-mounted area"),("Band steering","Encourages dual-band clients to use 5 GHz"),("Site survey","Maps coverage, interference and signal strength"),("Heat map","Visual of signal strength across a floor plan"),("Captive portal","Web page that must be completed before access"),("WPA2","Uses AES-CCMP for encryption"),("WPA3","Uses SAE and stronger encryption"),("Open authentication","No password required, traffic can be unencrypted"),("Guest network","Isolated wireless network for visitors"),("Ad hoc mode","Devices connect directly without an access point"),("Infrastructure mode","Clients connect through an access point")]
Facts(I,"2.3",WL,"What describes '{a}' in wireless networking?","Which wireless term is described as: {b}?",why="{a}: {b}.")
PH=[("Rack unit","1.75 inches of vertical rack space"),("Standard rack width","19 inches"),("Patch panel","Terminates permanent cable runs and provides ports for patching"),("Demarc","Where the provider's responsibility ends and the customer's begins"),("MDF","Main distribution frame, the primary wiring room"),("IDF","Intermediate distribution frame serving a floor or area"),("Punch down block","Terminates cable conductors in a wiring closet"),("Cable tray","Supports and routes cable overhead"),("Labeling","Identifying cables and ports for faster support"),("Hot aisle/cold aisle","Rack layout that separates intake and exhaust air"),("Redundant power supply","Second power supply for failover"),("UPS","Battery backup that rides through power loss"),("PDU","Distributes power to rack equipment"),("Generator","Provides long-term backup power"),("Fire suppression","Systems such as clean agent gas for equipment rooms"),("Humidity control","Prevents static and condensation in equipment rooms"),("Airflow","Front-to-back or back-to-front equipment cooling direction"),("Rack grounding","Bonding of racks to protect people and equipment"),("Cable management","Neat routing that maintains airflow and access"),("Environmental monitoring","Sensors for temperature, humidity and water")]
Facts(I,"2.4",PH,"Why would a network team use '{a}' in a physical installation?","Which physical installation item is described as: {b}?",why="{a}: {b}.")
Q(I,"2.1","A router has an OSPF route and a static route to the same prefix with default settings. Which route is installed?",
 "The static route, because it has lower administrative distance",[("The OSPF route, because dynamic routes are preferred","Static routes have an AD of 1 versus 110."),("Both are installed with equal-cost load sharing","Different AD values prevent that."),("The one with the lowest metric regardless of source","AD is compared before metric.")],
 "Lower administrative distance wins between different route sources.")
Q(I,"2.1","A router has routes to 10.1.0.0/16, 10.1.5.0/24 and 0.0.0.0/0. Which route does it use for a packet to 10.1.5.9?",
 "10.1.5.0/24",[("10.1.0.0/16","Less specific than the /24."),("0.0.0.0/0","The default route is only used when nothing else matches."),("None of them; the packet is dropped","A matching route exists.")],
 "Longest prefix match chooses the most specific route.")
Q(I,"2.1","A company needs to exchange routes with its Internet service provider. Which protocol is used?",
 "BGP",[("RIP","It's a small internal protocol."),("EIGRP","It's mainly an internal Cisco protocol."),("Spanning tree","It runs on layer 2 switches.")],
 "BGP is the exterior gateway protocol of the Internet.")
Q(I,"2.1","Internal hosts with private addresses must share one public IP address when browsing. Which NAT type is used?",
 "PAT",[("Static NAT","It maps one inside host to one outside address."),("NAT64","It translates between IPv6 and IPv4."),("Dynamic NAT with a pool","It needs several public addresses.")],
 "Port address translation lets many hosts share a single address.")
Q(I,"2.1","Two routers share a virtual gateway address so hosts keep working if one router fails. Which type of protocol is this?",
 "First-hop redundancy protocol",[("Link aggregation protocol","It bonds links together."),("Spanning tree protocol","It prevents loops."),("Exterior gateway protocol","It exchanges routes between AS.")],
 "HSRP and VRRP provide a virtual gateway for failover.")
Q(I,"2.1","Which routing protocol type builds a complete map of the topology and runs SPF to compute best paths?",
 "Link-state",[("Distance-vector","Routers only know what neighbors tell them."),("Path-vector","It tracks AS paths."),("Static","No protocol is used.")],
 "OSPF and IS-IS are link-state protocols.")
Q(I,"2.2","Two switches are connected and VLAN 10 and VLAN 20 must cross the link. How should the link be configured?",
 "As an 802.1Q trunk",[("As an access port in VLAN 10","Only one VLAN would pass."),("As a mirrored port","It would copy traffic, not carry VLANs."),("With port security set to one MAC","It limits MAC addresses only.")],
 "A trunk carries multiple VLANs with tags.")
Q(I,"2.2","A user plugs an unauthorized hub into a wall jack and several devices appear on the switch port. Which feature would limit this?",
 "Port security with a MAC limit",[("Spanning tree portfast setting","It speeds up port forwarding only."),("Jumbo frames on the port","They change frame size, not who connects."),("Link aggregation of the uplinks","It bonds links, not hosts.")],
 "Port security restricts how many MAC addresses can use a port.")
Q(I,"2.2","A new switch is plugged in and becomes the spanning tree root bridge unexpectedly, disrupting traffic. What prevents this?",
 "Root guard on the access-facing ports",[("Storm control on the trunk","It limits broadcast levels."),("Increasing the MTU","It doesn't affect STP elections."),("Disabling DHCP","It's unrelated to STP.")],
 "Root guard stops ports from accepting superior BPDUs that would change the root.")
Q(I,"2.2","Which switch feature prevents a rogue DHCP server on an access port from handing out addresses?",
 "DHCP snooping",[("Port mirroring","It copies traffic."),("Flow control","It manages sender speed."),("Link aggregation","It combines links.")],
 "DHCP snooping treats access ports as untrusted for server replies.")
Q(I,"2.2","An IP camera needs power and data over a single cable, drawing 25 W. Which PoE standard is the minimum suitable?",
 "802.3at",[("802.3af","It provides only 15.4 W."),("802.3ab","That is gigabit copper Ethernet, not PoE."),("802.3z","That is gigabit fiber Ethernet.")],
 "802.3at (PoE+) supplies up to 30 W.")
Q(I,"2.2","Two switches should bundle four links into one logical link with negotiation and failover. What is used?",
 "LACP",[("RSTP","It prevents loops."),("VTP","It distributes VLAN databases."),("CDP","It discovers neighbors.")],
 "LACP (802.3ad) negotiates link aggregation.")
Q(I,"2.2","VoIP phone audio is choppy when users download large files on the same port. Which configuration helps?",
 "Voice VLAN with QoS prioritization",[("Increase the native VLAN number","It doesn't change priority."),("Enable port mirroring on the access port","It only copies traffic."),("Disable spanning tree","This risks loops.")],
 "Separate voice VLAN and QoS marking prioritize voice.")
Q(I,"2.3","A warehouse needs coverage in a long, narrow aisle between racks. Which antenna type fits best?",
 "Directional antenna",[("Omnidirectional antenna","It wastes energy in other directions."),("Satellite dish","It's for satellite links."),("Parabolic grid on the floor","It isn't designed for an aisle.")],
 "A directional antenna focuses coverage along the aisle.")
Q(I,"2.3","Neighboring access points on 2.4 GHz interfere with each other. Which channels are non-overlapping in North America?",
 "1, 6 and 11",[("1, 2 and 3","They overlap heavily."),("3, 7 and 11","Channel 3 and 7 overlap with others in the plan."),("6, 8 and 10","They overlap.")],
 "Channels 1, 6 and 11 do not overlap.")
Q(I,"2.3","Guests need Internet access only, without reaching internal servers. What should be configured?",
 "Separate guest SSID on an isolated VLAN",[("Same SSID with the staff password","It gives guests internal access."),("Open mode on the staff network","Staff resources would be exposed."),("Ad hoc mode for the guests","It bypasses controls.")],
 "A guest SSID mapped to an isolated VLAN limits access.")
Q(I,"2.3","Users in a conference room complain of slow Wi-Fi with many clients connected to one access point. Which standard feature improves performance for many simultaneous clients?",
 "OFDMA with MU-MIMO in 802.11ax",[("Switching to 802.11b","It's slower and older."),("Using a longer cable","It doesn't affect Wi-Fi capacity."),("Disabling WPA2","Security doesn't determine capacity.")],
 "Wi-Fi 6 improves multi-user efficiency.")
Q(I,"2.3","A survey tool shows weak signal in a corner of the office. What should be done before adding access points?",
 "Review the heat map and channel plan",[("Remove all encryption","This doesn't fix coverage."),("Replace the DHCP server","DHCP isn't the cause."),("Increase the SSID name length","SSID name isn't a factor.")],
 "A site survey/heat map guides placement.")
Q(I,"2.3","Which WPA version uses Simultaneous Authentication of Equals?",
 "WPA3",[("WPA2","It uses a PSK handshake."),("WEP","It's obsolete and weak."),("WPA","It uses TKIP.")],
 "WPA3-Personal uses SAE.")
Q(I,"2.4","Servers in a rack are overheating because exhaust air mixes with intake air. What layout change helps?",
 "Hot aisle / cold aisle with blanking panels",[("Face all racks the same direction","This recirculates hot air."),("Add more cables above the racks","It doesn't fix airflow."),("Raise the humidity","Humidity is unrelated.")],
 "Separating hot and cold air improves cooling.")
Q(I,"2.4","Where does the service provider's equipment end and the customer's cabling begin?",
 "Demarcation point",[("Patch panel","It's inside the customer's wiring."),("Intermediate distribution frame","It serves a floor."),("Cross-connect in the rack","It's inside the customer area.")],
 "The demarc marks the boundary of responsibility.")
Q(I,"2.4","A switch loses power for a few seconds and reboots. What equipment ensures it keeps running until a generator starts?",
 "Uninterruptible power supply",[("Surge protector","It doesn't store power."),("Patch panel","It's passive cabling."),("KVM switch","It shares a console.")],
 "A UPS provides battery power during short outages.")
Q(I,"2.4","A rack design requires equipment with airflow from the front to the back. Which is correct for mounting a switch whose ports are at the rear?",
 "Choose back-to-front airflow orientation to match the cold aisle",[("Ignore airflow because switches are passive","Switches generate heat."),("Mount the switch upside down","It doesn't fix direction."),("Remove the fans","It would cause overheating.")],
 "Match equipment airflow direction to the aisle design.")
