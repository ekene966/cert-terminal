"""CCNP ENCOR scenario batch. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split("|",1)) for x in w],why,**kw)
A="EN-Arch";V="EN-Virt";I="EN-Infra";S1="EN-Assure";E="EN-Sec";U="EN-Auto"
S(A,"1.1","A campus wants an automated fabric with policy-based segmentation managed from one controller. Which architecture fits BEST?",
 "Cisco SD-Access",["A flat Layer 2 network|It lacks policy segmentation.","A single hub|It lacks control.","Manual static routing everywhere|It lacks automation."],
 "SD-Access provides fabric automation and segmentation.")
S(A,"1.2","A WAN must steer applications over the best of several links based on performance. Which solution fits BEST?",
 "SD-WAN with application-aware routing",["Static default routes|They ignore performance.","A single leased line|It has no path choice.","Manual failover|It is slow."],
 "SD-WAN chooses paths by application and link quality.")
S(V,"2.1","A server team wants a virtual switch to connect virtual machines on a host to the physical network. Which approach is this?",
 "A hypervisor virtual switch with uplinks",["A hub in each VM|It is not applicable.","A router per VM|It is excessive.","A modem pool|It is unrelated."],
 "Hypervisor virtual switches link VMs to the network.")
S(I,"3.1","An OSPF router should not become the DR on a link. What is the BEST configuration?",
 "Set the interface OSPF priority to 0",["Raise its router ID|The priority is checked first.","Change the area type|It does not affect DR.","Disable its hello timer|It breaks adjacency."],
 "Priority 0 makes a router ineligible for DR.")
S(I,"3.2","A BGP speaker must prefer one exit among several paths to the same prefix, based on a locally significant value. Which attribute is BEST to change?",
 "Local preference",["AS path prepend inbound only|It affects other ASes.","MED to another AS only|It influences neighbours.","Router ID|It is a tiebreaker."],
 "Local preference selects the preferred exit inside an AS.")
S(S1,"4.1","A network engineer wants to see per-flow traffic details to find top talkers. Which technology is BEST?",
 "NetFlow or IPFIX",["CDP|It discovers neighbours.","VTP|It propagates VLANs.","STP|It prevents loops."],
 "Flow export shows who is using bandwidth.")
S(S1,"4.2","An engineer wants a router to send traps when interface status changes to a monitoring system. Which protocol is BEST?",
 "SNMP traps or informs",["TFTP|It transfers files.","DHCP|It assigns addresses.","NTP|It synchronises time."],
 "SNMP notifications report events.")
S(E,"5.1","A switch must authenticate wired endpoints before granting access and apply per-user policy. Which solution fits BEST?",
 "802.1X with a RADIUS server such as ISE",["Static MAC filtering only|It is not per user.","A banner message|It does not authenticate.","Port mirroring|It copies traffic."],
 "802.1X with RADIUS authenticates users and devices.")
S(E,"5.2","A company wants to restrict who can manage network devices and log every command. Which solution is BEST?",
 "TACACS+ for device administration",["SNMPv1 read community|It is insecure.","Telnet with a shared password|It is insecure.","An open console|It is not controlled."],
 "TACACS+ supports command authorisation and accounting.")
S(U,"6.1","A script needs to configure many devices through a model-driven API with structured data. Which protocol fits BEST?",
 "NETCONF with YANG",["SMTP|It sends email.","Telnet scraping|It is unstructured.","Syslog|It sends logs."],
 "NETCONF uses YANG data models.")
