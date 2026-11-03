"""CCNA long scenarios and exhibits (round 2). Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
F="Fundamentals";A="Access";C="Connectivity";V="Services";N="Net-Security";U="Automation"
S(A,"2.1","Users in VLAN 10 on SW1 cannot reach a server in VLAN 10 on SW2. Both access ports are correct and the link between the switches is up. The output below is from SW1. What is the cause?\n```\nSW1# show interfaces trunk\nPort   Mode  Encapsulation  Status    Native vlan\nGi0/24 on    802.1q         trunking  99\nPort   Vlans allowed on trunk\nGi0/24 20,30\n```",
 "VLAN 10 is not in the allowed list on the trunk",["The trunk encapsulation must be ISL|The link already trunks with 802.1Q.","The native VLAN must be 10|The native VLAN does not carry tagged VLAN 10.","The port needs to be in access mode|The link must remain a trunk."],
 "Only VLANs 20 and 30 are allowed, so VLAN 10 frames are dropped.")
S(C,"3.2","Host 10.20.30.40 cannot reach the server at 172.16.5.9. R1 shows the routes below, and the next hop 10.0.0.2 is reachable. Which statement is correct?\n```\nR1# show ip route\n172.16.0.0/16 is variably subnetted\nS   172.16.5.0/24 [1/0] via 10.0.0.2\nO   172.16.0.0/16 [110/20] via 10.0.0.6\n```",
 "R1 forwards the packet to 10.0.0.2 using the longest prefix",["R1 forwards to 10.0.0.6 because OSPF has a better metric|Prefix length wins before metric.","R1 drops it because two routes overlap|Overlapping routes are normal.","R1 forwards to both next hops equally|The routes are not equal-cost."],
 "The /24 is the more specific match for 172.16.5.9.")
S(C,"3.4","R1 and R2 connect on a Gigabit link. Both have OSPF enabled in area 0, matching timers and no passive interface, but no neighbour forms. The output is below. What is the problem?\n```\nR1# show ip ospf interface g0/0\nInternet Address 10.1.1.1/30, Area 0\nR2# show ip ospf interface g0/0\nInternet Address 10.1.1.2/29, Area 0\n```",
 "A subnet mask mismatch on the link",["A hello timer mismatch|The timers match.","A different process ID on the routers|Process IDs are local.","A missing default route|It does not affect adjacency."],
 "OSPF neighbours must be on the same subnet; /30 and /29 differ.")
S(V,"4.1","An office uses PAT on R1 so internal hosts share one public address. Users can browse but an internal web server at 10.1.1.10 cannot be reached from the internet on port 80. The router has the configuration below. Which statement is the BEST fix?\n```\nip nat inside source list 1 interface g0/1 overload\n```",
 "Add a static NAT entry mapping port 80 to 10.1.1.10",["Raise the overload limit|It does not create an inbound mapping.","Change the access list to permit any|It does not create an inbound mapping.","Disable NAT on the inside interface|Outbound users would fail."],
 "Inbound access to an inside host needs a static translation.")
S(V,"4.3","A new subnet's hosts receive no DHCP address. The DHCP server is on another subnet and R1 is the gateway for the new subnet. The interface configuration is below. What is missing?\n```\ninterface g0/2\n ip address 192.168.50.1 255.255.255.0\n```",
 "A relay using ip helper-address",["A NAT inside statement|NAT does not forward DHCP.","A default route on the hosts|Hosts have no address yet.","A trunk on the interface|It is a routed interface."],
 "Broadcasts are not routed, so a relay forwards them to the server.")
S(N,"5.6","An ACL is applied inbound on R1's LAN interface to stop host 10.1.1.50 from reaching the internet while allowing everyone else. After applying it, nobody can reach the internet. The ACL is below. What is wrong?\n```\nip access-list extended BLOCK\n deny ip host 10.1.1.50 any\n```",
 "A final permit ip any any is missing",["The ACL must be applied outbound|Direction is not the cause.","Extended ACLs cannot use host|The keyword is valid.","The ACL needs a sequence number of 1|Numbers do not fix this."],
 "Every ACL ends with an implicit deny, so a permit is needed for remaining traffic.")
S(N,"5.7","A switch port connected to a user's PC is shut down and the log shows a port-security violation. The user says they only plugged in a new docking station. What is the MOST likely reason?",
 "The dock added a new MAC over the maximum",["The VLAN was deleted on the switch|The log shows a security violation.","The cable has too many bends|It would not trigger port security.","Spanning tree changed the root bridge|It would not log a security violation."],
 "Port security shuts down a port when more MAC addresses appear than allowed.")
S(N,"5.3","A company needs to give junior engineers the ability to view device configuration but not change it, and to log every command. Which approach is BEST?",
 "Use TACACS+ with privilege levels or command authorisation",["Share the enable password with them|Shared passwords lack control.","Give them console access only|It does not restrict commands.","Disable logging to simplify access|It removes accountability."],
 "TACACS+ enables per-command control and accounting.")
S(A,"2.5","After a power loss, a switch in a ring topology causes broadcast storms and the CPU is very high. Two switches both think they are root. What should be checked FIRST?",
 "Whether spanning tree is running consistently",["The wireless channel plan|It is unrelated to switch loops.","The speed of the uplinks|It does not explain two roots.","The DHCP lease time|It does not explain loops."],
 "Missing or inconsistent spanning tree allows loops and storms.")
S(F,"1.11","A conference room's Wi-Fi works near the door but drops in the far corner, where many clients are connected. A site survey shows low signal there and two neighbouring access points on the same channel. Which change is BEST?",
 "Add an access point on a free channel",["Raise the DHCP lease time|It does not affect coverage.","Change the SSID name|It does not affect coverage.","Use WEP for compatibility|It is insecure."],
 "Coverage and co-channel interference are fixed by placement and channel planning.")
S(U,"6.4","A script calls a controller API to list devices and receives HTTP 429. The same call worked earlier. What is the MOST likely reason and fix?",
 "The script exceeded the rate limit, so add delays or respect the retry header",["The device does not exist, so change the URL|That gives 404.","The token is invalid, so create a new account|That gives 401.","The server is down, so reboot the script|That gives 5xx."],
 "429 Too Many Requests means the client must slow down.")
