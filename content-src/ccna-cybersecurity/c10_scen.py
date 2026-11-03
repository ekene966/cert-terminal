"""Cisco CyberOps Associate scenario batch. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split("|",1)) for x in w],why,**kw)
C="CB-Concepts";M="CB-Mon";H="CB-Host";N="CB-Net";P="CB-Policy"
S(C,"1.1","An attacker follows a plan: reconnaissance, weaponisation, delivery, exploitation, installation, command and control, actions. Which model is this?",
 "The Cyber Kill Chain",["The OSI model|It describes network layers.","The CIA triad|It describes security goals.","The DMZ design|It describes network zones."],
 "The kill chain lists attack stages.")
S(C,"1.2","Which statement describes a true positive in security monitoring?",
 "An alert fires and a real attack is happening",["An alert fires but nothing is wrong|That is a false positive.","No alert fires but an attack happens|That is a false negative.","No alert fires and nothing happens|That is a true negative."],
 "True positives are correct detections.")
S(M,"2.1","Analysts see a host repeatedly contacting an unknown external address on port 443 at fixed intervals. Which activity does this MOST likely suggest?",
 "Command-and-control beaconing",["A normal operating system update|It would use known update servers.","A printer test page|It would not call outside.","A VLAN trunk negotiation|It is internal."],
 "Regular periodic outbound connections indicate beaconing.")
S(M,"2.2","A security team wants to correlate logs from many devices and generate alerts. Which tool is BEST?",
 "A SIEM",["A spreadsheet|It is manual.","A load balancer|It distributes traffic.","A DHCP server|It assigns addresses."],
 "SIEM platforms aggregate and correlate events.")
S(H,"3.1","A file's hash does not match the vendor's published hash. What is the BEST conclusion?",
 "The file may have been altered or corrupted",["The file is definitely safe|The mismatch suggests otherwise.","The file is encrypted|Hashes do not show that.","The file is compressed|Hashes do not show that."],
 "Hash mismatches indicate changes.")
S(H,"3.2","A process on a workstation is writing many encrypted copies of user files and deleting the originals. What is the MOST likely threat?",
 "Ransomware",["Adware|It shows ads.","A rootkit only|It hides activity.","Spyware only|It collects data."],
 "Encrypting files and deleting originals indicates ransomware.")
S(N,"4.1","A packet capture shows a single source sending SYN packets to many ports on a server with no replies completed. Which activity is this?",
 "A port scan",["A file transfer|It completes sessions.","A DNS lookup|It uses DNS ports.","A normal web browse|It completes connections."],
 "Sequential SYNs to many ports is a scan.")
S(N,"4.2","A firewall log shows traffic from the internet to an internal database server on port 3306. What should the analyst do FIRST?",
 "Verify whether the rule is intended and block it if not",["Ignore it because it is allowed|It may be a mistake.","Reboot the database|It does not address exposure.","Disable logging|It reduces visibility."],
 "Exposed database ports should be validated and closed if unintended.")
S(P,"5.1","After containing an incident, a team documents what happened, what worked and what should change. Which phase is this?",
 "Lessons learned",["Preparation|It happens before incidents.","Detection|It was already done.","Containment|It was already done."],
 "Lessons learned follow recovery.")
S(P,"5.2","A company must keep forensic evidence usable in court. Which practice is MOST important?",
 "Maintaining a documented chain of custody",["Editing files to remove errors|It alters evidence.","Sharing evidence on chat|It breaks control.","Deleting logs after analysis|It destroys evidence."],
 "Chain of custody tracks evidence handling.")
