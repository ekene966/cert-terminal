"""CCNA multi-select (choose TWO/THREE; exact match). Original. Wrong options are 'text|reason'."""
from qlib import M
def X(dom,obj,q,cs,w,why):
    M(dom,obj,q,cs,[tuple(t.split("|",1)) for t in w],why)
F="Fundamentals";A="Access";C="Connectivity";V="Services";N="Net-Security";U="Automation"
X(F,"1.6","Which TWO addresses are valid private IPv4 addresses (RFC 1918)? Select TWO.",
 ["172.20.5.9","192.168.44.1"],["172.32.1.1|172.16 to 172.31 only are private.","169.254.10.10|It is link-local.","8.8.8.8|It is public."],
 "10.0.0.0/8, 172.16.0.0/12 and 192.168.0.0/16 are private.")
X(A,"2.1","Which TWO statements about VLANs are correct? Select TWO.",
 ["A VLAN is a separate broadcast domain","Traffic between VLANs needs a Layer 3 device"],["Two VLANs on one switch share a broadcast domain|They are separate.","VLANs remove the need for IP addressing|Hosts still need addresses.","A trunk carries only one VLAN|A trunk carries many."],
 "VLANs split broadcast domains and need routing between them.")
X(C,"3.4","Two routers on one Ethernet link run OSPF, but they never form an adjacency. Select TWO misconfigurations that would cause this.",
 ["Different hello and dead timers","Different area IDs on the interfaces"],["Different router priorities|Priority only affects the DR election.","Different hostnames|Hostnames do not matter.","Different OSPF process IDs|Process IDs are locally significant."],
 "Mismatched timers or areas prevent neighbours forming.")
X(N,"5.7","Which TWO Layer 2 features help protect an access switch? Select TWO.",
 ["Port security","DHCP snooping"],["OSPF authentication|It is a routing feature.","NAT overload|It is a Layer 3 feature.","HSRP preempt|It is a gateway redundancy feature."],
 "Port security and DHCP snooping are common switch protections.")
X(V,"4.1","Which TWO NAT types translate many inside hosts to a limited set of public addresses? Select TWO.",
 ["Dynamic NAT with a pool","PAT, also called NAT overload"],["Static NAT mapping one host|It is one to one.","Policy routing|It is not NAT.","Proxy ARP|It is not NAT."],
 "Pools and overload both share public addresses among many hosts.")
X(U,"6.4","Which TWO HTTP methods are commonly used to change data through a REST API? Select TWO.",
 ["POST","PUT"],["GET|It retrieves data.","HEAD|It retrieves headers.","OPTIONS|It describes supported methods."],
 "POST creates and PUT replaces or updates a resource.")
