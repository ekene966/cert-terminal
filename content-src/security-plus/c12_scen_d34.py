"""Scenario questions, domains 3-4 (objectives 3.1-3.4, 4.1-4.8)."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[(w[0],w[1]),(w[2],w[3]),(w[4],w[5])],why,**kw)
A="Architecture";O="Operations"
# ---- 3.1
S(A,"3.1","A company moves its web application to a cloud provider's virtual machines. Under the shared responsibility model, who is responsible for patching the guest operating system?",
 "The customer, because the provider only manages the underlying hypervisor",
 ["The provider, because it owns all of the hardware","Hardware ownership does not shift guest OS patching to the provider for IaaS.",
  "The domain registrar for the web application","A registrar manages domain names, not servers.",
  "No one, since virtual machines do not need patches","Virtual machines run full operating systems and need patching."],
 "In IaaS the customer manages the guest OS and above; the provider secures the infrastructure beneath.")
S(A,"3.1","A plant uses programmable logic controllers that run unpatched firmware and cannot tolerate reboots. Which design is the best way to reduce attack exposure?",
 "Place the controllers on a segmented network with a firewall between them and the business network",
 ["Join the controllers to the corporate Wi-Fi for easier support","Joining the business network widens exposure for fragile devices.",
  "Install antivirus agents on each controller weekly","Most controllers cannot run agents and cannot reboot for scans.",
  "Expose the management port to the internet with a strong password","Internet exposure of control systems is unsafe regardless of password."],
 "ICS and OT devices are protected mainly by isolation, since patching and agents are often not possible.")
S(A,"3.1","A developer team wants to deploy identical test environments quickly and avoid manual configuration drift. Which approach best meets this goal?",
 "Infrastructure as code with version-controlled templates",
 ["Manual build sheets maintained by each engineer","Manual steps introduce inconsistencies and drift.",
  "Cloning production disks onto personal laptops","Copying production data to laptops creates data protection risk.",
  "A single shared administrator account for all servers","Shared accounts hurt accountability and do not ensure consistency."],
 "Infrastructure as code defines environments in files so they can be reproduced consistently and reviewed.")
# ---- 3.2
S(A,"3.2","A network engineer must place a new IPS so that it can actively block malicious traffic heading to the data centre. Where should it go?",
 "Inline in the traffic path in front of the data centre",
 ["On a SPAN port that receives a copy of traffic","A SPAN port is passive and cannot stop packets.",
  "In a separate VLAN with no traffic routed to it","A device that sees no traffic cannot protect anything.",
  "Next to the printers on the office subnet","This position does not see the data centre traffic."],
 "Only an inline device sits in the path and can drop packets; passive taps and SPAN ports only monitor.")
S(A,"3.2","A company hosts a public website and an internal database. Management wants internet users to reach the website but never the database directly. Which design best achieves this?",
 "Put web servers in a DMZ and the database on an inner network",
 ["Put both servers together on one flat network","A flat network gives internet-facing systems direct paths to the database.",
  "Place the database in the DMZ beside the web server","A database in the DMZ is exposed to internet-facing threats.",
  "Rely only on a host firewall on the database server","A host firewall alone does not provide network-level separation."],
 "A screened subnet isolates public-facing servers from internal resources behind additional filtering.")
S(A,"3.2","Remote employees connect to the company network over a VPN, but the security team does not want their personal web browsing to travel through the company link. Which setting allows this?",
 "Split tunnelling, sending only company traffic through the VPN",
 ["Full tunnelling, sending all traffic through the VPN","Full tunnelling sends everything through the VPN, which is what they want to avoid.",
  "A proxy auto-config file that blocks all websites","Blocking all sites is not what is requested.",
  "Disabling encryption on the VPN client","Disabling encryption weakens protection and is unrelated."],
 "Split tunnelling routes only designated traffic through the VPN while other traffic uses the local connection.")
# ---- 3.3
S(A,"3.3","A call centre agent needs to confirm the last four digits of a customer's card number but must not see the full number. Which technique allows this?",
 "Masking the number so only the last four digits are shown",
 ["Hashing the number with SHA-256 before display","A hash cannot be read back to show digits.",
  "Compressing the database table to save space","Compression does not hide data from users.",
  "Exporting the numbers to a spreadsheet","A spreadsheet would expose all the digits."],
 "Masking hides part of a value while allowing limited use of the rest.")
S(A,"3.3","A retailer stores card numbers to process repeat purchases. The compliance officer wants the stored values replaced with substitutes that have no mathematical relationship to the real numbers. Which technique fits?",
 "Tokenization, with the mapping held in a secure vault",
 ["Salting, adding random data to each number","Salting applies to hashing passwords, not substituting card numbers.",
  "Obfuscation, by reversing the digits","Reversed digits are easily undone and are not a token.",
  "Compression of the card number field","Compression is reversible and keeps the data."],
 "Tokens replace sensitive values with surrogates, and only the vault links them back to the original.")
S(A,"3.3","An organisation labels documents as public, internal, confidential and restricted. What is the main purpose of this scheme?",
 "To apply handling and protection rules according to sensitivity",
 ["To decide how many copies to back up each night","Backups depend on recovery needs rather than the label alone.",
  "To measure how long employees take to read each file","Reading time is unrelated to classification.",
  "To replace the need for access controls","Labels guide controls but do not replace them."],
 "Data classification sets how data must be stored, shared and protected based on its sensitivity.")
# ---- 3.4
S(A,"3.4","A business can accept losing at most 15 minutes of transactions after a failure. Which metric does this requirement describe?",
 "Recovery point objective of 15 minutes",
 ["Recovery time objective of 15 minutes","RTO is how fast service must be restored, not data loss tolerance.",
  "Mean time between failures of 15 minutes","MTBF measures reliability between failures.",
  "Annualised loss expectancy of 15 minutes","ALE is a financial figure, not a time of data loss."],
 "RPO is the maximum acceptable amount of data loss measured in time.")
S(A,"3.4","A company needs an alternate site that can take over within hours, with hardware and data already in place but not fully live. Which site type matches?",
 "Warm site",
 ["Cold site","A cold site has space and power but no ready equipment.",
  "Hot site","A hot site is fully mirrored and can take over almost immediately.",
  "Mobile command centre","A mobile site is a trailer-based option, not a fixed ready site."],
 "A warm site sits between hot and cold: equipment is present, and data needs updating before use.")
S(A,"3.4","Every night a company runs a full backup on Sunday. On Wednesday it needs to restore after a disk failure and wants the fewest backup sets to restore. Which weekday backup type should it have used?",
 "Differential, since only Sunday's full and the latest differential are needed",
 ["Incremental, since Monday, Tuesday and Sunday sets are all needed","Incremental restores need every set in the chain, which means more sets.",
  "Snapshot only, since it replaces every other copy","Snapshots on the same disk may be lost in a disk failure.",
  "Log shipping, since it contains no database changes","Log shipping alone does not restore the base data."],
 "Differential backups copy everything changed since the last full, so restoring needs just two sets.")
# ---- 4.1
S(O,"4.1","A newly built server is about to be deployed. Which action best reduces its attack surface?",
 "Disable unused services, close unneeded ports and remove default accounts",
 ["Install every optional software package for later use","Extra software adds more to attack and patch.",
  "Leave the vendor's default passwords unchanged","Default credentials are well known to attackers.",
  "Open all ports and rely on the antivirus to block threats","Antivirus is not a substitute for closing unnecessary ports."],
 "Hardening removes functions and access that are not needed to shrink what an attacker can use.")
S(O,"4.1","The security team wants employees to run only approved applications on corporate laptops, even if users download other programs. Which control provides this?",
 "Application allow list",
 ["Application block list of known malware","A block list misses new or unknown software.",
  "Full-disk encryption","Encryption protects data at rest, not which programs run.",
  "Host-based intrusion detection logging","Logging reports activity; it does not prevent it."],
 "An allow list permits only approved software, which stops unknown programs from running.")
S(O,"4.1","A mail gateway should stop spoofed messages that claim to come from the company's own domain. Which email controls work together to help verify the sending server and message integrity?",
 "SPF, DKIM and DMARC",
 ["WPA3, 802.1X and RADIUS","These secure wireless and network access, not email authenticity.",
  "SNMP, NetFlow and syslog","These are monitoring and logging protocols.",
  "RAID, snapshots and replication","These are storage and recovery features."],
 "SPF, DKIM and DMARC validate senders and messages to reduce spoofing.")
# ---- 4.2
S(O,"4.2","A laptop that held customer data is being retired. The company wants proof for auditors that the drive was destroyed. What should the process produce?",
 "A certificate of destruction from the sanitisation vendor",
 ["A new entry in the help desk ticket system only","A ticket records the request but does not prove destruction.",
  "A screenshot of the empty recycle bin","Emptying the bin does not remove data from the disk.",
  "A copy of the drive's data stored on the server","Copying keeps the sensitive data rather than destroying it."],
 "Certificates of destruction document that media was sanitised or destroyed.")
S(O,"4.2","An audit finds several servers that nobody can identify an owner for. Which asset management practice would have prevented this?",
 "Maintaining an inventory that assigns an owner to every asset",
 ["Adding more firewall rules to each server","Firewall rules do not identify who owns an asset.",
  "Shortening password expiry on all accounts","Passwords are unrelated to asset ownership.",
  "Using larger disks on new servers","Capacity does not affect ownership tracking."],
 "An inventory with named owners keeps each asset accountable and tracked throughout its life.")
# ---- 4.3
S(O,"4.3","A scan returns hundreds of findings. Which approach best sets the order in which to fix them?",
 "Prioritise by severity score, exposure of the system and importance of the asset",
 ["Fix them in alphabetical order by hostname","Alphabetical order ignores risk.",
  "Start with the oldest finding whatever its severity","Age alone does not reflect risk.",
  "Fix only those that are quick for the team","Ease should not decide before risk."],
 "Risk-based prioritisation uses CVSS, exploitability, exposure and business impact together.")
S(O,"4.3","A team applied patches to a vulnerable server. What is the next step in the vulnerability management cycle?",
 "Rescan to verify the vulnerability is remediated",
 ["Close the ticket because patching is complete","A patch might fail or be incomplete, so verification is needed.",
  "Run a penetration test against another network","This does not confirm the fix on the patched system.",
  "Remove the server from the asset inventory","The server remains in service and in inventory."],
 "Validation of remediation confirms the fix worked before the issue is closed.")
S(O,"4.3","A security team needs to find vulnerabilities in an application's source code before it is compiled. Which testing method fits?",
 "Static application security testing",
 ["Dynamic application security testing","DAST tests the running application, not the source code.",
  "Network port scanning","Port scans examine hosts, not source code.",
  "Penetration testing of the live site","Pen testing targets deployed systems."],
 "SAST analyses source code without running it.")
# ---- 4.4
S(O,"4.4","A SIEM produces thousands of alerts per day and analysts miss real incidents. Which action best improves detection quality?",
 "Tune correlation rules and thresholds to reduce false positives",
 ["Disable alerting for all medium severity events","Disabling alerts may hide real attacks.",
  "Delete older logs to speed up the dashboard","Deleting logs removes evidence and does not fix alert volume.",
  "Add more log sources without any filtering","This increases noise rather than quality."],
 "Tuning reduces alert fatigue by removing noise while keeping meaningful detections.")
S(O,"4.4","An analyst wants logs from firewalls, servers and applications gathered into one place where they can be searched and correlated. Which tool provides this?",
 "Security information and event management system",
 ["Network access control appliance","NAC controls device admission, not log analysis.",
  "Data loss prevention gateway","DLP prevents data leaks and is not a log correlator.",
  "Web application firewall","A WAF filters web requests."],
 "A SIEM collects, correlates and alerts on logs from many sources.")
# ---- 4.5
S(O,"4.5","A company wants employees to sign in once and then reach several cloud applications without entering passwords again. Which technology fits best?",
 "Single sign-on using federation, such as SAML",
 ["Separate local accounts in every application","Separate accounts do not reduce repeated logins.",
  "A shared password written on the office whiteboard","Sharing credentials breaks accountability and security.",
  "Biometric scanning on each server room door","This is physical access, not application sign-in."],
 "SSO with federation lets one authentication serve many services through trust between providers.")
S(O,"4.5","A system administrator uses a standard account for email and a separate account only for server changes. Which security practice does this support?",
 "Least privilege, limiting use of elevated rights",
 ["Single sign-on across all applications","SSO combines logins; it does not separate privilege levels.",
  "Password spraying detection","Spraying detection is a monitoring measure.",
  "Federation with an external provider","Federation links identity providers across domains."],
 "Using a separate privileged account only when needed limits exposure of elevated rights.")
S(O,"4.5","A bank requires customers to enter a password and then a code from an app on their phone. Which two authentication factor types are used?",
 "Something you know and something you have",
 ["Something you are and somewhere you are","No biometric or location check is mentioned.",
  "Something you have and something you are","No fingerprint or other biometric is mentioned.",
  "Something you know and something you know","Two passwords are still a single factor type."],
 "A password is knowledge; the app code from a registered phone is possession.")
# ---- 4.6
S(O,"4.6","The security team spends hours each day disabling accounts after employees leave, and sometimes misses one. Which approach best fixes this?",
 "Automate deprovisioning from the HR system with an orchestration workflow",
 ["Ask managers to email the help desk when convenient","Manual email requests are slow and error prone.",
  "Disable accounts only at the annual audit","Delay leaves access open for months.",
  "Share one generic account among the departing staff","Shared accounts reduce accountability."],
 "Automation tied to HR events provides fast, consistent account removal.")
S(O,"4.6","A SOAR playbook automatically isolates a host when an EDR alert matches known ransomware behaviour. What is the main benefit of this design?",
 "Faster containment than a manual response",
 ["Eliminates the need for any security staff","Staff still tune and oversee automation.",
  "Guarantees no false positives","Automation can act on false positives too.",
  "Removes the need for backups","Backups remain essential for recovery."],
 "Automated response shortens the time between detection and containment.")
# ---- 4.7
S(O,"4.7","An analyst confirms that a workstation is infected with malware that is spreading to other hosts. According to the incident response process, what should come next?",
 "Containment, isolating affected systems from the network",
 ["Recovery, restoring the system from backup","Recovery follows containment and eradication.",
  "Lessons learned, reviewing the incident","Review happens after the incident is under control.",
  "Preparation, writing the incident response plan","Preparation occurs before an incident."],
 "After detection and analysis, containment limits the spread before eradication and recovery.")
S(O,"4.7","During an investigation, a forensic examiner needs to prove that evidence has not been changed between collection and court. Which practice supports this?",
 "Maintaining a documented chain of custody and hashing the evidence",
 ["Working directly on the original drive for speed","Working on originals risks altering evidence.",
  "Sharing the evidence with all team members freely","Uncontrolled access breaks the chain of custody.",
  "Deleting temporary files before imaging the drive","Deleting data alters evidence."],
 "Chain of custody records who handled evidence, and hashes show it is unchanged.")
S(O,"4.7","The team runs a simulated ransomware scenario with managers and technical staff, talking through each decision without touching real systems. What kind of exercise is this?",
 "Tabletop exercise",
 ["Full failover test","A failover test switches real services to a standby site.",
  "Penetration test","A pen test actively attacks real systems.",
  "Vulnerability scan","A scan checks systems for flaws, not decisions."],
 "Tabletop exercises walk through scenarios in discussion to test plans and roles.")
# ---- 4.8
S(O,"4.8","An analyst wants to know which websites a user visited through the corporate gateway last Tuesday. Which log source is most useful?",
 "Web proxy logs",
 ["Badge reader logs","Badge logs show physical entry.",
  "Database transaction logs","These show database changes, not web browsing.",
  "Printer job logs","These show print activity."],
 "Proxy logs record requested URLs and the users or hosts that requested them.")
S(O,"4.8","A forensic analyst needs to preserve the contents of a running system's memory before powering it off. Why is this important?",
 "Volatile data such as running processes and keys is lost at shutdown",
 ["The disk will be erased when the power is cut","Disks are non-volatile and keep their data.",
  "The logs are copied to the cloud at shutdown","No such copy is made.",
  "Powering off removes the need for a chain of custody","Chain of custody applies regardless."],
 "Order of volatility says to capture memory first because it disappears when power is lost.")
