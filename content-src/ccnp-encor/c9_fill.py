"""Fill thin objectives for ENCOR 350-401. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
A="EN-Arch";V="EN-Virt";U="EN-Assure";E="EN-Sec";T="EN-Auto"
# 1.4 SD-WAN
S(A,"1.4","In Cisco SD-WAN, which component acts as the central controller that distributes policy and routes to the edge devices?",
 "vSmart controller",["vManage|This is the management and GUI plane.","vBond|This orchestrates initial authentication and joins.","WAN edge router|This forwards user traffic."],
 "vSmart is the control plane that distributes policies and routes.")
S(A,"1.4","Which SD-WAN component provides the single-pane GUI for configuring and monitoring the fabric?",
 "vManage",["vSmart|This is the control plane.","vBond|This handles orchestration.","vAnalytics only|This is an add-on analytics service."],
 "vManage is the management plane.")
S(A,"1.4","Which SD-WAN component authenticates new edge devices and tells them how to reach the controllers?",
 "vBond",["vManage|This is management.","vSmart|This is the control plane.","A DHCP relay|This is not an SD-WAN component."],
 "vBond is the orchestrator for onboarding.")
S(A,"1.4","A branch has an MPLS link and an internet link. What SD-WAN feature picks the better path per application based on loss and latency?",
 "Application-aware routing",["Static policy-based NAT|This translates addresses.","Spanning tree|This prevents Layer 2 loops.","Port security|This limits MACs."],
 "SD-WAN measures path quality and steers traffic per policy.")
S(A,"1.4","Which transport carries the control connections between SD-WAN devices?",
 "DTLS or TLS tunnels",["GRE with no encryption|SD-WAN control uses secured tunnels.","Telnet sessions|This is not used.","SNMPv1|This is not used."],
 "Control plane sessions are secured with DTLS or TLS.")
# 1.5 SD-Access
S(A,"1.5","In Cisco SD-Access, which component provides the policy, automation and assurance for the fabric?",
 "Catalyst Center",["The fabric border node|This connects the fabric to outside networks.","The edge node|This connects endpoints.","The control plane node|This tracks endpoint locations."],
 "Catalyst Center is the controller for SD-Access.")
S(A,"1.5","Which SD-Access node connects wired endpoints to the fabric?",
 "Fabric edge node",["Border node|This connects to external networks.","Control plane node|This keeps the mapping database.","Intermediate node|This only forwards underlay traffic."],
 "Edge nodes are where hosts attach.")
S(A,"1.5","Which protocol does SD-Access use for the control plane that tracks endpoint locations?",
 "LISP",["BGP EVPN|This is used in other fabrics.","OSPF|This is the underlay IGP.","STP|This is a Layer 2 loop protocol."],
 "SD-Access uses LISP for endpoint-to-location mapping.")
S(A,"1.5","Which encapsulation does the SD-Access data plane use?",
 "VXLAN with group policy",["GRE|This is not the fabric encapsulation.","MPLS labels|This is not used here.","802.1Q only|This is a VLAN tag."],
 "VXLAN-GPO carries the segment and group tags.")
S(A,"1.5","What do scalable group tags provide in SD-Access?",
 "Policy that follows the user, not the IP",["Faster link speeds|They do not change speed.","Encryption of the underlay|They are not encryption.","Automatic IP assignment|They do not assign addresses."],
 "Group-based policy replaces address-based ACLs.")
# 1.7 hardware/software switching
S(A,"1.7","Which forwarding method uses dedicated ASICs and a hardware table to forward at line rate?",
 "Cisco Express Forwarding in hardware",["Process switching|The CPU handles every packet.","Fast switching with a route cache|This is a software method.","Proxy ARP|This is an address resolution feature."],
 "Hardware CEF programs forwarding tables into ASICs.")
S(A,"1.7","Which switching method forwards every packet through the CPU and is the slowest?",
 "Process switching",["CEF|This is optimised.","Hardware ASIC forwarding|This is fast.","Fast switching|This uses a cache."],
 "Process switching punts each packet to the CPU.")
S(A,"1.7","What does the FIB in CEF contain?",
 "The forwarding information derived from the routing table",["A list of connected MAC addresses|This is the CAM table.","A copy of syslog messages|This is logging.","The ARP cache only|The adjacency table holds Layer 2 data."],
 "The FIB mirrors the routing table for fast lookups.")
S(A,"1.7","What does the CEF adjacency table store?",
 "Layer 2 next-hop rewrite information",["BGP prefixes|These are in the routing table.","Syslog severities|This is unrelated.","VLAN names|This is unrelated."],
 "Adjacencies hold the Layer 2 headers used to forward.")
S(A,"1.7","Which memory type on a switch holds MAC addresses for fast Layer 2 lookups?",
 "CAM",["TCAM only|TCAM supports ACLs and routes.","NVRAM|This holds configuration.","Flash|This holds the OS image."],
 "CAM stores MAC address tables.")
# 2.2 data path virtualization
S(V,"2.2","What does a VRF provide on a router?",
 "A separate routing table on one device",["A second CPU|VRFs do not add hardware.","A faster interface|It does not change speed.","A VLAN trunk|This is Layer 2."],
 "VRFs isolate routing instances.")
S(V,"2.2","Which command assigns an interface to a VRF named BLUE?",
 "ip vrf forwarding BLUE",["vrf member BLUE on the interface in IOS|This is NX-OS syntax.","vlan BLUE|This creates a VLAN.","nat inside BLUE|This is NAT syntax."],
 "In IOS, ip vrf forwarding places the interface in the VRF.")
S(V,"2.2","Which technology builds point-to-point tunnels that carry many protocols but gives no encryption by itself?",
 "GRE",["IPsec ESP|This provides encryption.","SSH|This is an encrypted login.","TLS|This is a session security protocol."],
 "GRE encapsulates but does not encrypt.")
S(V,"2.2","Which feature allows routers to keep different customers' routes separate on the same infrastructure?",
 "VRF-Lite or MPLS VPNs",["Port security|This is a switch feature.","DHCP snooping|This is a switch feature.","HSRP|This is a first-hop redundancy protocol."],
 "VRFs separate routing between tenants.")
# 2.3 network virtualization concepts
S(V,"2.3","Which technology allows one physical switch to be split into several logical switches?",
 "Virtual device contexts",["Spanning tree|This prevents loops.","EtherChannel|This bundles links.","DHCP relay|This forwards requests."],
 "Device virtualization creates multiple logical devices.")
S(V,"2.3","Which statement about an overlay network is correct?",
 "It runs over an underlay and uses encapsulation",["It replaces the underlay completely|It depends on it.","It only works on a single switch|It spans many devices.","It requires no routing|It rides on routed underlay."],
 "Overlays tunnel traffic across the underlay.")
S(V,"2.3","Which problem does a hypervisor solve?",
 "Running many VMs on one physical server",["Encrypting every packet|This is not its role.","Blocking spam|This is not its role.","Assigning IPv6 prefixes|This is not its role."],
 "A hypervisor shares physical resources among VMs.")
S(V,"2.3","Which benefit do containers have over full virtual machines?",
 "Lighter weight, because they share the host kernel",["They include their own full OS kernel|VMs do.","They need no host OS|They run on a host OS.","They cannot be isolated|They have isolation."],
 "Containers share the kernel and start faster.")
# 4.3 NetFlow
S(U,"4.3","What does NetFlow record?",
 "Per-flow metadata: addresses and bytes",["The full payload of each packet|NetFlow does not store payload.","Only interface errors|These are counters.","Only DNS names|Not its purpose."],
 "Flow records summarise conversations.")
S(U,"4.3","Which command enables Flexible NetFlow monitoring on an interface?",
 "ip flow monitor MONITOR1 input",["ip flow ingress only|This is traditional NetFlow.","monitor session 1|This is SPAN.","snmp-server enable traps|This is SNMP."],
 "Flexible NetFlow attaches a monitor to an interface.")
S(U,"4.3","In Flexible NetFlow, which component defines which fields are matched and collected?",
 "The flow record",["The flow exporter|This sends data to a collector.","The flow monitor|This ties record, exporter and interface.","The SPAN session|This is unrelated."],
 "The record defines keys and collected fields.")
S(U,"4.3","Which Flexible NetFlow component sends the data to a collector?",
 "The flow exporter",["The flow record|This defines fields.","The flow sampler only|This reduces volume.","The access list|This filters traffic."],
 "Exporters define the destination and transport.")
S(U,"4.3","A network team wants to know which hosts use the most bandwidth without capturing packets. Which tool fits best?",
 "NetFlow analysis",["Full packet capture|This captures payload.","A cable tester|This tests copper.","A syslog server|This stores events."],
 "NetFlow shows top talkers efficiently.")
# 4.4 SPAN
S(U,"4.4","Which feature copies traffic from one switch port to another port for a protocol analyser?",
 "SPAN",["PortFast|This speeds STP.","UDLD|This detects unidirectional links.","DAI|This inspects ARP."],
 "SPAN mirrors traffic for monitoring.")
S(U,"4.4","Which feature sends mirrored traffic across a Layer 2 network between switches using a dedicated VLAN?",
 "RSPAN",["ERSPAN|This uses GRE across Layer 3.","Local SPAN|This stays within one switch.","EtherChannel|This bundles links."],
 "RSPAN carries mirrored traffic over a remote VLAN.")
S(U,"4.4","Which feature sends mirrored traffic over a routed network using GRE?",
 "ERSPAN",["RSPAN|This uses a Layer 2 VLAN.","Local SPAN|This is on one switch.","DHCP snooping|This is unrelated."],
 "ERSPAN encapsulates mirrored traffic in GRE.")
S(U,"4.4","Which command defines the source of a local SPAN session?",
 "monitor session 1 source interface Gi1/0/1",["span session 1 source Gi1/0/1|This is not IOS syntax.","mirror session 1 source Gi1/0/1|This is not IOS syntax.","interface span session 1 Gi1/0/1|This is not IOS syntax."],
 "SPAN sessions use the monitor session command.")
S(U,"4.4","What is a limitation of SPAN on a busy switch?",
 "The mirror port can oversubscribe and drop copied traffic",["It cannot capture any traffic|It can capture.","It changes the original traffic path|It does not.","It requires the sources to be trunk ports|Not required."],
 "Mirrored traffic can exceed the capacity of the destination port.")
# 4.5 IP SLA
S(U,"4.5","A team needs voice-like probes to measure delay and jitter across a WAN path. Which IOS feature provides them?",
 "IP SLA",["Zone-based firewall|This is a firewall function.","DHCP server|This hands out addresses.","SSH transport|This encrypts management traffic."],
 "IP SLA probes measure delay, jitter and reachability.")
S(U,"4.5","Which IP SLA operation tests basic reachability and round-trip time?",
 "ICMP echo",["UDP jitter|This measures jitter and loss.","HTTP get|This tests a web server.","DNS|This tests name resolution."],
 "ICMP echo gives RTT and reachability.")
S(U,"4.5","How can IP SLA improve a static default route design?",
 "Tracking the probe and removing the route",["By encrypting the route|It does not.","By adding VLANs|It does not.","By increasing MTU|It does not."],
 "Tracking lets a floating static route take over on failure.")
S(U,"4.5","Which IP SLA operation measures jitter for voice traffic?",
 "UDP jitter",["ICMP echo|This gives RTT only.","TCP connect|This tests connection setup.","DHCP|This tests a DHCP exchange."],
 "UDP jitter simulates voice-like streams.")
S(U,"4.5","What must be configured after an IP SLA operation to begin running it?",
 "A schedule for the operation",["A new VLAN|Not required.","A static ARP entry|Not required.","An ACL|Not required."],
 "ip sla schedule starts the probe.")
# 4.7 NETCONF RESTCONF
S(U,"4.7","Which transport does NETCONF use by default?",
 "SSH",["HTTPS|This is RESTCONF.","Telnet|This is not used.","SNMP|This is not used."],
 "NETCONF runs over SSH (port 830).")
S(U,"4.7","Which encoding do NETCONF messages use?",
 "XML",["YAML|This is not used on the wire.","CSV|This is not used.","Plain text CLI|This is not structured."],
 "NETCONF uses XML-encoded RPCs.")
S(U,"4.7","Which HTTP method does RESTCONF use to read configuration?",
 "GET",["POST|This creates.","DELETE|This removes.","OPTIONS|This lists methods."],
 "GET retrieves data.")
S(U,"4.7","Which data modelling language describes the structure used by both NETCONF and RESTCONF?",
 "YANG",["XML Schema only|This is a different schema language.","SNMP MIB|This is for SNMP.","JSON|This is an encoding."],
 "YANG models configuration and state data.")
S(U,"4.7","Which configuration command enables RESTCONF on an IOS XE device?",
 "restconf",["netconf-yang|This enables NETCONF.","ip http only|Not sufficient.","snmp-server restconf|Not a command."],
 "The restconf command enables the service.")
# 5.1 device access control
S(E,"5.1","Which configuration forces SSH-only management on the VTY lines?",
 "transport input ssh",["transport output ssh|This controls outgoing sessions.","login local|This sets authentication.","exec-timeout 5|This sets idle time."],
 "transport input restricts incoming protocols.")
S(E,"5.1","Which command stores a privileged password as a strong hash on IOS?",
 "enable secret",["enable password|This is weaker or clear.","service password-encryption|This only obscures passwords.","username admin password|This is a login entry."],
 "enable secret uses a hashed form.")
S(E,"5.1","Which AAA protocol encrypts the entire packet body and separates authentication from authorisation?",
 "TACACS+",["RADIUS|This encrypts only the password.","LDAP|This is a directory protocol.","Kerberos|This is a ticket system."],
 "TACACS+ supports per-command authorisation.")
S(E,"5.1","Which command defines a method list so logins use TACACS+ first, then local?",
 "aaa authentication login default group tacacs+ local",["aaa new-model enabled globally|This only enables AAA.","login local on the line|This uses only local users.","aaa accounting exec default start-stop|This is accounting."],
 "A method list sets the order of authentication sources.")
S(E,"5.1","Why is Telnet a poor choice for device management?",
 "It sends credentials in clear text",["It is too fast|Not relevant.","It cannot reach routers|It can.","It requires a licence|Not relevant."],
 "Anyone capturing traffic can read the session.")
# 5.4 wireless security
S(E,"5.4","Which wireless security mode uses 802.1X with a RADIUS server for per-user authentication?",
 "WPA2 or WPA3 Enterprise",["WPA2 Personal|This uses a shared key.","WEP|This is obsolete.","Open authentication|This has no security."],
 "Enterprise mode authenticates each user.")
S(E,"5.4","Which WPA3 feature protects against offline dictionary attacks on the passphrase?",
 "SAE handshake",["TKIP|This is deprecated.","WPS|This is a setup feature.","MAC filtering|This is weak."],
 "SAE replaces the PSK handshake in WPA3 Personal.")
S(E,"5.4","Which feature on a WLC detects and contains rogue access points?",
 "Rogue detection and containment",["EtherChannel|Not related.","DHCP snooping|Not related.","VTP|Not related."],
 "WLCs can classify and contain rogue APs.")
S(E,"5.4","Which standard provides protected management frames in WPA3?",
 "802.11w",["802.11a|This is a PHY standard.","802.3af|This is PoE.","802.1D|This is STP."],
 "802.11w protects management frames.")
# 5.5 network security design
S(E,"5.5","Which design principle places multiple independent controls between an attacker and an asset?",
 "Defence in depth",["Single point of control|This is the opposite.","Security through obscurity|This is not a control.","Open design only|Not the principle."],
 "Layers limit the effect of any one failure.")
S(E,"5.5","Which approach assumes no device or user is trusted by default, even inside the network?",
 "Zero Trust",["Perimeter-only security|This trusts inside.","Flat network design|This is open.","Trust but never verify|This is not a design."],
 "Zero Trust verifies every request.")
S(E,"5.5","What is the main purpose of network segmentation?",
 "To limit the spread of an attack",["To increase broadcast traffic|It reduces it.","To remove firewalls|Not the goal.","To speed up DNS|Not the goal."],
 "Segments contain breaches.")
S(E,"5.5","Which device placement protects internet-facing servers while keeping them separate from the internal network?",
 "A DMZ behind a firewall",["The internal LAN|This exposes internal systems.","The user VLAN|This is not separate.","A guest wireless network|Not suitable."],
 "A DMZ isolates public services.")
S(E,"5.5","Which control helps stop a compromised host from scanning others in the same VLAN?",
 "Private VLANs or microsegmentation",["A longer cable|Not related.","A faster NIC|Not related.","More VTP domains|Not related."],
 "East-west controls restrict lateral movement.")
# 6.3 YANG
S(T,"6.3","What is the primary benefit of using YANG data models?",
 "A vendor-neutral way to model config",["Faster physical links|Not related.","Lower power use|Not related.","Free software licences|Not related."],
 "Models allow tools to work across devices.")
S(T,"6.3","In YANG, which keyword defines a group of related nodes that can be reused?",
 "grouping",["leaf|This is a single value.","list|This is a keyed sequence.","import|This brings in modules."],
 "A grouping is a reusable block of nodes.")
S(T,"6.3","Which YANG node type holds a single value such as an interface name?",
 "leaf",["container|This groups nodes.","list|This is a collection.","rpc|This defines an operation."],
 "A leaf is a single data value.")
S(T,"6.3","Which YANG node type represents an ordered or keyed collection such as interfaces?",
 "list",["leaf|One value.","container|A grouping.","grouping|A reusable block."],
 "Lists hold multiple entries with keys.")
S(T,"6.3","Why do YANG models help with automation across vendors?",
 "A common data structure across vendors",["They encrypt all traffic|Not their role.","They replace routing protocols|Not their role.","They remove the need for APIs|APIs still carry data."],
 "A standard model reduces per-vendor parsing.")
# 6.5 REST codes (thin: 2)
S(T,"6.5","A POST to Catalyst Center returns HTTP 201. What does it mean?",
 "The resource was created",["The request was malformed|That is 400.","The token is invalid|That is 401.","The server timed out|That is 504."],
 "201 Created confirms creation.")
S(T,"6.5","A RESTCONF DELETE returns HTTP 204. What does it mean?",
 "Success with no content in the response",["Resource not found|That is 404.","Forbidden|That is 403.","Conflict|That is 409."],
 "204 means success with an empty body.")
S(T,"6.5","A Catalyst Center API call returns 403. What is the most likely issue?",
 "The user lacks permission",["The URL is wrong|That is 404.","The server is down|That is 5xx.","The JSON is malformed|That is 400."],
 "403 means authenticated but not allowed.")
S(T,"6.5","Which header carries the token on authenticated Catalyst Center API requests?",
 "X-Auth-Token",["X-Forwarded-For|This carries client IP.","Content-Length|This carries size.","Accept-Language|This carries locale."],
 "Catalyst Center uses the X-Auth-Token header.")
# 6.6 EEM
S(T,"6.6","An engineer wants the router itself to run commands when a log message appears. Which feature is this?",
 "EEM applet",["A line card in the chassis|Not hardware.","A routing protocol for stub areas|Not a protocol.","A VLAN trunk between switches|Not a trunk."],
 "EEM lets devices react to events locally.")
S(T,"6.6","Which EEM applet line defines what triggers it?",
 "event syslog pattern \"LINK-3-UPDOWN\"",["action 1.0 cli command \"show ip route\"|This is an action.","end|This closes configuration.","exit|This leaves a mode."],
 "An event line defines the trigger.")
S(T,"6.6","Which EEM line runs a CLI command?",
 "action 1.0 cli command \"show version\"",["event timer cron|This sets a trigger.","syslog 1.0 msg \"hi\"|This logs a message only.","end|This ends configuration."],
 "action ... cli command executes a command.")
S(T,"6.6","An EEM applet should send an email when an interface goes down. Which action type is needed?",
 "action mail",["action wait|This delays.","action set|This sets a variable.","action exit|This exits."],
 "The mail action sends a message.")
S(T,"6.6","What is a common use of EEM for troubleshooting?",
 "Capturing show output when a fault hits",["Replacing the OS|Not its use.","Encrypting the config|Not its use.","Changing cable types|Not its use."],
 "Applets can gather evidence automatically.")
# 6.7 orchestration tools
S(T,"6.7","Which automation tool needs only SSH access to a switch, with no software agent installed?",
 "Ansible",["Puppet|Uses agents in common use.","Chef|Uses agents.","Terraform|Uses providers and plans."],
 "Ansible needs no agent on the device.")
S(T,"6.7","Which tool uses a declarative language to define infrastructure and a plan/apply workflow?",
 "Terraform",["Ansible ad-hoc commands|Not declarative state.","Chef recipes|Ruby-based.","SNMP|Not orchestration."],
 "Terraform plans and applies desired state.")
S(T,"6.7","Which tool uses a manifest language and typically an agent that checks in with a master?",
 "Puppet",["Ansible|Agentless.","Terraform|No agent.","Netmiko|A Python library."],
 "Puppet uses an agent and manifests.")
S(T,"6.7","Which is a typical advantage of agentless orchestration?",
 "No agent to install on each device",["It always runs faster|Not guaranteed.","It needs no credentials|It needs credentials.","It cannot run remotely|It does."],
 "Agentless tools connect over SSH or APIs.")
S(T,"6.7","Which tool is written around Ruby cookbooks and recipes?",
 "Chef",["Ansible|YAML.","Terraform|HCL.","Puppet|Own DSL."],
 "Chef uses Ruby DSL recipes.")
# 6.8 AI/ML
S(T,"6.8","Which AI approach learns patterns from labelled examples to predict outcomes?",
 "Supervised machine learning",["Unsupervised learning|Finds structure without labels.","Static rules|Not learned.","Manual scripting|Not learned."],
 "Supervised learning uses labelled data.")
S(T,"6.8","How can machine learning help network operations?",
 "Spotting anomalies and predicting faults",["By replacing all cables|Not possible.","By generating IP addresses|Not its role.","By removing the need for data|It needs data."],
 "AI/ML finds patterns in large datasets.")
S(T,"6.8","What input does AI-driven network analytics mostly depend on?",
 "Large amounts of telemetry and historical data",["A single CLI command|Too limited.","A printed topology|Not data.","Only SNMP community strings|Not data."],
 "Models need data to learn.")
S(T,"6.8","Which risk should engineers consider when relying on AI for network decisions?",
 "Wrong predictions from biased data",["Higher cable costs|Not relevant.","Larger MAC tables|Not relevant.","Shorter patch cords|Not relevant."],
 "Quality of data drives quality of results.")
S(T,"6.8","Which ML type groups data without labels, for example finding clusters of similar device behaviour?",
 "Unsupervised learning",["Supervised learning|Needs labels.","Reinforcement only|Learns by reward.","Rule-based filtering|Not learning."],
 "Unsupervised learning finds structure in data.")
