"""CCST Networking scenario batch. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split("|",1)) for x in w],why,**kw)
S1="CC-Std";AD="CC-Addr";EN="CC-End";IN="CC-Infra";DI="CC-Diag";SE="CC-Sec"
S(S1,"1.1","A user wants to send a file reliably to a colleague and needs delivery to be confirmed. Which transport protocol is BEST?",
 "TCP",["UDP|It does not guarantee delivery.","ICMP|It reports errors.","ARP|It resolves addresses."],
 "TCP provides acknowledged, reliable delivery.")
S(S1,"1.2","A technician wants to see which layer a switch uses to forward frames using MAC addresses. Which layer is it?",
 "Data link",["Network|It uses IP addresses.","Transport|It uses ports.","Application|It serves user programs."],
 "Switches forward frames at the data link layer.")
S(AD,"2.1","A host must send traffic to a device on another network. Where does the host send the packet first?",
 "To its default gateway",["To the DNS server|It resolves names.","To the DHCP server|It assigns addresses.","To a printer|It is unrelated."],
 "Traffic leaving the subnet goes to the default gateway.")
S(AD,"2.2","A PC with a /24 mask has the address 192.168.5.20. Which address is in the SAME subnet?",
 "192.168.5.200",["192.168.6.20|It is on another subnet.","192.168.50.20|It is on another subnet.","10.5.5.20|It is a different network."],
 "A /24 keeps the first three octets the same.")
S(EN,"3.1","A user's phone should join the office Wi-Fi without cables. Which standard family does it use?",
 "IEEE 802.11",["IEEE 802.3|It is Ethernet.","IEEE 802.1Q|It is VLAN tagging.","IEEE 802.1X|It is port authentication."],
 "802.11 defines wireless LANs.")
S(IN,"4.1","A small office needs one device to connect its wired computers and share one internet link. Which device combination is typical?",
 "A router with a built-in switch",["A modem with a printer|It does not route.","A hub with a scanner|It does not route.","A repeater only|It extends signal only."],
 "SOHO routers combine routing and switching.")
S(IN,"4.3","A company wants cabling that can carry data 90 metres between a desk and a wiring closet. Which cable is a common choice?",
 "Cat 6 twisted pair",["Cat 3 voice cable|It is too slow.","A phone cord|It is not suitable.","Speaker wire|It is not network cable."],
 "Twisted pair supports 100 metre runs.")
S(DI,"5.1","A user says the internet is down. Pings to the router succeed but pings to a public website name fail, and pings to its IP succeed. What is the problem?",
 "DNS resolution",["The physical cable|The path works.","The gateway|The gateway works.","The IP address of the PC|Pings succeed."],
 "Access by IP works, so names are not resolving.")
S(DI,"5.2","A technician runs a trace and sees the packet stop at the third hop. What does this suggest?",
 "A problem at or after that hop",["The user's keyboard is faulty|It is unrelated.","The first hop is down|The packet passed it.","DNS is misconfigured|Names are not involved."],
 "Traceroute shows where connectivity breaks.")
S(SE,"6.1","An employee receives an email asking for a password and clicks the link. What is the BEST immediate action?",
 "Change the password and report the email",["Ignore it|The account may be compromised.","Forward it to all staff|It spreads the threat.","Reply with the old password|It worsens the issue."],
 "Report and reset after a suspected phishing click.")
S(SE,"6.2","A company wants to make sure that only approved users can open a file share. Which control is MOST appropriate?",
 "Authentication and authorisation with least privilege",["Open sharing for everyone|It exposes data.","A shared password on a sticky note|It is insecure.","Disabling logs|It reduces visibility."],
 "Access should be limited to approved users.")
