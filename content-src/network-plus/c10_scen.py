"""Network+ scenario batch. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split("|",1)) for x in w],why,**kw)
C="N-Concepts";I="N-Impl";O="N-Ops";E="N-Sec";T="N-Trouble"
S(C,"1.1","A company wants to connect two buildings 300 metres apart with high speed and immunity to electrical interference. Which cable is BEST?",
 "Single-mode fibre",["Cat 5e copper|Copper is limited to about 100 metres.","Coaxial cable|It is slower and shorter.","Unshielded phone line|It is slow."],
 "Fibre handles long runs and ignores electrical noise.")
S(C,"1.4","A host needs to send data to every device on its subnet. Which address type does it use?",
 "Broadcast",["Unicast|It targets one device.","Anycast|It targets the nearest of a group.","Loopback|It targets the host itself."],
 "A broadcast reaches all devices on the local network.")
S(C,"1.6","A company with 500 users in one building needs devices to share one network but stay separated by department. Which technology BEST achieves this?",
 "VLANs",["A hub|It forwards all traffic everywhere.","A repeater|It extends signals only.","A modem|It connects to a provider."],
 "VLANs logically separate traffic on the same switches.")
S(I,"2.1","A small branch needs a default gateway so hosts can reach the internet. Which device performs this routing?",
 "A router",["A hub|It does not route.","An unmanaged switch|It forwards frames only.","A patch panel|It is passive."],
 "Routers forward traffic between networks.")
S(O,"3.2","Employees complain that the network is slow at 9 a.m. every morning. Which action is BEST to investigate?",
 "Review traffic and utilisation baselines for that time",["Replace all cables immediately|Cabling is not shown to be the cause.","Add more switch ports|Port count is not shown to be the cause.","Disable the firewall|This adds risk without evidence."],
 "Baselines show whether traffic patterns explain the slowness.")
S(O,"3.3","A company wants to know if a remote branch router has failed before users notice. Which solution is MOST appropriate?",
 "SNMP monitoring with alerts",["Weekly manual inspections|Detection is slow.","A suggestion box|It is unreliable.","A larger switch|It does not alert."],
 "Monitoring with alerts finds failures quickly.")
S(E,"4.1","An attacker sends many forged SYN packets and the server stops answering real users. Which attack is this?",
 "A SYN flood denial of service",["ARP poisoning|It redirects frames.","DNS spoofing|It forges DNS replies.","VLAN hopping|It crosses VLANs."],
 "Flooding half-open connections exhausts the server.")
S(E,"4.2","A switch port must reject any device other than the registered one. Which feature is BEST?",
 "Port security",["QoS|It prioritises traffic.","Link aggregation|It combines links.","Spanning tree|It prevents loops."],
 "Port security limits which MAC addresses are allowed.")
S(E,"4.3","Guests need Internet access without seeing internal servers. Which design is BEST?",
 "A guest VLAN with firewall rules limiting access",["Put guests on the server VLAN|It exposes servers.","Give guests the admin password|It is unsafe.","Disable the firewall|It adds risk."],
 "Segmentation keeps guests away from internal systems.")
S(T,"5.1","Users cannot reach any website but can ping external IP addresses. Which service is MOST likely failing?",
 "DNS",["DHCP|Addresses were assigned.","NTP|It handles time.","SNMP|It handles monitoring."],
 "Pinging by address works, so name resolution is at fault.")
S(T,"5.2","A switch port shows many late collisions. One end is set to half duplex and the other to full duplex. What is the BEST fix?",
 "Set both ends to the same speed and duplex",["Change the VLAN name|It does not affect collisions.","Raise the MTU on the server|It does not fix a duplex mismatch.","Replace the DHCP server|It is unrelated."],
 "A duplex mismatch causes collisions and slow links; both ends must match.")
S(T,"5.4","A link shows many CRC errors and runts after a new patch cable was installed. What is the MOST likely cause?",
 "A bad cable or connector",["A wrong DNS server|It does not cause CRC errors.","A full DHCP scope|It does not cause CRC errors.","A VLAN name mismatch|It does not cause CRC errors."],
 "CRC errors indicate corrupted frames from a faulty physical link.")
